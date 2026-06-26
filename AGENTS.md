# AGENTS.md

## Project Identity

- Project name: dvm-guided-simulink-engineer
- Purpose: deployable guided skill package for turning DVM Platform requirement, design, and test-outline documents into auditable MATLAB/Simulink engineering deliverables.
- Primary users: engineers using Codex, Claude, opencode, Work Buddy, or similar agents.

## Working Rules

- Default communication language is Chinese; code, command names, file names, and variable names stay in English.
- Explain technical decisions by stating why they matter and what user or engineering impact they have.
- Keep the package deployable across agents: update the Codex skill, universal instructions, adapters, README, and manifest together when workflow behavior changes.
- Do not store credentials, tokens, or passwords in this repository.
- Run lightweight validation after edits: file existence checks, JSON validation, and targeted content checks.

## Git Rules

- Commit messages are concise English descriptions of intent.
- Push only when the user explicitly asks.
- Stage only package-relevant files; avoid bringing unrelated workspace artifacts into this repository.

