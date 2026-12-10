# Independent coding comparison

The 2021 independent review was compared with the original 2021 coding. The 2023 review was recovered from the original populated template. Its reviewer field was missing, so six rows were shifted one column to the left. The repaired file preserves the codes and evidence. The raw rows are preserved in independent_coding_2023_original_rows.csv. The template is now blank for future reviews.

The 2023 reviewer attribution must be confirmed by the team. No reviewer name has been assigned without confirmation. The original comparison gives 26 agreements out of 42 decisions for 2021 and 40 out of 42 for 2023. The combined result is 66 out of 84, or 78.6 percent, subject to confirmation of the reviews. Agreement is exact equality of code sets using extract_codes from analyze_incidents.py. Code order is ignored and unknown codes count as recorded decisions.

## Reconciliation

coding_resolution_proposals.csv contains suggested codes and explanations for all 18 disagreements based on the evidence notes in the repository. These are proposals, not verified reviewer decisions. Both reviewers should check the linked sources and approve or correct each proposal. Record the final codes in Final_agreed_codes and update Reviewer_status only after approval. Then copy the approved decisions and any accepted guide clarifications to the existing comparison files. Keep the original Codes_A, Codes_B and Agreement fields unchanged. The initial agreement rate must not be recalculated using reconciled codes.

The Methodist Family Health record needs a separate eligibility check because the reported incident involved a business associate. The evidence status proposal does not resolve that question. The Barlow record needs verification of the conflicting care reports.

If the final agreed codes differ from the original yearly coding files, update the yearly files with the verified supporting evidence and run python analyze_incidents.py again. Update the report and graphs from the new output. Do not overwrite original decisions or claim that reconciliation is complete before the reviewers approve the results.
