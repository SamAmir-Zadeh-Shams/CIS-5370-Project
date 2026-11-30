# Incident Review Guide (Selection Stage)

Purpose: so all three of us apply the same rules when deciding whether a
candidate incident is accepted or excluded. If we change a rule, we update
this file and note it in the Change Log at the bottom.

## 1. Selection rule (from the assignment)

- Dataset: Ransomware Decade, version 1.0.0 (https://zenodo.org/records/15571866)
- Filter: sector = Healthcare, incident-date in 2020-2023
- Within each year, sort by SHA-256 of the uuid (UTF-8 string, lowercase hex
  digest, ascending). `select_incidents.py` writes the ordered lists to
  `candidates_<year>.csv`.
- Walk each year's list **in rank order starting at rank 1**. Take the first
  six eligible records per year (24 total).
- Never skip ahead. Never reorder. Every record we examine gets a row in
  `exclusion_log.csv`, whether accepted or excluded.

## 2. The three eligibility questions

Answer in this order. Stop at the first "no".

### Q1. Is the attacked organization itself a healthcare delivery organization?

| Victim type | Decision |
|---|---|
| Hospital, health system, medical center | Accept |
| Clinic, physician group, urgent care, community health center | Accept |
| Health insurer / health plan | Exclude |
| Pharmaceutical / drug manufacturer | Exclude |
| Software, EHR, billing, or IT vendor serving providers | Exclude (even if hospitals were affected downstream) |
| University or school | Exclude, unless the attacked entity is its hospital/medical center |
| Dental office, lab, pharmacy, nursing home, behavioral-health center | PENDING (see section 7) |

Test: "Does the organization that was hit treat patients?"

### Q2. Does a public source support that it was ransomware?

Acceptable support (at least one):
- The organization's own statement calling it ransomware
- A news report saying ransomware, naming a ransomware group/variant, or
  describing encryption plus a ransom demand
- A government or law enforcement advisory describing it as ransomware

Not enough on their own: "cyberattack", "cybersecurity incident",
"network outage", "unauthorized access", "malware".

Record the strength in `evidence_type`:
- `org confirmed`
- `media reported`
- `attacker claimed only` (weak; PENDING, see section 7)

### Q3. Is it a duplicate?

Same victim AND same attack as a record already handled -> exclude and
write `duplicate of rank N`. The same organization attacked in a different
incident is a separate incident, not a duplicate.

## 3. What NOT to use when deciding

- How much disruption or recovery detail the sources report. Sparse
  reporting is NOT a reason to exclude (assignment rule).
- The dataset's own impact/recovery columns (e.g., "Patient Care Disruption").
- How large, famous, or interesting the organization is.
- Convenience (skipping to an easier record).

## 4. Per-record procedure

1. Run `python review.py YEAR RANK`.
2. Apply Q1 from the name (look the organization up if unclear). If it fails,
   log the exclusion; no need to read every source.
3. If Q1 passes, open the source links and search each page for "ransomware".
4. Apply Q2 and Q3.
5. Add ONE row to `exclusion_log.csv`.
6. Stop each year once six records are accepted.

## 5. Log format (`exclusion_log.csv`)

Header:

    year,rank_in_year,uuid,victim,decision,reason,source_url,evidence_type,reviewer,notes

- `decision`: `accepted` or `excluded`
- `reason`: use the standard wording below
- `source_url`: the URL(s) actually read that justify the decision.
  Multiple URLs separated by a semicolon (`;`), never a comma.
- `evidence_type`: `org confirmed`, `media reported`, `attacker claimed only`,
  or `n/a` for exclusions that failed Q1
- `reviewer`: your initials
- `notes`: conflicts, doubts, date discrepancies (wrap in double quotes if
  it contains a comma)

Edit the CSV in VS Code, not Excel (Excel can reformat IDs and dates).

### Standard reason wording

- `not a care delivery organization (insurer)`
- `not a care delivery organization (pharmaceutical manufacturer)`
- `not a care delivery organization (technology vendor)`
- `not a care delivery organization (other: <what it is>)`
- `no public source confirming ransomware`
- `no accessible source confirming ransomware`
- `duplicate of rank N`
- `eligible: <org type>; ransomware confirmed by <org statement / media>`

## 6. Handling tricky situations

- **Dead or paywalled link:** try web.archive.org or search the organization
  name plus "ransomware". If nothing can be verified, exclude with
  `no accessible source confirming ransomware`.
- **Sources conflict:** accept if at least one credible source clearly says
  ransomware; record the conflict in `notes`.
- **Date mismatch** between the dataset and articles: use the dataset's
  `incident-date` for selection; record the discrepancy in `notes`.
- **Unsure about a case:** do not decide alone. Add it to section 7, discuss
  as a team, and apply the decision to all similar cases.

## 7. Open questions / team decisions

| Question | Status | Decision |
|---|---|---|
| Do dental offices, labs, pharmacies, nursing homes, behavioral-health centers count as care delivery organizations? | PENDING (ask instructor) | |
| Is attacker-claim-only evidence (leak site) enough for "public source supports ransomware"? | PENDING (ask instructor) | |
| Parent company owns a clinic network: which entity counts as the victim? | PENDING | |

## 8. Workflow rules

- Commit `exclusion_log.csv` and this guide often, with clear messages.
- Never commit anything from `data/` or `candidates_*.csv` (dataset license
  is CC BY-NC-ND 4.0; both are in `.gitignore`).
- Reviewer initials on every row. These feed the collaboration table.

## Change Log

- (date) Initial version.