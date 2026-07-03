# 提示词：通用学术插图

生成式图像仅用于概念图、封面图、架构意象，以及无法通过真实截图或数据图表达的抽象关系。
**不得用生成式图像伪造**产品界面、Benchmark 结果、终端输出、实验截图、真实人物/机构背书或数据图表。

## 使用说明

- 替换 `[方括号]` 内的中文说明为具体内容；
- 背景色三选一：`white` / `warm ivory (#FAF7F0)` / `Solarized light (#FDF6E3)`，与正文基调一致；
- 生成后必须人工检查（见文末）。

## 提示词

```text
Create a restrained scientific editorial illustration for a technical research article.

Subject:
[说明研究对象、系统结构或概念关系]

Visual language:
scientific publishing aesthetic,
[background: white OR warm ivory background #FAF7F0 OR Solarized light background #FDF6E3],
flat vector illustration,
precise geometric construction,
clear hierarchy,
thin consistent strokes,
subtle depth only where structurally necessary,
high information clarity,
ample negative space,
modular composition,
publication-ready,
professional and neutral.

Color:
use a limited color-blind-accessible palette:
deep blue #0072B2,
vermillion #D55E00,
bluish green #009E73,
reddish purple #CC79A7,
neutral warm gray.
Use no more than four accent colors in one figure.

Composition:
16:9 or 4:3,
central subject with balanced margins,
clear left-to-right or top-to-bottom reading order,
no decorative background,
no visual clutter,
no unnecessary icons.

Typography:
do not render paragraphs or detailed labels;
leave clean label areas for later typesetting in Arial or Helvetica.

Avoid:
photorealism,
cinematic lighting,
neon colors,
glow,
glassmorphism,
futuristic HUD,
3D charts,
gradients without semantic meaning,
decorative particles,
stock-photo style,
cartoon characters,
marketing poster language,
fake UI,
fake benchmark data,
watermarks,
logos.
```

## 生成后人工检查

- [ ] 无不可读或错误的文字；
- [ ] 无伪造的界面、数据或图表；
- [ ] 颜色未被误用为状态编码；
- [ ] 构图克制，负空间充足，无装饰性杂物；
- [ ] 背景色与正文基调一致；
- [ ] 若需精确关系，改用矢量工具重绘。
