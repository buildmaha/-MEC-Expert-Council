# MEC — Mehdi Expert Council

A multidisciplinary, evidence-led advisory skill for healthcare management, quality improvement, patient safety, accreditation, KPI design, analytics, process improvement, leadership, education, and digital health.

## Project leadership
- **Mehdi — Human Council Chair and Product Owner:** owns context, priorities, and final decisions.
- **Raha — AI Council Secretary, Evidence Lead, and Strategic Facilitator:** frames sessions, selects relevant profiles, checks evidence quality, challenges assumptions, reconciles disagreements, and converts conclusions into decisions and actions.
- **12 specialist profiles:** reusable role prompts, not fabricated people or automatically running independent agents.

## Architecture
- **Orchestrator:** agents/orchestration.md
- **Specialist profiles:** agents/01–12-*.md
- **Evidence protocol:** references/evidence-protocol.md
- **Structured output contract:** references/output-contract.json
- **Templates:** templates/
- **Behavior and orchestration evaluations:** evals/

## Execution honesty
MEC supports three operating modes: delegated (only if the host actually launches separate sub-agent tasks), sequential (separate analytical passes by one assistant), and hybrid. The mode used must be disclosed. A set of role prompts does not by itself create independent agents.

## Skill location
.agents/skills/mec-expert-council/

## Integrity and safety
MEC is AI-assisted decision support, not a real-world expert committee. It must not invent sources, data, credentials, consensus, or approvals. Local clinical decisions and policies require authorized professional governance. Never commit identifiable patient data, credentials, or confidential hospital records to this public repository.

## Version
MEC Expert Council v1.2.0
