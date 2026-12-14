# Requirements Traceability

| Requirement | Implementation | Documentation | Tests |
|---|---|---|---|
| SOP pipeline | `app/pipeline/orchestrator.py` | Architecture/Workflow | Pipeline tests |
| Seven agents | `app/agents/*.py` | Developer Manual | Agent tests |
| Crisis workflow | Scenario rules and agents | Operator/Workflow | Safety tests |
| Provider abstraction | `app/providers/base.py` | Developer Manual | Provider tests |
| Mock provider | `app/providers/mock_provider.py` | README/Developer | Repeatability tests |
| Synthetic scenarios | `data/synthetic_scenarios/*.json` | Operator Manual | Scenario tests |
| Authoritative sources | `references/sources.json` | Sources document | Citation tests |
| Legal caveat | Jurisdiction settings | Security/Operator | Validation tests |
| Human oversight | Agent and output status | Operator/Workflow | Pipeline tests |
| CLI | `app/cli.py` | Both manuals | CLI tests |
| Markdown/JSON exports | `PipelineOrchestrator` | README | Export tests |
| Evaluation rubric | `app/evaluation/` | Rubric | Unit tests |
| AI disclosure | `ai_interaction_log/` | README | Manifest check |
