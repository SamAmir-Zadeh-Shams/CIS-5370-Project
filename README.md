# CIS 5370 Final Project: Healthcare Ransomware Disruption and Recovery

This repository contains the code and records for a source backed analysis of 24 healthcare
ransomware incidents (containing six per year from 2020-2023) selected from version 1.0.0 of the Ransomware
Decade dataset. It covers incident selection, evidence coding, and the resulting tables and figures.

## select_incidents.py

**Purpose.** Applies the fixed selection rule so that the order in which incidents are reviewed is
reproducible and cannot be influenced by the reviewers.

**Input.** `data/incidents.csv` (Ransomware Decade, version 1.0.0).

**Output.** `candidates_2020.csv` through `candidates_2023.csv` with the columns `rank_in_year`,
`uuid`, `victim`, `sector`, `incident-date`, `sources`, `year`, and `uuid_sha256`. The script also
prints the sector counts, the number of unparseable dates, and the number of candidates per year.

**Selection rule.**
1. Keep records where `sector` is `Healthcare`.
2. Keep records whose `incident-date` falls in 2020-2023.
3. Compute the SHA-256 hash of each `uuid` (UTF-8 string, lowercase hexadecimal digest).
4. Sort ascending by year, then by hash. `rank_in_year` starts at 1 within each year.

The script is deterministic: the same input file always produces identical output.
Expected counts for version 1.0.0: 2020 = 124, 2021 = 187, 2022 = 136, 2023 = 223 candidates.

**What it does not do.** It does not decide eligibility. Reviewers walk each year's list in rank
order starting at rank 1, check whether the record is a healthcare delivery organization with a
public source supporting ransomware and is not a duplicate, log every record examined in the
exclusion log, and stop after six accepted records.

## finalize_selection.py

**Purpose.** Combines the accepted incidents from the four exclusion logs into the final list of
24 incident IDs, after checking that the selection rules were followed.

**Input.** `exclusion_log_<year>.csv` for each year, with the columns `year`, `rank_in_year`,
`uuid`, `victim`, `decision`, `reason`, `source_url`, `evidence_type`, `reviewer`, `notes`.
If `candidates_<year>.csv` is present, logged UUIDs are also compared against it.

**Output.** `selected_incidents.csv` with the columns `incident_no`, `year`, `rank_in_year`,
`uuid`, and `victim`. `incident_no` runs from 1 to 24, ordered by year and then rank. The file is
written only if every check passes.

**Checks.**
- A log exists for every year.
- Ranks run 1, 2, 3, ... with no skipped or repeated rank.
- `decision` is either `accepted` or `excluded`.
- Exactly six records are accepted per year.
- No rows are logged after the sixth accepted record.
- Logged UUIDs match the regenerated candidate list, when it is present.

If any check fails, the script prints the list of problems instead of writing the file.

# Incident analysis

This script reads the coding files for all four years. It checks that the incident IDs match the accepted cases in the exclusion logs. It then makes tables and graphs showing the codes used in each year.

## How to run it

Open a terminal in the main project folder and run these commands.

```bash
python -m pip install matplotlib
python analyze_incidents.py
```

If some years are not finished yet, use this command to get draft results.

```bash
python analyze_incidents.py --allow-partial
```

The results will be saved in the analysis_results folder. Check validation.txt first to see if anything is missing or duplicated.

## How to read the results

Each code is counted once per incident. An incident can have several codes, so the totals can be higher than the number of incidents. Unknown does not mean that a service was unaffected. The service and care effect table shows codes found in the same incident. It does not prove that one caused the other. Check the sources before making that claim.

The results only describe our selected incidents. Some incidents come from the same attack. We cannot use these counts to estimate how often all hospitals are affected by ransomware.

## Independent coding

Pick at least six incidents to review. Both reviewers should use the same incident IDs and the coding guide. Fill out separate copies of independent_coding_template.csv without looking at the other person's answers.

Once both reviews are done, use coding_comparison_template.csv to compare the codes in each category. The order of the codes does not matter. Write down any differences, why they happened, the codes we agree on and any changes to the guide.

The templates are blank until we do the actual reviews.
