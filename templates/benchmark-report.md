<!--
模板：Benchmark 报告
用法：复制本文件，替换所有 [占位]；删除本注释。
配套规范：../guidelines/benchmark-reporting.md、../guidelines/data-visualization.md
-->

# [Benchmark 标题：对象 A vs 对象 B 在 [场景] 下的 [指标]]

> 主要结论（2–3 句）：[结论及幅度，含适用边界]。

## 1. 研究问题

- 比较对象：[基线] vs [候选]；
- 主要指标：[指标及方向]；
- 假设（可证伪）：[假设]；
- 结果可能受哪些变量影响：[变量]。

## 2. 实验环境

| 项 | 值 |
|---|---|
| CPU | [型号/核数] |
| 内存 | [容量/规格] |
| GPU | [型号/显存，或 N/A] |
| 存储 | [类型/型号] |
| 架构 | [x86_64 / arm64] |
| OS / Kernel | [发行版 / 内核版本] |
| Runtime / Compiler | [版本] |
| 依赖 / Commit | [关键依赖版本 / commit hash] |
| 数据集 | [name / version / source / 样本量] |

## 3. 负载与统计口径

- 并发：[concurrency]；批量：[batch]；超时：[timeout]；预热：[warmup]；
- 独立重复：[repetitions]；随机种子：[seed]；
- 聚合方式：[mean/median]；误差：[std/SE/CI]；置信水平：[95%]；异常值策略：[policy]；
- 冷/热启动：[分别报告说明]。

## 4. 主结果表

| Method | [Accuracy ↑] | [P95 latency ↓] | [Peak RSS ↓] | Runs |
|---|---:|---:|---:|---:|
| Baseline | [91.2%] | [184 ms] | [1.42 GB] | [30] |
| Proposed | **[93.8%]** | **[127 ms]** | **[1.08 GB]** | [30] |

> 缺失值使用 `—`，不用 `0` 代替。最优值加粗。

## 5. 趋势与分布

![图 1｜[趋势/分布图题]。](../examples/figures/figure-placeholder.svg)

**图 1｜[图题]。** [数据来源、统计口径、样本量、环境]。

绘图命令（示例）：

```bash
python ../scripts/plot_benchmark.py data.csv \
  --kind bar --x method --y latency_ms --series mode --error ci95 \
  --title "P95 latency under 32 concurrent workers" \
  --ylabel "P95 latency (ms)" --output ../examples/figures/p95-latency.png
```

## 6. 方法说明

[候选方法的关键设计与实现差异，说明为何可能影响指标]。

## 7. 结果解释

> 在 [n] 次独立运行中，[指标] 由 [X] 变为 [Y]，绝对变化 [ΔX]，相对变化 [Δ%]。该结果限于本报告的 [条件]。

区分事实与推测：[事实结论] / [可能的机制解释，尚需验证]。

## 8. 原始数据与复现

- 原始数据：[路径 / CSV]；
- 绘图脚本：[../scripts/... 命令]；
- 复现步骤：[命令序列]。

## 9. 局限与版本说明

[样本、平台、负载、实现成熟度、测量方法的限制；结论不适用的条件]。
