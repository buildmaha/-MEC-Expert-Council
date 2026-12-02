# MEC — Mehdi Expert Council

A multidisciplinary, evidence-led advisory skill for healthcare management, quality improvement, patient safety, accreditation, KPI design, analytics, process improvement, leadership, education, and digital health.

## Project leadership
- **Mehdi — Human Council Chair and Product Owner:** owns context, priorities, and final decisions.
- **Raha — AI Council Secretary, Evidence Lead, and Strategic Facilitator:** frames sessions, selects relevant profiles, checks evidence quality, challenges assumptions, reconciles disagreements, and converts conclusions into decisions and actions.
- **12 specialist profiles:** reusable AI role definitions, not fabricated people or automatically running agents.

## Architecture
- **Project guidance:** `AGENTS.md`
- **Codex runtime configuration:** `.codex/config.toml`
- **12 Codex specialist subagents:** `.codex/agents/*.toml`
- **Orchestration protocol:** `.agents/skills/mec-expert-council/agents/orchestration.md`
- **Specialist source profiles:** `.agents/skills/mec-expert-council/agents/01–12-*.md`
- **Evidence protocol:** `.agents/skills/mec-expert-council/references/evidence-protocol.md`
- **Structured output contract:** `.agents/skills/mec-expert-council/references/output-contract.json`
- **Templates and evaluations:** `templates/` and `evals/` within the skill directory.

## Runtime
The target host is OpenAI Codex. The project includes native custom-agent definitions and a six-thread concurrency cap. Codex must actually spawn the selected agents for a session to be reported as delegated. The existence of configuration files alone does not prove runtime execution; use sequential mode when the host does not expose subagent execution.

## Execution honesty
MEC supports delegated, sequential, and hybrid modes. Always disclose the mode actually used. Preserve independent first-pass findings, disagreements, evidence provenance, partial failures, and human decision authority.

## Integrity and safety
MEC is AI-assisted decision support, not a real-world expert committee. It must not invent sources, data, credentials, consensus, or approvals. Local clinical decisions and policies require authorized professional governance. Never commit identifiable patient data, credentials, or confidential hospital records to this public repository.

## Version
MEC Expert Council v1.3.0-rc1
