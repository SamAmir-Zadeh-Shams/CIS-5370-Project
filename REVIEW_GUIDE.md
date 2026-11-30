# Incident Review Guide (Selection Stage)

Purpose: so all three of us apply the same rules when deciding whether a
candidate incident is accepted or excluded. If we change a rule, we update
this file and note it in the Change Log at the bottom.

Rules marked [INSTRUCTOR] come from Professor Sun's email reply.

## 1. Selection rule (from the assignment)

- Dataset: Ransomware Decade, version 1.0.0 (https://zenodo.org/records/15571866)
- Filter: sector = Healthcare, incident-date in 2020-2023
- Within each year, sort by SHA-256 of the uuid (UTF-8 string, lowercase hex
  digest, ascending). `select_incidents.py` writes the ordered lists to
  `candidates_<year>.csv`.
- Walk each year's list **in rank order starting at rank 1**. Take the first
  six eligible records per year (24 total).
- Never skip ahead. Never reorder. Every record we examine gets a row in that
  year's log (`exclusion_log_<year>.csv`), whether accepted or excluded.

## 2. The three eligibility questions

Answer in this order. Stop at the first "no".

### Q1. Is the attacked organization itself a healthcare delivery organization?

Test: "Does the organization that was hit provide services directly to
patients?" [INSTRUCTOR]

| Victim type | Decision |
|---|---|
| Hospital, health system, medical center | Accept |
| Clinic, physician group, urgent care, community health center | Accept |
| Dental office | Accept (if it serves patients directly) [INSTRUCTOR] |
| Diagnostic laboratory | Accept (if it serves patients directly) [INSTRUCTOR] |
| Pharmacy | Accept (if it serves patients directly) [INSTRUCTOR] |
| Nursing home / long-term care facility | Accept (if it serves patients directly) [INSTRUCTOR] |
| Behavioral-health center | Accept (if it serves patients directly) [INSTRUCTOR] |
| Health insurer / health plan | Exclude |
| Pharmaceutical / drug manufacturer | Exclude |
| Software, EHR, billing, or IT vendor serving providers | Exclude (even if hospitals were affected downstream) |
| University or school | Exclude, unless the attacked entity is its hospital/medical center |

Note on pharmacies vs. pharma: a pharmacy that dispenses to patients is
eligible; a drug manufacturer or distributor is not.

Note on labs: if a lab only processes samples for other organizations and has
no direct patient service, write `direct patient service unclear` in `notes`
and discuss as a team before deciding.

**Parent companies** [INSTRUCTOR]: if the victim is a parent company, accept
only if a source shows that its healthcare delivery operations or facilities
were affected. Simply owning hospitals or clinics is not enough. Record the
supporting source in `source_url` and the reasoning in `notes`.

### Q2. Does a public source support that it was ransomware?

Acceptable support (at least one) [INSTRUCTOR]:
- A statement from the affected organization calling it ransomware
- A government agency statement or advisory describing it as ransomware
- A reliable news report that independently reports ransomware (names a
  ransomware group or variant, or describes encryption plus a ransom demand)

Not sufficient [INSTRUCTOR]:
- A claim made only by the attackers (e.g., on a leak site)
- A news report that simply repeats the attackers' claim
- Descriptions like "cyberattack", "cybersecurity incident", "network
  outage", "unauthorized access", or "malware" with no ransomware support

Record the strength in `evidence_type`:
- `org confirmed`
- `government`
- `media reported` (independent reporting, not merely repeating attackers)

### Q3. Is it a duplicate?

Same victim AND same attack as a record already handled -> exclude and
write `duplicate of rank N`. The same organization attacked in a different
incident is a separate incident, not a duplicate.

## 3. What NOT to use when deciding

- How much disruption or recovery detail the sources report. Sparse
  reporting is NOT a reason to exclude. If details are unavailable, they are
  coded "not reported" in the coding stage [INSTRUCTOR].
- The dataset's own impact/recovery columns (e.g., "Patient Care Disruption").
- How large, famous, or interesting the organization is.
- Convenience (skipping to an easier record).

## 4. Per-record procedure

1. Run `python review.py YEAR RANK`.
2. Apply Q1 from the name (look the organization up if unclear). If it fails,
   log the exclusion; no need to read every source.
3. If Q1 passes, open the source links and search each page for "ransomware".
4. Apply Q2 and Q3. For Q2, check who is the origin of the ransomware claim:
   the organization, a government agency, or independent reporting.
5. Add ONE row to your year's log file.
6. Stop each year once six records are accepted.

## 5. Log format (`exclusion_log_<year>.csv`, one file per year)

Header:

    year,rank_in_year,uuid,victim,decision,reason,source_url,evidence_type,reviewer,notes

- `decision`: `accepted` or `excluded`
- `reason`: use the standard wording below
- `source_url`: the URL(s) actually read that justify the decision.
  Multiple URLs separated by a semicolon (`;`), never a comma.
- `evidence_type`: `org confirmed`, `government`, `media reported`, or `n/a`
  for exclusions that failed before Q2
- `reviewer`: your initials
- `notes`: conflicts, doubts, date discrepancies (wrap in double quotes if
  it contains a comma)

Edit CSVs in VS Code, not Excel (Excel can reformat IDs and dates).

### Standard reason wording

- `not a care delivery organization (insurer)`
- `not a care delivery organization (pharmaceutical manufacturer)`
- `not a care delivery organization (technology vendor)`
- `not a care delivery organization (other: <what it is>)`
- `parent company; no evidence its care delivery operations were affected`
- `ransomware supported only by attacker claim`
- `no public source confirming ransomware`
- `no accessible source confirming ransomware`
- `duplicate of rank N`
- `eligible: <org type>; ransomware confirmed by <org statement / government / media>`

## 6. Handling tricky situations

- **Dead or paywalled link:** try web.archive.org or search the organization
  name plus "ransomware". If nothing can be verified, exclude with
  `no accessible source confirming ransomware`.
- **Sources conflict:** accept if at least one qualifying source (Q2) clearly
  says ransomware; record the conflict in `notes`.
- **Date mismatch** between the dataset and articles: use the dataset's
  `incident-date` for selection; record the discrepancy in `notes`.
- **Unsure about a case:** do not decide alone. Add it to section 7, discuss
  as a team, and apply the decision to all similar cases.

## 7. Decisions and open questions

### Resolved (Professor Sun's email)

| Question | Decision |
|---|---|
| Do dental offices, labs, pharmacies, nursing homes, behavioral-health centers count? | Yes, if they provide services directly to patients |
| Is attacker-claim-only evidence enough? | No. Need the affected org, a government agency, or a reliable news report. News repeating the attackers' claim is not enough |
| Parent company that owns clinics/hospitals? | Eligible only with evidence its healthcare delivery operations or facilities were affected. Ownership alone is not enough |
| Must an incident show service disruption/recovery to be included? | No. If unavailable, code "not reported" |

### Still open

| Question | Status |
|---|---|
| Is AI assistance allowed, and must it be disclosed? | Awaiting reply |
| Is our SHA-256 convention (hex digest, UTF-8 uuid, ascending) correct? | Awaiting reply |
| Is keeping dataset files out of the repo acceptable? How should the instructor access a private repo? | Awaiting reply |
| Due dates and presentation slot | Awaiting reply / check Canvas |

## 8. Workflow rules

- Each person edits only their own year's log file.
- `git pull` before starting; `git push` when stopping.
- Never commit anything from `data/` or `candidates_*.csv` (dataset license
  is CC BY-NC-ND 4.0; both are in `.gitignore`).
- Reviewer initials on every row. These feed the collaboration table.