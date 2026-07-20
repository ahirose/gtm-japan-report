# AGENTS.md

## Cursor Cloud specific instructions

This repository is a **documentation / skill repo** (`gtm-japan-report`), not a
web app or service. It ships a Cursor/Claude Skill (`SKILL.md`, `references/`,
`.cursor/skills/gtm-japan-report/`) plus one small helper script. There are no
servers to run and no build step.

- **Runtime**: Python 3 only (`python3`, stdlib-only). No `requirements.txt`,
  `pyproject.toml`, or lockfile exist, so there are no dependencies to install.
- **The only executable** is `scripts/prioritize.py` (segment prioritization
  scoring). Run it as documented in `README.md`:
  - `python3 scripts/prioritize.py --template > items.json`
  - `python3 scripts/prioritize.py --input items.json --format markdown`
  - `python3 scripts/prioritize.py --input items.json --format csv`
  - Note: `.cursor/skills/gtm-japan-report/scripts/prioritize.py` is a synced
    copy of the same script.
- **Tests / lint**: none are configured. For a quick syntax check use
  `python3 -m py_compile scripts/prioritize.py`.
- **Outputs**: generated reports go in `outputs/`. Per `.gitignore`, generated
  `items.json` / `segments.json` are ignored; only `outputs/*.md` and
  `outputs/.gitkeep` are tracked.
