# Operator Manual

## Purpose
Use this application to generate training SOPs for synthetic scenarios. It supports, but does not replace, qualified human operators.

## Intended users
Mental wellness program staff, safety coordinators, supervisors, and developers using synthetic test data.

## Installation
Create Python 3.11+ environment, install `requirements.txt`, and keep `LLM_PROVIDER=mock` unless a reviewed real-provider integration is needed.

## Running
- `python -m app --help`
- `python -m app list-scenarios`
- `python -m app run --scenario SC001 --provider mock`
- `python -m app generate-sop --scenario SC001`
- `python -m app validate`
- `python -m app evaluate`
- `python -m app show-report`

## Risk categories
- **Routine:** wellness or stress concern; supportive resources and check-in.
- **Elevated:** prompt qualified professional review.
- **Urgent:** prompt qualified intervention and local crisis support.
- **Potential immediate emergency:** immediate locally verified emergency escalation.

## Human approval
Every output is labeled `required`. A qualified, authorized person must review the scenario, jurisdiction-specific action, sources, and follow-up before operational use.

## Emergency escalation
Do not use US 988 or any sample number as a local universal emergency number. Verify local emergency services, crisis lines, safeguarding routes, and organizational policy first.

## Reading outputs
Markdown and JSON SOPs appear under `outputs/sop/`. Reports appear under `outputs/reports/`; `LATEST.txt` identifies the latest scenario.

## Troubleshooting
Use mock mode for offline operation. If a scenario is missing, run `list-scenarios`. If an API key is missing, the real provider returns an explicit error; use mock mode. Never enter real patient or student data.
