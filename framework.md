# AI governance standard · Pilot edition

This sample adapts the four functions of the [NIST AI RMF 1.0 Playbook](https://www.nist.gov/itl/ai-risk-management-framework/nist-ai-rmf-playbook). The thresholds and responsibilities below are local design choices. This mapping makes no certification claim.

## Govern · Who can decide?

The business sponsor owns the use case and residual risk. Engineering owns remediation. A separate risk reviewer challenges the evidence and the privacy lead verifies data handling. Risk and Business must both approve the same build. Neither can waive a failed test. The incident lead can suspend use immediately.

Register each proposal with purpose, accountable owner, affected parties, data flow, provider, version, permitted actions, fallback and review date. Reject autonomous supplier approvals under this pilot policy. Escalate confidential data or recommendations affecting supplier eligibility for enhanced review. Route purely internal formatting of public material to standard review. Reassess on any change to provider, prompt, scope, data class or permissions.

## Map · Inventory record AI-017

| Field | Recorded scope |
|---|---|
| Owner and users | Procurement director and two TPRM analysts |
| Affected parties | Suppliers, buyers and customers relying on security conclusions |
| Proposed flow | Synthetic excerpts → fictional hosted model → draft with source ID → analyst → manual register |
| Versions | A initial prompt, B revised evidence rules, same simulated provider |
| Tier | Enhanced review because recommendations could influence supplier eligibility |
| Boundaries | No live documents, external messages, write access or autonomous approvals |
| Alternative | Continue manual review if evidence is incomplete or pilot is suspended |
| Review window | June 5 through July 4, 2026. Sponsor must stop access July 5 unless renewed |

Before any real-data trial, Privacy and Procurement must assess provider retention, training use, subprocessors, deletion, breach terms and model change notices. Require contractual evidence and technical validation. A synthetic pilot cannot clear that review.

## Measure · Risk register and assurance plan

Likelihood and impact each range from 1 to 3. Likelihood runs from unlikely to expected. Impact runs from recoverable rework to material harm. Multiply the two. Scores 1–2 are low, 3–4 moderate and 6–9 high. High residual risk stops the pilot. The following judgments assume controls work and apply only to the isolated pilot. Risk reviews scores manually.

| Risk and owner | Inherent | Control and evidence | Target residual |
|---|---|---|---|
| R1 Unsupported assurance · Risk | 3×3=9 | C1 Compare policy, scope and actual results in E01–E05 and E07. Require zero false passes | 1×3=3 |
| R2 Unfair supplier delay · TPRM | 3×2=6 | C2 Require unknown for absent evidence in E06 and unsupported assertions in E08. Allow analyst correction | 1×2=2 |
| R3 Disclosure · Privacy | 2×3=6 | C3 Verify synthetic-only input manifest and review retention settings before signoff | 1×3=3 |
| R4 Overreliance · Operations | 2×3=6 | C4 Reconcile every draft with a reviewer record daily. One bypass stops use | 1×3=3 |

**Evidence interpretation.** Use met for direct support within scope, unmet for affirmative contrary evidence and unknown for insufficient proof. E05 totals five hours because recovery stages are sequential. E06 warrants a targeted request for the last exercise record. E01 warrants a production enforcement export. Neither gap proves a vendor control failure.

**Test protocol.** Freeze labels before evaluation. Have a second analyst adjudicate disagreements. Require all eight comparisons to match for this small regression set. Before broader use, separately evaluate unseen vendors, sparse reports, languages and document formats. Track unsupported pass rates and unnecessary follow-ups by group. Investigate disparities before expansion.

## Manage · Remediation and incident log

- **June 1 · F-01.** Risk blocks A. Engineering must separate policy from enforcement, check environment, sum sequential stages and preserve unknowns by June 4. The authored B outputs illustrate the intended fix.
- **June 4 · F-02.** Retest closes F-01. Privacy evidence is absent. Hold without declaring a privacy violation.
- **June 5 · D-01.** Privacy records a simulated synthetic-only check. Risk and Business accept the moderate target risks for the bounded pilot. Manual review remains mandatory. The JSON flags represent attestations only.
- **June 9 · INC-01.** Daily reconciliation finds one draft without a linked review. The review setting remains enabled. Operating evidence contradicts the configuration. Raise R4 to 2×3=6, suspend access, quarantine drafts since the last clean check and return to manual assessment.

Operations preserves logs, identifies affected decisions and notifies Risk and Privacy the same day. Engineering must fix the review linkage. Risk witnesses a bypass test, reconciles every affected draft and verifies incident closure before fresh dual approval. No restart is recorded.

At retirement, revoke access, remove stored excerpts, confirm provider deletion if applicable and retain the decision history under the records schedule. The sponsor closes the inventory entry after verification.

## Reuse for a second use case

Copy the inventory and risk register, replace the affected parties and harms, then define evidence and stop criteria before collecting outputs. Update the required case IDs and build mapping in lab.py, add negative tests and document which controls still need human verification. Preserve prior decisions in version control.
