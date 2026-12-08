# Orchestrator Design — M1

## Decision
M1 defines a platform-neutral policy layer before installers or platform adapters are built. It classifies intent, routes to the minimum required upstream capabilities, orders compound work, enforces authorization boundaries, and defines evidence-based reporting.

## Logical components
1. **Task Classifier** — maps user intent to one primary task class and confidence level.
2. **Skill Selector** — selects the smallest sufficient set from the pinned skill manifest.
3. **Dependency Resolver** — deduplicates capabilities and applies declared ordering for compound tasks.
4. **Execution Planner** — emits a bounded plan, expected artifacts, and approval gates.
5. **Approval Guard** — distinguishes read-only inspection from persistent writes and external side effects.
6. **Context Boundary** — treats claude-mem as optional, platform-dependent, and permission-gated.
7. **Evidence Validator** — maps observed results to PASS, NEEDS_MORE_EVIDENCE, FAILED, or BLOCKED.

## Routing model
The five upstream components are not equivalent tools. find-skills discovers; superpowers supports engineering workflows; claude-mem provides optional context retrieval/storage; frontend-design creates interface direction; impeccable reviews and refines interfaces. Routing rules are explicit in `../orchestrator/skill-routing.json`.

## Compound work
Compound classification is reserved for materially distinct workstreams. The resolver selects specialist capabilities, removes duplicates, and preserves order. A new interface followed by a distinct critique normally routes frontend-design before impeccable. A software implementation with a substantial interface may route superpowers before frontend-design; impeccable is included only for a separate review pass.

## Authorization model
The user is the project owner and final approver. A plan does not authorize execution. File modification, installation, hook/plugin activation, service startup, external data transfer, publication, and destructive changes each have separate approval requirements. Approval is scoped and cannot be silently expanded.

## Platform independence
M1 contains no Claude Code or Codex runtime adapter. Platform support fields are declarations, not proof of runtime compatibility. M2 and M3 must verify each platform independently and must not emulate unsupported lifecycle behavior.

## Evidence model
Every completion claim must be tied to observable output. Repository presence or documentation does not establish installation or runtime behavior. Missing evidence remains pending. See `../orchestrator/evidence-policy.json`.

## Non-goals
- No installer, updater, or environment mutation.
- No automatic invocation of upstream skills.
- No hooks, plugins, background services, memory writes, or telemetry.
- No platform adapter implementation.
- No changes inside upstream submodules.

## Phase exit criteria
- All policy JSON files validate against their Draft 2020-12 schemas.
- Routing fixtures pass exact-selection and ordering assertions.
- Approval and evidence rules are present and internally consistent.
- No files outside the approved M1 path set are changed.
