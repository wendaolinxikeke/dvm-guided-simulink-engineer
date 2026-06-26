# Codex 适配

## 原生方式

复制 `codex-skill/` 到：

```text
%USERPROFILE%\.codex\skills\dvm-guided-simulink-engineer
```

然后重启 Codex。

## 触发方式

推荐提示：

```text
使用 $dvm-guided-simulink-engineer 引导我基于需求、设计和测试大纲文档完成 DVM/晕车舒缓 Simulink 工程开发，先审查文档质量并提出缺口，再生成可运行模型、测试结果和报告。
```

## 依赖

- MATLAB/Simulink 用于真实模型生成和仿真验证。
- Python `python-docx` 用于 DOCX 报告结构检查。
- 如果官方 skill 校验缺 `PyYAML`，可先做结构校验，但部署机器建议安装或补齐 YAML 解析依赖。
