# 字体与排版

字体层级服务于阅读效率：数据密集处用无衬线，长篇正文可用衬线，代码与对齐数据用等宽。

## 1. 字体族

### 网站、系统界面与图表（无衬线）

```css
font-family:
  Arial,
  "Helvetica Neue",
  Helvetica,
  "Noto Sans CJK SC",
  "Source Han Sans SC",
  sans-serif;
```

用途：图表标题、坐标轴、图例、标注；系统界面、导航、按钮、表格；指标卡数值；技术文档说明性文本。

### 长篇文章正文（衬线）

```css
font-family:
  "Source Serif 4",
  "Noto Serif CJK SC",
  "Source Han Serif SC",
  Georgia,
  serif;
```

用途：长篇研究文章正文、白皮书与报告正文、需要出版物气质的阅读页面。长篇文章的标题、表格与图表仍用无衬线，
以维持数据阅读效率。

### 代码与等宽数据

```css
font-family:
  "IBM Plex Mono",
  "SFMono-Regular",
  Consolas,
  "Liberation Mono",
  monospace;
```

用途：代码、命令行、哈希、版本号、路径、对齐要求高的原始数据。

### 数字排版

所有 Benchmark 表格与指标卡启用等宽数字，避免同列数字宽度抖动：

```css
font-variant-numeric: tabular-nums lining-nums;
```

## 2. 字号与层级

| 元素 | 网站/文章建议 | 图表最终尺寸建议 | 说明 |
|---|---:|---:|---|
| 一级标题 | 32–40 px | 不放入图内 | 表达研究对象与结论范围 |
| 二级标题 | 24–28 px | 不放入图内 | 章节主题 |
| 三级标题 | 18–20 px | 不放入图内 | 局部问题 |
| 正文 | 16–18 px | — | 行高 1.65–1.80 |
| 图表标题 | 15–17 px | 9–11 pt | 左对齐，使用结论性标题 |
| 坐标轴标题 | — | 8–10 pt | 必须包含单位 |
| 刻度与图例 | — | 7–9 pt | 缩放后仍需可读 |
| 图注 | 13–15 px | 7–9 pt | 说明数据、统计口径与实验条件 |
| 表格正文 | 14–16 px | 7–9 pt | 数值右对齐 |

## 3. 粗体使用

图表中不使用大面积粗体。粗体仅用于：图表标题、多面板编号、表格中的最优值、需要读者首先识别的核心结论。
正文不使用连续大段加粗文本。

## 4. 行高与间距

- 正文行高 1.65–1.80；
- 段落间距大于行间距；
- 标题与正文之间的间距体现层级（上间距大于下间距）；
- 详见 [`spacing.md`](./spacing.md)。

## 5. 字体资源

- 字体文件不入库（见仓库 `.gitignore`），来源与授权记录在 [`../assets/fonts/README.md`](../assets/fonts/README.md)；
- Web 环境优先使用系统字体栈与开源字体（Source Serif 4 / Noto / IBM Plex Mono）；
- Matplotlib 绘图字体设置见 [`../scripts/plot_benchmark.py`](../scripts/plot_benchmark.py) 的 `apply_style()`。

## 6. 本节自检

- [ ] 数据密集处用无衬线，长篇正文可用衬线，代码用等宽；
- [ ] 表格与指标卡启用等宽数字；
- [ ] 字号层级清晰，图内文字缩放后可读；
- [ ] 粗体仅用于标题、编号、最优值与核心结论；
- [ ] 行高与段落间距符合规范。
