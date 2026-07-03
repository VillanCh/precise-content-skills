# PRECISE.SKILLS — 面向 Agent 的严肃写作与可视化系统

<p align="center">
  <strong>一个主入口 → 内容规范 · 设计系统 · 成稿模板 · 图像提示词 · 绘图脚本</strong><br/>
  为技术文章、Benchmark 报告、研究页与产品官网提供统一的严肃出版物风格。
</p>

`precise-content-skills` 是一套围绕 [`SKILL.md`](./SKILL.md) 组织的 Agent 技能包，把"严肃、可核验、风格统一"从主观偏好
固化为可执行规范：Agent 按同一套流程与检查表产出技术文章、Benchmark 报告、研究页与产品官网，使**结论强度不超过证据强度**、
同一对象在正文 / 图表 / 网站中的术语与配色保持一致。

它约束三件最易失控的事：

- **证据**——无真实数据不造数，缺数据用 `> 数据待补：……` 占位；结论不超出实验条件。
- **表达**——图表类型、颜色、单位、指标方向按规范固定；精确比较用表格，趋势用折线，分布用 ECDF/箱线。
- **风格**——白底 / 米色底（Warm Paper）/ Solarized 三套色盲友好基调，单一基调贯穿全篇，克制统一。

> 灵感参考公开的学术出版与可访问性研究（Nature Portfolio 图稿要求、Matplotlib 配色指南、
> Crameri 等关于科学传播中颜色误用的研究），扩展为适用于工程网站、系统界面与 Markdown 文章的统一规范。
> "参考"仅指原则借鉴，不代表任何期刊的官方模板、投稿格式或品牌授权。

## 设计目标

- **证据优先**：每个核心结论对应可检查的证据；无数据不造数，使用待补占位。
- **可复现**：Benchmark 记录硬件、软件版本、数据集、参数、运行次数与统计口径。
- **可核验（观测性）**：绝对值与相对值并列，误差线与样本量明确，推测与事实区分。
- **风格统一**：术语、颜色、图号、指标方向、组件语义贯穿文章、图表与网站。
- **可访问**：不以颜色作为唯一编码；色盲友好；缩放后仍可读。
- **统一克制**：白底 / 米色底 / Solarized 三套温和基调，同一项目单一基调贯穿，不堆砌装饰。

## 快速开始

```bash
git clone https://github.com/VillanCh/precise-content-skills.git
cd precise-content-skills
```

将整个技能目录复制或引用到你的 Agent 技能库中，入口为根目录的 [`SKILL.md`](./SKILL.md)。
关键规则：**保留完整目录结构**，不要只复制 `SKILL.md`，因为它依赖 `guidelines/`、`design/`、
`templates/`、`prompts/`、`scripts/` 与 `examples/`。

安装后，直接用自然语言描述任务即可，例如：

```text
用严肃写作风格，把这份 Benchmark 数据整理成一篇技术报告，图表用米色底。
```

绘图脚本按需安装依赖：

```bash
python -m pip install -r requirements.txt
python scripts/export_figures.py   # 基于 examples/ 数据重建全部示例图（PNG + SVG）
```

## 加载优先级

| 层级 | 角色 | 建议加载时机 | 代表文件 |
|---|---|---|---|
| 主入口 | 全局路由、核心原则、七步执行流程、发布前检查表 | 最先加载 | [SKILL.md](./SKILL.md) |
| 内容规范 | 写作、术语、证据、Benchmark、可视化、截图、网页 | 写作时加载 | [guidelines/](./guidelines/) |
| 设计系统 | 配色、字体、图标、间距、CSS 令牌 | 配图/建站时加载 | [design/](./design/) |
| 成稿模板 | 文章、报告、概览、发布、案例骨架 | 出稿时加载 | [templates/](./templates/) |
| 图像与脚本 | 生成式插图提示词、Python 绘图脚本 | 需要配图时加载 | [prompts/](./prompts/) · [scripts/](./scripts/) |

## 目录结构

