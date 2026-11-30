"""Henderson walking tour v3 — assembled data."""
from tour_data_main1 import MAIN1
from tour_data_main2 import MAIN2
from tour_data_beyond import BEYOND, OPENER, CLOSER
from tour_data_homes import HOMES

SECTIONS = [
 ("main", "Main Street", "From the river west, building by building.", "M", MAIN1 + MAIN2),
 ("beyond", "Beyond Main Street", "Parks, churches, School Hill and the cemetery.", "B", BEYOND),
 ("homes", "Historic Homes", "Some of Henderson's oldest houses. Most are private homes: please view from the sidewalk.", "H", HOMES),
]
ALL = []
for key, title, sub, pre, items in SECTIONS:
    for i, st in enumerate(items, 1):
        st["sec"] = key; st["code"] = f"{pre}{i}"; st.setdefault("private", False); st.setdefault("today", None)
        ALL.append(st)
EXTRA = [OPENER, CLOSER]

# Spoken-only replacements so the AI narrator pronounces local names correctly.
SAY = {"Schuette's": "Shooties", "Schuette": "Shooty", "Wagar's": "Waggers", "Wagar": "Wagger",
       "Toody's": "Two-Dees", "HeArt": "Heart", "M. R. Bly": "M R Bly", "3.2 beer": "three-two beer",
       "U.S.–Dakota": "U.S. Dakota", "Hasky's": "Haskies"}
