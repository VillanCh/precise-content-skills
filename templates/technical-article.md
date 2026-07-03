<!--
模板：技术文章
用法：复制本文件，替换所有 [占位] 与 > 提示行；删除本注释。
配套规范：../guidelines/writing-style.md、../guidelines/evidence-and-claims.md
-->

# [标题：研究对象、问题与主要结果]

> 摘要：用 2–3 句说明研究对象、实验范围与主要结论。避免宣传性口号。
> 例："本文评估 [对象] 在 [条件] 下的 [指标]。结果显示 [主要结论及幅度]，该结论限于 [适用边界]。"

## 1. 背景与现状

说明技术背景、已有方案与当前约束。引用必要事实，不展开无关历史。

## 2. 问题定义

明确输入、输出、性能目标、失败条件，以及不在范围内的问题。

## 3. 方法

描述设计、实现路径、关键假设，以及与基线的差异。

## 4. 实验设计

列出环境、数据集、参数、基线、运行次数、统计方法与复现命令。可引用实验清单：

```yaml
# 见 ../guidelines/benchmark-reporting.md 的实验设计清单
hardware: [CPU/内存/GPU/存储/架构]
software: [OS/runtime/compiler/dependencies/commit]
dataset:  [name/version/source/sample_count]
workload: [concurrency/batch/timeout/warmup/repetitions/seed]
metrics:  [primary/secondary]
statistics: [aggregation/error/confidence_level/outlier_policy]
```

## 5. Benchmark 结果

先给主结果表，再用图表展示趋势、分布或权衡关系。

| Method | [指标 A ↑] | [指标 B ↓] | Runs |
|---|---:|---:|---:|
| Baseline | [值] | [值] | [n] |
| Proposed | **[值]** | **[值]** | [n] |

![图 1｜[结论性图题]。[误差线含义]。](../examples/figures/figure-placeholder.svg)

**图 1｜[结论性图题]。** [数据来源、统计口径、样本量、关键环境]。

## 6. 结果分析

解释主要变化，区分数据直接支持的结论与推测性解释。同时给出绝对与相对变化：

> 在 [n] 次独立运行中，[指标] 由 [X] 降至/升至 [Y]，绝对变化 [ΔX]，相对变化 [Δ%]。该结果限于 [条件]。

## 7. 局限

说明样本、平台、负载、实现成熟度与测量方法的限制。

## 8. 结论

直接回答问题定义中的研究问题，不引入正文未验证的新结论。

## 附录：复现信息

提供版本、Commit、配置、原始数据路径与绘图脚本命令。
