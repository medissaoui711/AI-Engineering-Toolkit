# Upstream licenses and notices

This repository aggregates upstream projects as Git submodules. Their source files remain in their respective repositories and are not relicensed by this project.

| Component | Upstream repository | License status at inspection |
|---|---|---|
| Vercel Skills | https://github.com/vercel-labs/skills | MIT license observed |
| Superpowers | https://github.com/obra/superpowers | MIT license observed |
| Claude-Mem | https://github.com/thedotmack/claude-mem | Apache-2.0 license observed |
| Anthropic Frontend Design | https://github.com/anthropics/skills | Preserve the skill-specific `skills/frontend-design/LICENSE.txt`; do not assume a repository-wide license |
| Impeccable | https://github.com/pbakaus/impeccable | Apache-2.0 license observed |

## Compliance rules

1. Keep upstream license and notice files intact inside each submodule checkout.
2. Preserve attribution and copyright notices when redistributing any upstream material.
3. Do not copy upstream code into this repository without reviewing its applicable license.
4. Re-check license files at pinned revisions before publishing packaged distributions.
5. This table records the inspection result; it is not legal advice.

Anthropic's `frontend-design` directory has its own `LICENSE.txt`, which must accompany any standalone redistribution of that skill. The parent repository's license field was not treated as proof of a license for that skill.
