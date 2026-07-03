# Benchmark 示例数据

本目录的 CSV 为**合成示例数据**，仅用于演示脚本与图表风格，不代表任何真实产品的测量结果。
真实报告中必须使用真实测量数据，并按 [`../../guidelines/benchmark-reporting.md`](../../guidelines/benchmark-reporting.md) 记录实验条件。

| 文件 | 内容 | 配套脚本 |
|---|---|---|
| `latency.csv` | 冷/热启动下两方法的 P95 延迟与 95% CI | `plot_benchmark.py --kind bar` |
| `scaling.csv` | 不同并发下的吞吐与 95% CI | `plot_benchmark.py --kind line` |
| `tradeoff.csv` | 准确率-延迟权衡（每方法一个点） | `plot_benchmark.py --kind scatter` |
| `latency_raw.csv` | 两方法各 200 个原始延迟观测（长尾） | `plot_latency.py --kind ecdf/box` |
| `peak_rss.csv` | 各方法峰值 RSS 与 95% CI | `plot_memory.py --kind peak` |
| `mem_timeline.csv` | 两方法 RSS 随时间变化 | `plot_memory.py --kind timeseries` |

一键重建全部示例图（PNG + SVG）：

```bash
python ../../scripts/export_figures.py ../figures/figures.manifest.json
```

生成的图见 [`../figures/`](../figures/)。完整的报告写法见 [`example-benchmark-report.md`](./example-benchmark-report.md)。
