"""Case 18 - Room Six, Do Not Disturb: alibi check.

Each suspect's CONFIRMED whereabouts (from the evidence on the page) is an
interval at a place, plus the minutes needed to get from that place to Room 6.
A suspect can be the killer at time T only if they could physically be in
Room 6 at T. The script tests three candidate times of death:
  - the TRUE time (Mrs. Penn's watch corrected: 8:50 - 10 min = 8:40),
  - the NAIVE time (Mrs. Penn's watch read as is: 8:50),
  - the STAGED time (Quill's stopped wristwatch: 9:15).
Only the true time yields a single suspect, and that suspect matches the
independent evidence (the lie about the typing).
"""


def hm(s):
    h, m = map(int, s.split(":"))
    return h * 60 + m


# (place, start, end, minutes from that place to Room 6)
CONFIRMED = {
    "Prudence Hale":    [("front-desk phone (corded)", "8:30", "8:55", 1)],     # E3 switchboard + Mayor
    "Rafael Duarte":    [("Larkins' table, dining room", "8:30", "8:45", 1)],  # E5 Larkins + dining clock
    "Marjorie Pike":    [("parlor piano, in view", "8:30", "8:45", 1)],        # E6 Larkins saw her back
    "Gus Ferraro":      [("Copper Kettle register", "8:38", "8:38", 6),        # E7 receipt
                         ("Copper Kettle, mopping", "8:45", "8:45", 6)],       # E7 Benny leaving
    "Simon Arkwright":  [("front hall, seen by Prudence", "9:00", "9:00", 1),  # E8
                         ("depot ticket window", "9:12", "9:25", 9)],          # E8 ticket + stationmaster
}


def could_be_in_room6(suspect, T):
    for place, a, b, travel in CONFIRMED[suspect]:
        a, b = hm(a), hm(b)
        if a <= T <= b:
            return False                      # confirmed elsewhere at T
        if T < a and T + travel > a:
            return False                      # could not get from Room 6 to there in time
        if T > b and b + travel > T:
            return False                      # could not get from there to Room 6 in time
    return True


if __name__ == "__main__":
    for label, T in [("TRUE   8:40 (watch 10 min fast, E1+E2)", "8:40"),
                     ("NAIVE  8:50 (watch read as is)", "8:50"),
                     ("STAGED 9:15 (Quill's stopped watch, E4)", "9:15")]:
        free = [s for s in CONFIRMED if could_be_in_room6(s, hm(T))]
        print(f"{label}: could be in Room 6 -> {free}")
    free = [s for s in CONFIRMED if could_be_in_room6(s, hm("8:40"))]
    assert free == ["Simon Arkwright"]
    # Robustness: a couple of minutes' slack either way on the true time
    for T in range(hm("8:36"), hm("8:45")):
        f = [s for s in CONFIRMED if could_be_in_room6(s, T)]
        assert f == ["Simon Arkwright"], (T, f)
    print("\nUNIQUE at 8:40, and still unique for any time from 8:36 to 8:44.")
