# MEMORY.md

## Project Information

- Project name: dvm-guided-simulink-engineer
- Initialized in this repository: 2026-06-26
- Package role: reusable guided skill for DVM Platform document intake, quality review, Simulink model generation, validation execution, and report delivery.

## Architecture Notes

- `codex-skill/` contains the native Codex skill.
- `universal/` contains agent-neutral capability instructions.
- `adapters/` contains agent-specific entrypoints for Claude, opencode, and Work Buddy.
- `scripts/` contains installation or packaging helpers.
- `manifest.json` is the package metadata and should be updated when included files or behavior change.

## Work Log

- 2026-06-26: Added repository-local `AGENTS.md` and `MEMORY.md` because the package repository did not have project entry files and the workspace templates directory was unavailable.
- 2026-06-26: Updated the deployable skill package to version `1.1.0` with a required-file gate. The workflow now stops model generation when P0 files are missing, documents P1/P2 limitations, and exposes the rule through Codex, universal, Claude, opencode, Work Buddy, README, manifest, and `codex-skill/references/required_file_gate.md`.
