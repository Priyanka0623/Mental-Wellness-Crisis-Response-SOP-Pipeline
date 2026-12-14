# Architecture

```text
CLI -> Provider Adapter -> Orchestrator
                             |
                             +-> Intake -> Risk
                             +-> Research
                             +-> SOP Generation
                             +-> Safety/Compliance
                             +-> Quality Assurance
                             +-> Final Review/Export
                                             |
                                             +-> Markdown SOP
                                             +-> JSON SOP
                                             +-> JSON Report
                                             +-> Interaction/provider record
```

The mock provider is deterministic and has no network dependency. The real provider shares the same interface and must remain credential-safe. Safety rules are deterministic and execute without waiting for LLM output.
