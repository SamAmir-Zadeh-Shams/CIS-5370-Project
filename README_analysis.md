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
