# 提示词：架构图

用于系统架构意象图。**优先使用矢量工具（draw.io / Excalidraw / mermaid）绘制精确架构图**；
生成式图像仅用于封面或概念示意，不作为实现的准确来源。不得虚构接口或依赖关系。

## 提示词

```text
Create a publication-quality software architecture diagram.

Background:
[white OR warm ivory #FAF7F0 OR Solarized light #FDF6E3]

Show:
[列出模块、数据流、控制流、边界和外部依赖]

Rules:
flat 2D vector diagram,
orthogonal connectors,
consistent node sizes,
clear system boundaries,
limited color-blind-accessible palette
(deep blue #0072B2, vermillion #D55E00, bluish green #009E73, neutral gray),
solid arrows for data flow,
dashed arrows for optional or asynchronous flow,
no 3D perspective,
no gradients,
no shadows,
no decorative server racks,
no fake text.
Leave labels blank or use short placeholder labels only.
```

## mermaid 备选（推荐用于精确、可维护的架构图）

```mermaid
flowchart LR
  A[Client] -->|request| B[API Gateway]
  B --> C[Service]
  C -->|read/write| D[(Database)]
  C -.->|async| E[Queue]
```

## 生成后人工检查

- [ ] 箭头方向正确；
- [ ] 模块关系符合实现；
- [ ] 无虚构接口或依赖；
- [ ] 无不可读文字；
- [ ] 未用颜色误表达状态；
- [ ] 实线=数据流、虚线=可选/异步 的约定一致。
