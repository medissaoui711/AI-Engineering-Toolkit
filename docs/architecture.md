# Architecture — M0 Foundation

## Purpose

Provide one version-controlled entry point for five upstream engineering/design tools while preserving their ownership, update history, licenses, and native installation mechanisms.

## Source strategy

All five upstream repositories are Git submodules under `vendor/`. Each submodule is recorded at a specific commit in the superproject git tree (gitlink, mode `160000`) and repeated in `config/skills-manifest.json`. This makes checkouts reproducible rather than tracking a moving branch.

The Anthropic repository is included as a source submodule, but the integration scope is restricted to `skills/frontend-design`. The other skills in that upstream repository are out of scope.

## Platform adapters

Claude Code and Codex are separate targets. The adapter layer will document and invoke each upstream project's supported installation mechanism. It must not translate or silently emulate unsupported hooks, commands, plugins, or lifecycle behavior.

## Orchestration boundary

The future orchestrator will classify the task and recommend only relevant components. It will not automatically install software, enable hooks, start background services, transmit project data, or modify a project without explicit user authorization.

## M0 non-goals

- No installers or automatic activation.
- No orchestrator implementation beyond this architecture.
- No hook execution or background worker startup.
- No memory provider, cloud sync, or telemetry configuration.
- No runtime compatibility claims.
- No modification of upstream source contents.

## Future phase gates

- M1: orchestrator specification and routing policy.
- M2: Claude Code integration.
- M3: Codex integration.
- M4: Windows installers and dependency checks.
- M5: runtime, integrity, and compatibility tests.
- M6: production release gate.
