# Developer Manual

## Architecture
The CLI sends a synthetic scenario through seven agents: intake, risk, policy/research, SOP generation, safety/compliance, quality assurance, and final review/export. Deterministic safety rules run independently of the LLM provider.

## Structure
See `app/` for source code, `data/synthetic_scenarios/` for inputs, `outputs/` for exports, `references/` for sources, and `tests/` for automated coverage.

## Configuration
Copy `.env.example` to `.env`. Default provider: mock. Configure `LLM_PROVIDER`, `LLM_MODEL`, `LLM_API_KEY`, and `LLM_TIMEOUT_SECONDS` only for future real-provider use. Credentials must never be committed.

## Provider abstraction
`app/providers/base.py` defines `LLMProvider.generate()`. `MockProvider` is deterministic and offline; `RealLLMProvider` is a credential-safe, endpoint-placeholder implementation. Add SDK-specific network code while preserving the base interface.

## Safety mechanisms
`app/safety/rules.py` supplies deterministic rules. `app/safety/escalation.py` supplies category responses. `app/safety/validation.py` rejects unsupported language or missing human/emergency controls.

## Testing
Run `pytest -v`. Tests cover scenarios, providers, safety, exports, and CLI behavior.

## Extending
Add a scenario JSON file, a new provider implementation, or an agent module, then register it in the orchestrator and update traceability/tests.
