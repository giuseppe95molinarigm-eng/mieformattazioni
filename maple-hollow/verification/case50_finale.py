"""Case 50 — Things That Don't Add Up (finale). Who killed Winifred Marsh, how, why and when?
Every fact below is printed on a reader's page in the case named. The script intersects them."""
CAST = ["Mabel Thistlewood", "Cornelius Fairweather", "Lorraine Vickery", "Gus Ferraro", "Teddy Pruitt",
        "Nathan Ashby", "Prudence Hale", "Hazel Dunmore"]
# HOW
cause = {"symptoms": "yellow halos around every lamp, Oct 30 evening (Case 22)",
         "poster": "foxglove (digitalis): looks like ordinary heart failure; yellow halos (Case 7)"}
route = "Winnie drank only chamomile from her own blue tin, never anyone else's tea (Case 3)"
# MEANS — foxglove grows in three gardens on the lane (Case 26)
means = {"Mabel Thistlewood", "Cornelius Fairweather", "Lorraine Vickery"}
# WHEN — the visitor 'about the house' on Thursday Oct 30 (Cases 18, 22); away all that day:
away_oct30 = {"Mabel Thistlewood": "library trip to Boston, out 7 a.m., back 10 p.m. (Case 29)",
              "Lorraine Vickery": "State Mayors' Convention, Portland, Oct 27 - Nov 1 (Case 33)"}
left = sorted(means - set(away_oct30))
print("means:", sorted(means)); print("away on Oct 30:", list(away_oct30)); print("left:", left)
assert left == ["Cornelius Fairweather"]
# independent confirmations
CONFIRM = [
    ("Cases 11 + 14", "card 0417 is Cornelius's; 0417 borrowed Poisonous Plants of the Northern Garden, Oct 20 - Nov 3"),
    ("Cases 18 + 45", "Winnie expected someone 'about the house' on Oct 30; his register: 'Oct. 30 · appraisal, Marsh, 14 Bellwether Ln.'"),
    ("Cases 45 + 50", "the blue tin in Winnie's pantry is marked #212: his 'blue tole tea tin, Victorian', acquired Oct 28, not for sale"),
    ("Cases 22 + 38", "'The 1789 paper glows. It shouldn't.' / paper made before 1950 doesn't glow; the Charter, from Fairweather Antiques, glows"),
    ("Cases 41 + 47", "'I will speak to the seller myself on Thursday the 30th' / the $2,000,000 claim rests only on the 1789 Charter"),
]
for c, f in CONFIRM: print(f"  {c:14s} {f}")
print("answer: Cornelius Fairweather; foxglove in a look-alike tin swapped on Oct 30; to hide the forged Charter and keep the mill claim")
