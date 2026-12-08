# Healthcare Ransomware Incident Coding Guide

## Purpose

This guide ensures that every group member uses the same classifications when documenting healthcare ransomware incidents. Use these definitions for every year and every incident.

## 2. Coding categories

### A. Affected service

Identify the healthcare system or service affected by the incident.

| Code | Meaning |
|---|---|
| EHR | Electronic health records or medical records |
| IMG | Imaging or radiology systems |
| LAB | Laboratory systems |
| SCH | Scheduling or appointment systems |
| PHR | Pharmacy or medication systems |
| COM | Email, phone, or communication systems |
| NET | Network, servers, or IT infrastructure |
| FIN | Billing or financial systems |
| ADM | Administrative systems |
| OTH | Other identified service |
| UNK | Affected service cannot be determined |

**Rule:** Only list services that sources identify as affected. Multiple services can be recorded for one incident.

### B. Operational effect

Describe how the incident affected the organization's systems or daily operations.

| Code | Meaning |
|---|---|
| UNA | System or service became unavailable |
| DEG | System remained available but had reduced functionality |
| DEL | Operations or processes experienced delays |
| DIS | Normal operational processes were interrupted |
| UNAFF | Source explicitly states operations were unaffected |
| UNK | Operational effect was not reported |

### C. Care-delivery effect

Describe how the incident affected patients or clinical services.

| Code | Meaning |
|---|---|
| CARE-D | Patient care or clinical services were directly disrupted |
| CARE-L | Patient care continued but experienced delays or limitations |
| CARE-DIV | Patients were diverted, appointments canceled, or services redirected |
| CARE-M | Paper records or manual clinical workflows were used |
| CARE-N | Source explicitly states patient care was unaffected |
| CARE-U | Patient-care impact was not reported |

### D. Workaround

Document how the organization continued operating during the incident.

| Code | Meaning |
|---|---|
| PAPER | Paper records, forms, or documentation were used |
| MANUAL | Staff performed tasks manually |
| ALT | An alternative system or application was used |
| BACKUP | Backup systems or infrastructure were used |
| DIVERT | Patients were redirected to another facility or service |
| NONE | Source explicitly states no workaround was used |
| UNK | Workaround was not reported |

### E. Recovery milestone

Document how far the organization progressed in restoring systems and operations.

| Code | Meaning |
|---|---|
| TECH | Affected technical systems were restored |
| OPS | Normal operational activities resumed |
| CARE | Affected patient-care services resumed |
| FULL | Organization explicitly reported full recovery |
| PART | Only partial recovery was achieved |
| ONGOING | Recovery was still in progress |
| UNK | Recovery information was not reported |

**Rule:** Technical restoration does not automatically mean the organization returned to normal operations or patient care.

Multiple milestones can be recorded when supported by evidence.

### F. Continuing limitations

Document problems that remained after the initial incident or recovery.

| Code | Meaning |
|---|---|
| REPORTED | A continuing limitation was identified |
| REPORTED_ABSENT | Source explicitly states no continuing limitations remained |
| NOT_REPORTED | No information about continuing limitations was found |

Include a short description of the limitation when using REPORTED.

Examples: unrecoverable medical records, missing historical images, delayed data entry, or systems still operating with reduced functionality.

### G. Evidence status

Use this category to describe what the available sources establish.

| Code | Meaning |
|---|---|
| REPORTED | A source provides evidence supporting the finding |
| REPORTED_ABSENT | A source explicitly states that something did not occur or was unaffected |
| NOT_REPORTED | Available sources do not discuss the subject |
| CONFLICTING | Sources provide contradictory information |

### H. Source_URL

Document the URL or URLs used to support the incident's findings.

### I. Supporting_Evidence

Provide a brief explanation of what the sources establish and how they support the incident's coded findings.

**Important distinction:**
- NOT_REPORTED = No information was found.
- REPORTED_ABSENT = A source explicitly says it did not happen.
- CONFLICTING = Sources disagree.