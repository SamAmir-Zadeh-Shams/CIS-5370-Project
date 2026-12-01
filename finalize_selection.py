# reads the four per-year logs, checks that the rules are followed, and writes the final list

import glob
import os
import pandas as pd

problems = []
selected = []

for year in [2020, 2021, 2022, 2023]:
    path = f"exclusion_log_{year}.csv"
    if not os.path.exists(path):
        problems.append(f"{year}: missing {path}")
        continue

    log = pd.read_csv(path).sort_values("rank_in_year").reset_index(drop=True)

    # Prevents skipping ranks
    expected = list(range(1, len(log) + 1))
    if list(log["rank_in_year"]) != expected:
        problems.append(f"{year}: ranks are not contiguous from 1 (skipped or duplicated rank)")

    # Ensures decisions are valid
    bad = log[~log["decision"].isin(["accepted", "excluded"])]
    if len(bad):
        problems.append(f"{year}: invalid decision values at ranks {list(bad['rank_in_year'])}")

    # Ensures exactly six are accepted, and review stops at the sixth
    accepted = log[log["decision"] == "accepted"]
    if len(accepted) != 6:
        problems.append(f"{year}: {len(accepted)} accepted (need exactly 6)")
    elif log.index[log["decision"] == "accepted"][-1] != len(log) - 1:
        problems.append(f"{year}: rows exist after the 6th accepted record")

    # Cross-check against the regenerated candidate list
    cand_path = f"candidates_{year}.csv"
    if os.path.exists(cand_path):
        cand = pd.read_csv(cand_path).set_index("rank_in_year")
        for _, r in log.iterrows():
            if r["rank_in_year"] in cand.index and cand.loc[r["rank_in_year"], "uuid"] != r["uuid"]:
                problems.append(f"{year}: uuid mismatch at rank {r['rank_in_year']}")

    selected.append(accepted[["year", "rank_in_year", "uuid", "victim"]])

if problems:
    print("PROBLEMS FOUND:")
    for p in problems:
        print(" -", p)
else:
    final = pd.concat(selected, ignore_index=True)
    final.insert(0, "incident_no", range(1, len(final) + 1))
    final.to_csv("selected_incidents.csv", index=False)
    print(f"OK: wrote selected_incidents.csv with {len(final)} incidents")