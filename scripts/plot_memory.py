"""Plot memory usage: peak comparison (bar) or usage over time (line).

Memory must be reported with an explicit aggregation (peak RSS by default) and
unit. This script supports two modes:

- peak: horizontal bar of peak memory per method (with optional error).
- timeseries: memory over time per method, with peak markers annotated.

See guidelines/benchmark-reporting.md (report peak memory) and terminology.md
(MB/GB vs MiB/GiB units).

Examples
--------
    python plot_memory.py peak_rss.csv --kind peak \
        --method method --value peak_rss_mb --error ci95 \
        --unit MB --title "Peak RSS by method" \
        --output ../examples/figures/peak-rss.png

    python plot_memory.py mem_timeline.csv --kind timeseries \
        --time t_s --value rss_mb --group method --unit MB \
        --title "RSS over time" --output ../examples/figures/rss-timeline.png
"""

from __future__ import annotations

import argparse

import matplotlib.pyplot as plt
import pandas as pd

from pc_style import add_theme_argument, apply_style, save_figure


def plot_peak(df, method, value, error, unit, title):
    fig, ax = plt.subplots(figsize=(6.4, 3.6), constrained_layout=True)
    ordered = df.sort_values(value, ascending=True)
    ax.barh(
        ordered[method], ordered[value],
        xerr=ordered[error] if error else None,
        capsize=2.5 if error else 0, edgecolor="white", linewidth=0.5,
    )
    ax.set_title(title or "", loc="left", fontweight="bold", pad=8)
    ax.set_xlabel(f"Peak memory ({unit}) \u2193")
    ax.grid(axis="x")
    ax.set_axisbelow(True)
    return fig


def plot_timeseries(df, time, value, group, unit, title):
    fig, ax = plt.subplots(figsize=(6.4, 3.6), constrained_layout=True)
    groups = df.groupby(group, sort=False) if group else [("", df)]
    for name, g in groups:
        g = g.sort_values(time)
        label = str(name) if group else None
        line, = ax.plot(g[time], g[value], label=label)
        peak_idx = g[value].idxmax()
        ax.scatter(g.loc[peak_idx, time], g.loc[peak_idx, value],
                   color=line.get_color(), s=28, zorder=5,
                   edgecolors="white", linewidths=0.5)
    if group:
        ax.legend(title=group, frameon=False)
    ax.set_title(title or "", loc="left", fontweight="bold", pad=8)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel(f"RSS ({unit})")
    ax.grid(axis="y")
    ax.set_axisbelow(True)
    return fig


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("--output", required=True)
    parser.add_argument("--kind", choices=["peak", "timeseries"], default="peak")
    parser.add_argument("--method", help="Method column (peak mode)")
    parser.add_argument("--time", help="Time column (timeseries mode)")
    parser.add_argument("--value", required=True, help="Memory value column")
    parser.add_argument("--group", help="Grouping column (timeseries mode)")
    parser.add_argument("--error", help="Symmetric error column (peak mode)")
    parser.add_argument("--unit", default="MB", help="Memory unit label (MB/GB/MiB/GiB)")
    parser.add_argument("--title")
    parser.add_argument("--dpi", type=int, default=300)
    add_theme_argument(parser)
    return parser.parse_args()


def main():
    args = parse_args()
    apply_style(args.theme)

    df = pd.read_csv(args.input)
    if args.kind == "peak":
        if not args.method:
            raise ValueError("--method is required for --kind peak")
        required = {args.method, args.value} | ({args.error} if args.error else set())
        missing = required.difference(df.columns)
        if missing:
            raise ValueError(f"missing columns: {sorted(missing)}")
        fig = plot_peak(df, args.method, args.value, args.error, args.unit, args.title)
    else:
        if not args.time:
            raise ValueError("--time is required for --kind timeseries")
        required = {args.time, args.value} | ({args.group} if args.group else set())
        missing = required.difference(df.columns)
        if missing:
            raise ValueError(f"missing columns: {sorted(missing)}")
        fig = plot_timeseries(df, args.time, args.value, args.group, args.unit, args.title)

    path = save_figure(fig, args.output, dpi=args.dpi)
    plt.close(fig)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
