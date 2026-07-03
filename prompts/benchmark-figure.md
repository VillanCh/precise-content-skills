# 提示词：Benchmark 概念图

**重要边界**：真实 Benchmark 图表必须由 [`../scripts/`](../scripts/) 基于真实数据生成，
生成式图像**禁止**用于呈现 Benchmark 数值、坐标轴数据或结果图。

本提示词仅用于 Benchmark **章节的概念性封面/示意图**（例如"性能评估方法"的抽象意象），
图中不得出现任何看似真实的数值、坐标刻度或数据点。

## 提示词

```text
Create a conceptual cover illustration for a benchmark methodology section.
This is NOT a data chart. Do not render real numbers, axes values, or data points.

Background:
[white OR warm ivory #FAF7F0 OR Solarized light #FDF6E3]

Subject:
an abstract, restrained representation of [评估主题：如延迟分布 / 吞吐-延迟权衡 / 多方法对比]
as a stylized, label-free schematic.

Visual language:
flat vector,
thin consistent strokes,
color-blind-accessible palette
(deep blue #0072B2, vermillion #D55E00, bluish green #009E73, neutral warm gray),
generous negative space,
clean, neutral, publication-ready.

Explicitly avoid:
any readable numbers,
any real axis ticks or scales,
any fake data points that could be mistaken for measurements,
3D charts, gradients, glow, neon, marketing style, watermarks, logos.
Leave all quantitative regions blank for real charts generated separately.
```

## 正确做法：真实图表用脚本生成

```bash
python ../scripts/plot_benchmark.py data.csv \
  --kind scatter --x p95_latency_ms --y accuracy --series method \
  --title "Accuracy-latency trade-off" \
  --xlabel "P95 latency (ms) down" --ylabel "Accuracy (%) up" \
  --output ../examples/figures/accuracy-latency.png
```

## 生成后人工检查

- [ ] 概念图中无任何可读数值、刻度或伪数据点；
- [ ] 未被误认为真实测量结果；
- [ ] 真实数据图已用脚本单独生成；
- [ ] 颜色与正文分类色一致，背景与基调一致。
