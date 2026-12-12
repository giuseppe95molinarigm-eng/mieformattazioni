"""Case 33 — From the Archives (EVIDENCE, three stars, ◆). Written check: each suspect's alibi names an event on
Tuesday April 22; the Gazette's dated clippings (records, true) say whether that event really happened that night.
Printed programs and schedules made weeks earlier are NOT proof that an event took place.
Finale thread: the VICKERY folder also holds last year's clipping: mayor at the state convention Oct 27 - Nov 1."""
ALIBIS = {  # suspect: (claimed event Tuesday night, what the April 24 Gazette says happened Tuesday)
    "Ford":     ("Press Association dinner, Concord", "postponed from Tuesday to next Tuesday the 29th (ice storm)"),
    "Delbert":  ("county basketball final, high school", "played Tuesday night, moved from Monday by the ice storm"),
    "Petra":    ("film premiere, Carver Junction Cinema", "opened Tuesday night; photo of the line shows Petra Lomax"),
    "Lorraine": ("State Mayors' spring session, Concord", "Mayor Vickery addressed the session Tuesday evening"),
}
HAPPENED = {"Ford": False, "Delbert": True, "Petra": True, "Lorraine": True}
PRINTED_SCHEDULE = {"Ford": "Tuesday 22", "Delbert": "Monday 21"}   # what the old printed papers say
for s, (ev, clip) in ALIBIS.items():
    print(f"  {s:8s} claims {ev:40s} -> clipping: {clip:62s} -> alibi {'holds' if HAPPENED[s] else 'FALSE'}")
naive = [s for s, d in PRINTED_SCHEDULE.items() if d != "Tuesday 22"]
print("false alibi:", [s for s, h in HAPPENED.items() if not h], "| trusting the printed schedules instead:", naive)