```text
precise-content-skills/
├── README.md
├── SKILL.md                    # 主入口：路由 + 核心原则 + 执行流程 + 检查表
├── LICENSE                     # Apache-2.0
├── requirements.txt
│
├── guidelines/                 # 内容规范
│   ├── writing-style.md        # 论述结构、语气、结论强度分级、严肃表达对立
│   ├── terminology.md          # 术语一致性、指标方向符号、数值/单位/百分点
│   ├── evidence-and-claims.md  # 主张-证据-解释、证据优先级、不确定性表达
│   ├── benchmark-reporting.md  # 实验设计清单、结果表标准、完整检查表
│   ├── data-visualization.md   # 图表选择决策表、各类图表规范、禁用图表
│   ├── screenshot-guidelines.md# 截图优先、构造与脱敏、占位模板
│   └── web-content-style.md    # 官网/系统页信息架构、指标卡、页面顺序
│
├── design/                     # 视觉系统
│   ├── colors.md               # 白底/米色/Solarized 三套基调 + 分类色 + 状态色 + 色图
│   ├── typography.md           # 无衬线/衬线/等宽字体层级、字号、等宽数字
│   ├── icons.md                # 指标图标语义（单色线性 SVG）
│   ├── spacing.md              # 内容宽度、留白、4px 间距刻度
│   └── design-tokens.css       # 可直接引入的 CSS 变量（三套主题）
│
├── templates/                  # 成稿模板
│   ├── technical-article.md
│   ├── benchmark-report.md
│   ├── project-overview.md
│   ├── release-report.md
│   └── case-study.md
│
├── prompts/                    # 图像生成提示词（含人工检查清单）
│   ├── academic-illustration.md
│   ├── architecture-diagram.md
│   ├── benchmark-figure.md
│   └── website-hero.md
│
├── scripts/                    # Python 绘图脚本（色盲友好、三套主题）
│   ├── pc_style.py             # 共享样式与主题
│   ├── plot_benchmark.py       # 条形/折线/散点
│   ├── plot_latency.py         # 延迟分布（ECDF/箱线）
│   ├── plot_memory.py          # 内存（峰值/时间序列）
│   └── export_figures.py       # 按 manifest 批量导出 PNG + 矢量源
│
├── examples/                   # 可运行的工作示例
│   ├── benchmark/              # 合成示例数据 + 填好的报告
│   ├── website/                # 使用 design-tokens.css 的页面
│   ├── articles/               # 按规范写作的技术文章
│   └── figures/                # 由脚本生成的示例图与 manifest
│
└── assets/                     # 调色板、图标与字体说明
    ├── fonts/                  # 字体来源与授权（二进制不入库）
    ├── icons/                  # 图标来源与 SVG 模板
    └── palettes/               # categorical.json 机读调色板
```

## 内容速查

| 你要做什么 | 先读哪里 |
|---|---|
| 写一篇严肃技术文章 | [templates/technical-article.md](./templates/technical-article.md) + [guidelines/writing-style.md](./guidelines/writing-style.md) |
| 整理一份 Benchmark 报告 | [templates/benchmark-report.md](./templates/benchmark-report.md) + [guidelines/benchmark-reporting.md](./guidelines/benchmark-reporting.md) |
| 选择合适的图表类型 | [guidelines/data-visualization.md](./guidelines/data-visualization.md)（决策表） |
| 决定用什么颜色/基调 | [design/colors.md](./design/colors.md)（白/米色/Solarized） |
| 给网站/系统页做视觉 | [design/design-tokens.css](./design/design-tokens.css) + [guidelines/web-content-style.md](./guidelines/web-content-style.md) |
| 用真实数据出图 | [scripts/](./scripts/) + [examples/benchmark/](./examples/benchmark/) |
| 无法截图时如何占位 | [guidelines/screenshot-guidelines.md](./guidelines/screenshot-guidelines.md) |
| 生成概念图/架构图/Hero | [prompts/](./prompts/) |
| 表达不确定性与结论强度 | [guidelines/evidence-and-claims.md](./guidelines/evidence-and-claims.md) + [guidelines/writing-style.md](./guidelines/writing-style.md) |

## 设计原则

- 证据正确性优先于视觉美观度；可核验优先于表达华丽。
- 视觉设计不得改变数据含义；结论不得超出实验条件与数据支持范围。
- 无真实数据不构造数值；无法截图不虚构界面。
- 目录名一眼可辨语义；技能自包含，新增内容不需改动既有文件。
- 严禁使用生成式图像伪造产品界面、Benchmark 数值、终端输出或真实背书。

## 贡献

欢迎 PR。重点方向：

- 新的成稿模板与领域特化规范；
- 更完善的图表类型规范与绘图脚本；
- 更严谨的统计与不确定性表达；
- 术语一致性、可访问性与内容去噪；
- Agent 容易忽视的边界条件。

贡献应尽量可验证、可审计，并有助于 Agent 在真实任务中更稳定地推理与执行。

## 许可

[Apache-2.0](./LICENSE)。示例数据为合成数据，仅用于演示，不代表任何真实产品的测量结果。
