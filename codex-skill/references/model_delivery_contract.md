# 模型交付契约

## 必须交付

- `models/<model_name>.slx`
- `scripts/build_<model_name>.m`
- `scripts/init_<project>_params.m`
- `scripts/init_<project>_test_inputs.m`，当存在测试大纲时必须提供。
- `scripts/apply_<project>_test_input.m`，支持单个 TC 导入。
- `scripts/run_<project>_all_tests.m` 或等价批量执行脚本。
- `tests/test_cases.md`
- `tests/run_<project>_tests.m`
- `outputs/` 下的 CSV 或 MAT 结果。
- `reports/<project>_validation_report.docx`

## 最低模型能力

- 能 `load_system`。
- 能 `SimulationCommand update`。
- 能完成至少 20 s 或测试大纲要求时长的仿真。
- 能输出驾驶员命令、车辆响应、座椅三向加速度、MSDV/MSI/VDV。
- 输出非空、有限、不全为零。

## 报告必须说明

- 模型是可运行种子模型还是高保真工程模型。
- 测试总数、通过数、失败数。
- 关键指标最大值、最终值、均值或 RMS。
- 未覆盖需求和占位逻辑。
- 后续需要工程师补充的参数、文档或标定数据。

## 质量边界

不要把种子模型包装成最终工程模型。只有在车辆非线性动力学、轮胎、悬架、人体滤波、ISO 加权、验证阈值和标定数据都实现并验证后，才能写成工程定版结论。
