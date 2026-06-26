# DVM 引导式 Simulink 工程师能力包

这个包把 `dvm-guided-simulink-engineer` 做成可复制、可部署的智能体能力。

## 包结构

```text
dvm-guided-simulink-engineer/
├── codex-skill/              # Codex 原生 skill
├── universal/CAPABILITY.md   # 通用智能体指令
├── adapters/codex/           # Codex 部署说明
├── adapters/claude/          # Claude 项目/系统指令入口
├── adapters/opencode/        # opencode/AGENTS.md 入口
├── adapters/work-buddy/      # Work Buddy 入口
├── scripts/                  # 安装脚本
└── manifest.json             # 能力元数据
```

## Codex 部署

PowerShell：

```powershell
.\scripts\install_codex_skill.ps1
```

或手动复制：

```powershell
Copy-Item .\codex-skill "$env:USERPROFILE\.codex\skills\dvm-guided-simulink-engineer" -Recurse -Force
```

部署后重启 Codex，让 skill 列表刷新。

## Claude 部署

把 `adapters/claude/CLAUDE.md` 放到 Claude 项目的根目录，或复制到 Claude 的 Project Instructions / Custom Instructions。

如果 Claude 环境支持文件工具和终端工具，允许它读取 `universal/CAPABILITY.md` 与 `codex-skill/references/`，效果会更接近 Codex skill。

## opencode 部署

把 `adapters/opencode/AGENTS.md` 放到目标工程根目录，或合并到已有 `AGENTS.md`。

如果已有项目级 `AGENTS.md`，不要覆盖，建议把本文件内容追加为一个章节。

## Work Buddy 部署

把 `adapters/work-buddy/WORK_BUDDY.md` 作为工作流说明、助手配置或团队知识库条目导入。

Work Buddy 如果没有原生 skill 机制，就把 `universal/CAPABILITY.md` 作为系统提示或长期知识。

## 使用输入条件

最少提供：

- 需求规格或理论架构文档。
- 软件设计或详细设计文档。
- 测试大纲或说明“没有测试大纲，需要先生成”。
- MATLAB/Simulink 工程目录或希望创建的新工程名称。

更好提供：

- 信号接口表、参数表、状态量定义。
- 场景和测试用例表。
- 报告格式要求。

## 验证边界

这个能力包能引导模型生成和验证流程，但真实仿真仍取决于目标机器是否安装 MATLAB/Simulink、是否有相关工具箱、源文档是否足够完整。
