---
name: precise-content
description: >-
  Serious, publication-grade writing and visual system for technical articles,
  benchmark reports, research pages, product websites, and system UIs. Use when
  content must be accurate, reproducible, restrained, and visually consistent:
  evidence-backed claims, reproducible benchmarks, color-blind-accessible
  figures, honest screenshots, and a warm light / beige / Solarized aesthetic.
  Routes to guidelines, design tokens, templates, prompts, and plotting scripts.
---

# Precise Content — 严肃写作与可视化系统

> 本系统提供一套面向"严肃出版物"的写作与视觉规范：保证样式、框架、报告的完整性与精确性，
> 保证观测性（可核验）与行文风格统一。视觉基调为温和的白底 / 米色底，并可选用 Solarized 配色。
> 灵感参考公开的学术出版与可访问性研究，不代表任何期刊的官方模板或品牌授权。

这是整个技能的**路由入口**。先在这里判断任务类型与证据状态，再进入对应的子规范文件。
不要跳过路由直接写作：先确定"要证明什么、有什么证据、用哪种表达形式"。

## 何时使用

- 撰写技术文章、研究型产品介绍、白皮书、阶段汇报；
- 设计与展示 Benchmark（编译器、数据库、安全工具、AI Agent、模型、框架）；
- 制作官网的性能页、研究页、案例页与技术文档；
- 需要严肃、克制、可核验、风格统一的内容；
- 需要色盲友好、白底 / 米色 / Solarized 的图表与页面视觉。

## 何时不使用

- 纯营销文案、口号式推广、无数据支撑的价值判断；
- 需要伪造产品界面、Benchmark 数值或终端输出的场景（本系统明确禁止）；
- 娱乐性、强情绪化或大量幽默比喻的写作风格。

## 核心原则（按优先级）

处理任何内容时，严格按此优先级取舍。高优先级与低优先级冲突时，牺牲低优先级。

1. **证据正确性** —— 每个核心结论至少对应一项可检查的证据。
2. **结论可解释性** —— 说清数据与结论之间的关系，而非只给断言。
3. **实验可复现性** —— 硬件、软件版本、数据集、参数、运行次数、统计口径齐备。
4. **信息层次一致性** —— 同一对象、同一颜色、同一术语、同一图号规则贯穿全篇。
5. **视觉可访问性** —— 不以颜色作为唯一编码；色盲友好；缩放后仍可读。
6. **视觉美观度** —— 在前五项满足后，追求克制、专业、统一的呈现。

铁律：任何视觉设计不得改变数据含义；任何结论不得超出实验条件与数据支持范围；
无真实数据时不构造虚假数值，使用 `> 数据待补：……` 占位。

## 技能地图（Skill Map）

按需加载。写作先看 guidelines，配图先看 design 与 scripts，出稿套 templates，配图意象用 prompts。

### 写作与内容规范 — [`guidelines/`](./guidelines/)

- [writing-style.md](./guidelines/writing-style.md) — 论述结构、语气、结论强度分级、严肃表达对立关系
- [terminology.md](./guidelines/terminology.md) — 术语一致性、指标方向符号、数值/单位/百分点规则
- [evidence-and-claims.md](./guidelines/evidence-and-claims.md) — 主张-证据-解释结构、证据优先级、不确定性表达
- [benchmark-reporting.md](./guidelines/benchmark-reporting.md) — 实验设计清单、结果表标准、统计口径
- [data-visualization.md](./guidelines/data-visualization.md) — 图表选择决策表、各类图表规范、禁用图表
- [screenshot-guidelines.md](./guidelines/screenshot-guidelines.md) — 截图优先原则、构造与脱敏、占位模板
- [web-content-style.md](./guidelines/web-content-style.md) — 官网/系统页信息架构、指标卡、Benchmark 页面顺序

### 视觉与设计系统 — [`design/`](./design/)

- [colors.md](./design/colors.md) — 白底 / 米色底 / Solarized 三套基调、分类色、状态色、色图
- [typography.md](./design/typography.md) — 无衬线/衬线/等宽字体层级、字号、等宽数字
- [icons.md](./design/icons.md) — 指标图标语义标准（单色线性 SVG）
- [spacing.md](./design/spacing.md) — 内容宽度、留白、间距刻度
- [design-tokens.css](./design/design-tokens.css) — 可直接引入的 CSS 变量（三套主题）

### 成稿模板 — [`templates/`](./templates/)

