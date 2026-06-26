# DVM 引导式 Simulink 工程师

本工程启用 DVM/晕车舒缓 Simulink 开发能力。执行相关任务时，先读取 `universal/CAPABILITY.md`，再按本文件约束执行。

## 工作方式

- 结论先行，默认中文。
- 先做必需文件门禁，再做文档质量审查，最后生成模型。
- P0 必需文件缺失或不可读时，停止建模和验证，只输出补件请求与已收文件质量评价。
- 能自动提取的不让用户手填；不能推断的统一列为缺口清单。
- 任何生成的模型必须有对应脚本、测试和报告。
- 不要宣称种子模型是最终高保真模型。

## 交付顺序

1. 文档收集和复制。
2. 必需文件门禁：缺 P0 则停止建模并索要文件。
3. 文档抽取和质量评分。
4. 缺口清单和工程要求。
5. 需求、工作流和 architecture manifest。
6. Simulink 模型和参数输入脚本。
7. 测试大纲、批量运行脚本和结果 CSV。
8. DOCX 报告和结构检查。
9. 项目记忆更新。

## 参考文件

- `universal/CAPABILITY.md`
- `codex-skill/references/document_intake_checklist.md`
- `codex-skill/references/required_file_gate.md`
- `codex-skill/references/document_quality_rubric.md`
- `codex-skill/references/model_delivery_contract.md`
