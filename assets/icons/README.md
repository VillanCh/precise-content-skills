# 图标资源说明

指标图标采用单色、线性 SVG，线宽 `1.5 px`，视口 `24 × 24`，`stroke="currentColor"` 跟随文本色。
图标语义映射见 [`../../design/icons.md`](../../design/icons.md)，命名参考 Lucide 图标集。

## 获取图标

本目录不预置大量 SVG 二进制，推荐从开源图标集按需获取：

| 图标集 | 授权 | 来源 |
|---|---|---|
| Lucide | ISC | https://lucide.dev |
| Feather | MIT | https://feathericons.com |

## SVG 模板

```svg
<svg width="24" height="24" viewBox="0 0 24 24" fill="none"
     stroke="currentColor" stroke-width="1.5"
     stroke-linecap="round" stroke-linejoin="round">
  <!-- path data -->
</svg>
```

约束：不内联填充色、不使用渐变、保留 `viewBox`、尺寸交由 CSS 控制。详见 `design/icons.md`。