- [technical-article.md](./templates/technical-article.md) — 技术文章骨架
- [benchmark-report.md](./templates/benchmark-report.md) — Benchmark 报告骨架
- [project-overview.md](./templates/project-overview.md) — 项目概览页骨架
- [release-report.md](./templates/release-report.md) — 版本发布报告骨架
- [case-study.md](./templates/case-study.md) — 案例研究骨架

### 图像生成提示词 — [`prompts/`](./prompts/)

- [academic-illustration.md](./prompts/academic-illustration.md) — 通用学术插图
- [architecture-diagram.md](./prompts/architecture-diagram.md) — 架构图
- [benchmark-figure.md](./prompts/benchmark-figure.md) — Benchmark 概念图
- [website-hero.md](./prompts/website-hero.md) — 官网 Hero 意象图

### 绘图脚本 — [`scripts/`](./scripts/)

- [plot_benchmark.py](./scripts/plot_benchmark.py) — 通用条形/折线/散点图（读 CSV）
- [plot_latency.py](./scripts/plot_latency.py) — 延迟分布（ECDF / 箱线图）
- [plot_memory.py](./scripts/plot_memory.py) — 内存占用（峰值/时间序列）
- [export_figures.py](./scripts/export_figures.py) — 批量导出 PNG + 矢量源文件

## 执行流程（七步）

对任何文章或 Benchmark 任务，按顺序执行。详见对应 guidelines 文件。

1. **识别研究问题** —— 比较对象、主要指标、指标方向、要证明的主张、影响变量。
2. **检查证据** —— 优先级：原始数据 > 可复现脚本 > 真实截图 > 日志/版本 > 架构图 > 生成式概念图。缺数据用待补字段。
3. **选择表达形式** —— 精确比较用表格；趋势用折线；多方法单指标用水平条形/点图；分布用 ECDF/箱线；权衡用散点；产品状态用截图；结构用架构图。
4. **编写正文** —— 先结论句，再证据，最后适用边界；每节只解决一个核心问题。
5. **生成图表** —— 用 `scripts/` 从结构化数据出图，固定颜色/字体/单位，含误差线或分布，导出 PNG 并保留矢量源。
6. **补充截图** —— 能截图则给真实截图；不能截图用 `screenshot-guidelines.md` 的占位模板，不虚构界面。
7. **最终校验** —— 逐项执行下方发布前检查表。

## 默认文章结构

除非任务不适用，按此顺序组织：背景与现状 → 问题定义 → 目标与研究问题 → 方法或实现 →
实验设计 → Benchmark 结果 → 结果解释 → 局限与适用边界 → 结论 → 复现信息与附录。

## 发布前检查表（精简版）

完整清单见 [`guidelines/benchmark-reporting.md`](./guidelines/benchmark-reporting.md) 与各子文件末尾。

**数据与实验**

- [ ] 主要结论有对应数据；基线、硬件、软件版本、数据集来源与规模明确；
- [ ] 运行次数、预热、并发/批量/超时参数明确；误差线定义与 `n` 含义明确；
- [ ] 绝对变化与相对变化同时给出；百分比与百分点未混用；冷/热启动未混合；未隐瞒失败与超时。

**图表**

- [ ] 图表类型与研究问题匹配；坐标轴含单位；指标方向明确；
- [ ] 未使用 3D / 彩虹色谱 / 截断轴夸大差异；未仅依赖红绿对比；缩放后可读；
- [ ] 表格数字右对齐；缺失值与 0 明确区分；图注含数据来源、统计口径与实验条件；alt 文本可用。

**截图**

- [ ] 来自真实界面；版本可确认；使用可公开数据；密钥/账户/路径/客户信息已脱敏；
- [ ] 关键区域清晰；标注不超过 4 个；具备图注；无法截图时使用标准占位模板。

**行文**

- [ ] 标题含明确对象与问题；摘要含实验范围与主要结论；每节开头明确研究问题或结论；
- [ ] 每个核心主张有证据；推测与事实已区分；未使用夸张宣传词与口语化对立句式；
- [ ] "显著"具有统计含义；局限与适用边界明确；结论未超出实验范围。

## 最终输出要求

- 文章主体为 Markdown；图表由脚本基于真实数据生成；PNG/JPEG 可直接插入，保留 SVG/PDF 矢量源；
- 无法提供截图时使用 `【截图：……】` 占位；
- Benchmark 含实验环境、原始值、变化值、误差与样本量；结论强度与证据强度一致；
- 整体风格：严肃、专业、克制、精确；视觉温和统一，单一基调贯穿全篇。
