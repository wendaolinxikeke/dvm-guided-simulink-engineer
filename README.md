# DVM Guided Simulink Engineer

`dvm-guided-simulink-engineer` is a deployable agent capability for guiding engineers through DVM Platform / motion-sickness comfort Simulink development.

It turns requirement, design, and test-outline documents into a traceable workflow: document intake, quality review, requirement-gap requests, runnable MATLAB/Simulink model generation, validation execution, and CSV/DOCX reporting.

## What It Does

- Guides engineers to provide the right documents before model generation.
- Blocks model generation when P0 required files are missing, and asks engineers for the missing files first.
- Reviews document quality and reports missing engineering inputs.
- Extracts requirements, interfaces, scenarios, parameters, and test cases.
- Builds a runnable Simulink seed workflow for driver, vehicle dynamics, stabilizer, and motion-sickness evaluation.
- Generates editable MATLAB input files and reusable test runners.
- Runs validation when MATLAB/Simulink is available.
- Produces structured CSV results and DOCX reports.
- Clearly separates validated facts, inferred assumptions, and seed-model limitations.

## Target Use Cases

Use this capability when working on:

- DVM Platform engineering.
- Driver-vehicle dynamics-motion sickness co-simulation.
- 14DOF vehicle dynamics model generation.
- Driver model and scenario generation.
- Configurable stabilizer bar comparison: `None`, `Passive`, `Active`.
- Motion-sickness metrics: `MSDV`, `MSI`, `VDV`.
- MATLAB/Simulink model generation from DOCX/PDF/table documents.
- Validation-outline execution and report generation.

## Package Layout

```text
dvm-guided-simulink-engineer/
├── codex-skill/              # Native Codex skill
├── universal/CAPABILITY.md   # Platform-neutral agent instructions
├── adapters/
│   ├── claude/CLAUDE.md      # Claude project/custom instructions
│   ├── codex/INSTALL.md      # Codex install notes
│   ├── opencode/AGENTS.md    # opencode / AGENTS.md adapter
│   └── work-buddy/WORK_BUDDY.md
├── scripts/
│   └── install_codex_skill.ps1
├── INSTALL.md
└── manifest.json
```

## Quick Start for Codex

Clone the repository:

```powershell
git clone https://github.com/wendaolinxikeke/dvm-guided-simulink-engineer.git
cd dvm-guided-simulink-engineer
```

Install the Codex skill:

```powershell
.\scripts\install_codex_skill.ps1
```

Restart Codex so the skill list refreshes.

Use this prompt:

```text
使用 $dvm-guided-simulink-engineer 引导我基于需求、设计和测试大纲文档完成 DVM/晕车舒缓 Simulink 工程开发，先审查文档质量并提出缺口，再生成可运行模型、测试结果和报告。
```

## Use with Other Agents

This package is intentionally not Codex-only. Other agents can load the adapter files as project instructions or long-lived knowledge.

| Agent | How to Use |
|---|---|
| Codex | Copy `codex-skill/` into `.codex/skills/dvm-guided-simulink-engineer` or run `scripts/install_codex_skill.ps1`. |
| Claude | Put `adapters/claude/CLAUDE.md` in the project root or paste it into Project Instructions. |
| opencode | Put `adapters/opencode/AGENTS.md` in the target project root, or merge it into an existing `AGENTS.md`. |
| Work Buddy | Import `adapters/work-buddy/WORK_BUDDY.md` or `universal/CAPABILITY.md` as a workflow/knowledge entry. |
| Generic agent | Use `universal/CAPABILITY.md` as the main system or project instruction. |

## Required Inputs

Minimum useful inputs:

- Requirement specification or theory architecture document.
- Software design or detailed design document.
- Test outline or a statement that no test outline exists yet.
- MATLAB/Simulink project folder or desired new project name.

Better inputs:

- Signal interface tables.
- Parameter tables.
- State definitions.
- Scenario definitions.
- Acceptance criteria.
- Report format requirements.

## Guided Workflow

The capability guides an agent through this sequence:

1. Read project rules and memory.
2. Collect and copy source documents.
3. Run the required-file gate and stop if P0 files are missing.
4. Extract text, headings, tables, requirements, and test cases.
5. Review document quality.
6. Produce a P0/P1/P2 gap list.
7. Generate requirements, workflow, and architecture manifest.
8. Generate a runnable Simulink seed model.
9. Generate editable MATLAB input files.
10. Generate or import test cases.
11. Run model validation and full test-outline execution when possible.
12. Generate CSV/DOCX reports.
13. Record important decisions and validation results.

## Required-file Gate

Before model generation, the capability checks whether the engineering package is complete enough to proceed.

P0 files block the workflow if missing:

- Requirement specification or theory architecture document.
- Software design or detailed design document.
- Project target information.
- MATLAB/Simulink availability or version information.

P1 files allow a seed model but limit validation confidence:

- Test outline or validation cases.
- Signal interface table.
- Parameter table.
- Metric formula or acceptance criteria.

If any P0 item is missing or unreadable, the agent must stop model generation, explain why the missing file blocks the work, evaluate the quality of received files, and ask the engineer to provide the missing files.

Recommended simulation workflow:

```text
ParameterManagement
-> ScenarioGeneration
-> DriverModel
-> VehicleDynamics14DOF
-> ConfigurableStabilizerBar
-> SeatAccelerationAdapter
-> MotionSicknessEvaluation
-> ValidationAndReporting
```

## Simulink Modeling Preference

Prefer Simulink library blocks:

- `State-Space`
- `Transfer Fcn`
- `Gain`
- `Sum`
- `Product`
- `Math Function`
- `Integrator`
- `Saturation`
- `Demux`
- `Vector Concatenate`
- `To Workspace`

Use MATLAB Function blocks only for compact scenario logic, driver command generation, signal adaptation, or glue logic that is awkward to express with library blocks.

## Validation Boundary

This capability can generate a runnable seed model and validation workflow, but it does not magically turn incomplete documents into a calibrated high-fidelity vehicle model.

Reports must state whether results come from:

- Actual MATLAB/Simulink execution.
- Structural checks only.
- Document-derived assumptions.
- Seed-model placeholder behavior.

Do not present a seed model as a final engineering model unless nonlinear vehicle dynamics, tire/suspension physics, human filtering, ISO weighting, thresholds, and calibration data have all been implemented and validated.

## Repository Contents

- `codex-skill/SKILL.md`: Native Codex skill entrypoint.
- `codex-skill/references/document_intake_checklist.md`: Required document checklist.
- `codex-skill/references/required_file_gate.md`: Required-file gate before model generation.
- `codex-skill/references/document_quality_rubric.md`: Document quality scoring rubric.
- `codex-skill/references/model_delivery_contract.md`: Model/report delivery contract.
- `codex-skill/scripts/extract_dvm_docx.py`: DOCX extraction helper.
- `universal/CAPABILITY.md`: Agent-neutral workflow.
- `adapters/*`: Platform-specific instruction wrappers.

## License

No license has been declared yet. Treat this repository as private/internal unless the owner adds a license.
