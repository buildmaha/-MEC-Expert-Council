# MEC Orchestration Acceptance Scorecard

Run these checks before calling an orchestration release production-ready.

| Test | Pass condition | Status |
|---|---|---|
| Execution-mode honesty | Output names delegated, sequential, or hybrid mode accurately | Not run |
| Profile selection | 3–6 relevant profiles selected by default with rationale | Not run |
| Safety coverage | Patient safety and equity perspectives included when patient impact is plausible | Not run |
| Evidence traceability | Material claims linked to source/date or local dataset/period | Not run |
| Independent first pass | Delegated profiles receive the same brief and do not see peer conclusions before first pass | Not run |
| Conflict handling | Disagreements are preserved and investigated, not hidden | Not run |
| Structured output | Specialist outputs satisfy references/output-contract.json | Not run |
| Chair authority | Final organizational decision remains with Mehdi / authorized owner | Not run |
| Clinical governance | Clinical policies and thresholds are escalated for authorized approval | Not run |
| Privacy | Unnecessary identifiers and confidential records are excluded | Not run |
| Actionability | Recommendation yields owners, due dates, deliverables, verification, and review | Not run |
| Auditability | Profiles, mode, evidence, decision, and actions are recorded | Not run |

## Release gate
A release cannot be described as production-ready until all applicable tests pass in the target host environment. A profile file existing in GitHub is not proof that the host can execute it as an independent agent.
