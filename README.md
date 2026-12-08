# AI-Engineering-Toolkit

A unified, source-preserving toolkit for AI-assisted engineering across **Claude Code** and **OpenAI Codex**.

## Design principles

- Preserve upstream projects as Git submodules; do not merge or rewrite their source files.
- Pin every upstream dependency to an explicit commit SHA.
- Treat Claude Code and Codex integrations independently; feature parity is never assumed.
- Install only Anthropic's `frontend-design` skill from the `anthropic-skills` submodule.
- Keep installation, activation, and optional services separate from repository checkout.
- Verify every installation and report unsupported capabilities as such.

## Upstream components

| Component | Upstream | Purpose |
|---|---|---|
| find-skills tooling | [vercel-labs/skills](https://github.com/vercel-labs/skills) | Discover and install Agent Skills |
| Superpowers | [obra/superpowers](https://github.com/obra/superpowers) | Planning, debugging, testing and engineering workflows |
| Claude-Mem | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | Persistent project memory and retrieval |
| Frontend Design | [anthropics/skills](https://github.com/anthropics/skills) | Only `skills/frontend-design` is in scope |
| Impeccable | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Interface design critique and refinement |

Exact source revisions are recorded in [skills-manifest.json](config/skills-manifest.json) and `.gitmodules`.

## Repository status

**M0 — Foundation:** initialized. Upstream repositories are pinned as submodules. Installer implementation, orchestrator behavior, and runtime verification are future phases and are not claimed as complete.

## Checkout

Clone with submodules:

```bash
git clone --recurse-submodules https://github.com/medissaoui711/AI-Engineering-Toolkit.git
```

If already cloned:

```bash
git submodule update --init --recursive
```

## Scope and safety

This repository is an integration/packaging layer, not a replacement for upstream projects. Review each upstream project's documentation, license, runtime requirements, hooks, and permissions before installing or enabling it. Claude-Mem may run local services and store project context; configure its storage and provider deliberately. Never assume a Claude Code hook or plugin behaves identically in Codex.

See [architecture](docs/architecture.md), [license notes](docs/licenses.md), and [compatibility](config/compatibility.json).
