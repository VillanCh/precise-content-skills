# 指标图标语义标准

图标只用于网站、系统界面与摘要卡。正式图表与论文式表格优先使用文字与单位。
推荐单色、线性 SVG 图标，默认线宽 `1.5 px`，视口 `24 × 24`，不使用彩色 Emoji。图标名参考 Lucide 图标集。

## 1. 指标图标映射

| 数据语义 | 推荐图标名称 | 常用指标 |
|---|---|---|
| 准确性/命中率 | `Target` | Accuracy、Recall、Precision、F1 |
| 延迟 | `Clock3` | Mean、P50、P95、P99 latency |
| 吞吐量 | `Gauge` | QPS、TPS、tokens/s、files/s |
| CPU | `Cpu` | CPU time、utilization |
| 内存 | `MemoryStick` | RSS、heap、allocation |
| 存储/模型体积 | `HardDrive` 或 `Package` | binary size、model size |
| 数据集 | `Database` | dataset、samples、records |
| 成本 | `CircleDollarSign` | cost/request、cost/task |
| 能耗 | `Zap` | power、energy/task |
| 稳定性 | `Activity` | variance、failure rate、jitter |
| 可复现性 | `Repeat2` | seed、repeatability |
| 兼容性 | `MonitorSmartphone` | OS、architecture、runtime |
| 安全性 | `ShieldCheck` | detection、blocking、risk |
| 回归 | `TrendingDown` | performance regression |
| 改进 | `TrendingUp` | confirmed improvement |
| 实验条件 | `FlaskConical` | benchmark setup |
| 版本信息 | `GitCommitHorizontal` | commit、release、revision |

## 2. 约束

- 图标与指标名称必须同时出现；
- 同一语义不得在不同页面使用不同图标；
- 图标不表达统计显著性；显著性使用置信区间、效应量或检验结果表达；
- 文章正文不连续堆叠图标；
- 图标大小不超过同一行文字高度的 `1.1×`；
- 图标颜色默认使用主文本色或次级文本色，仅结论标记可用状态色。

## 3. SVG 规范

```svg
<svg width="24" height="24" viewBox="0 0 24 24" fill="none"
     stroke="currentColor" stroke-width="1.5"
     stroke-linecap="round" stroke-linejoin="round">
  <!-- path data -->
</svg>
```

- `stroke="currentColor"` 使图标跟随文本色，便于三套基调复用；
- 不内联填充色，不使用渐变；
- 导出时保留 `viewBox`，不写死宽高像素，交由 CSS 控制尺寸。

## 4. 本节自检

- [ ] 图标为单色线性 SVG，线宽 1.5、视口 24×24；
- [ ] 图标与指标名同时出现；同一语义同一图标；
- [ ] 图标不表达显著性；未连续堆叠；
- [ ] 颜色跟随文本色，仅结论标记用状态色。
