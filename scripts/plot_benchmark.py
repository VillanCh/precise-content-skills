"""Generate publication-oriented benchmark figures (bar / line / scatter).

Reads a CSV of real benchmark data and renders a restrained, color-blind-safe
figure. Never fabricate data: the input CSV must come from actual measurements.

Examples
--------
    python plot_benchmark.py benchmark.csv --kind bar \
        --x method --y latency_ms --series mode --error ci95 \
        --title "P95 latency under 32 concurrent workers" \
        --ylabel "P95 latency (ms)" --output ../examples/figures/p95-latency.png

    python plot_benchmark.py scaling.csv --kind line \
        --x concurrency --y throughput --series method --error ci95 \
        --title "Throughput scaling by concurrency" \
        --xlabel "Concurrent workers" --ylabel "Throughput (tasks/s)" \
        --output ../examples/figures/throughput-scaling.png
"""

from __future__ import annotations

import argparse

import matplotlib.pyplot as plt
import pandas as pd

from pc_style import add_theme_argument, apply_style, save_figure


def plot_bar(df, x, y, series, error, title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(6.4, 3.6), constrained_layout=True)
    if series:
        values = df.pivot(index=x, columns=series, values=y)
        errors = df.pivot(index=x, columns=series, values=error) if error else None
        values.plot.bar(
            ax=ax, yerr=errors, capsize=2.5 if error else 0,
            width=0.78, edgecolor="white", linewidth=0.5,
        )
        ax.legend(title=series, frameon=False)
        ax.grid(axis="y")
    else:
        ordered = df.sort_values(y, ascending=True)
        ax.barh(
            ordered[x], ordered[y],
            xerr=ordered[error] if error else None,
            capsize=2.5 if error else 0, edgecolor="white", linewidth=0.5,
        )
        ax.grid(axis="x")
    ax.set_title(title or "", loc="left", fontweight="bold", pad=8)
    ax.set_xlabel(xlabel or (x if series else y))
    ax.set_ylabel(ylabel or (y if series else ""))
    ax.set_axisbelow(True)
    return fig


def plot_line(df, x, y, series, error, title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(6.4, 3.6), constrained_layout=True)
    groups = df.groupby(series, sort=False) if series else [("", df)]
    for name, group in groups:
        group = group.sort_values(x)
        label = str(name) if series else None
        ax.plot(group[x], group[y], marker="o", label=label)
        if error:
            lower = group[y] - group[error]
            upper = group[y] + group[error]
            ax.fill_between(group[x], lower, upper, alpha=0.16, linewidth=0)
    if series:
        ax.legend(title=series, frameon=False)
    ax.set_title(title or "", loc="left", fontweight="bold", pad=8)
    ax.set_xlabel(xlabel or x)
    ax.set_ylabel(ylabel or y)
    ax.grid(axis="y")
    ax.set_axisbelow(True)
    return fig


def plot_scatter(df, x, y, series, title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(6.4, 3.6), constrained_layout=True)
    groups = df.groupby(series, sort=False) if series else [("", df)]
    for name, group in groups:
        label = str(name) if series else None
        ax.scatter(
            group[x], group[y], s=34, label=label,
            edgecolors="white", linewidths=0.5,
        )
    if series:
        ax.legend(title=series, frameon=False)
    ax.set_title(title or "", loc="left", fontweight="bold", pad=8)
    ax.set_xlabel(xlabel or x)
    ax.set_ylabel(ylabel or y)
    ax.grid()
    ax.set_axisbelow(True)
    return fig


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="CSV input file")
    parser.add_argument("--output", required=True, help="Output path: .png/.jpg/.svg/.pdf")
    parser.add_argument("--kind", choices=["bar", "line", "scatter"], default="bar")
    parser.add_argument("--x", required=True, help="Column mapped to x/category")
    parser.add_argument("--y", required=True, help="Column mapped to value")
    parser.add_argument("--series", help="Optional grouping/series column")
    parser.add_argument("--error", help="Optional symmetric error column")
    parser.add_argument("--title")
    parser.add_argument("--xlabel")
    parser.add_argument("--ylabel")
    parser.add_argument("--dpi", type=int, default=300)
    add_theme_argument(parser)
    return parser.parse_args()


def main():
    args = parse_args()
    apply_style(args.theme)

    df = pd.read_csv(args.input)
    required = {args.x, args.y}
    if args.series:
        required.add(args.series)
    if args.error:
        required.add(args.error)
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")

    if args.kind == "bar":
        fig = plot_bar(df, args.x, args.y, args.series, args.error,
                       args.title, args.xlabel, args.ylabel)
    elif args.kind == "line":
        fig = plot_line(df, args.x, args.y, args.series, args.error,
                        args.title, args.xlabel, args.ylabel)
    else:
        fig = plot_scatter(df, args.x, args.y, args.series,
                           args.title, args.xlabel, args.ylabel)

    path = save_figure(fig, args.output, dpi=args.dpi)
    plt.close(fig)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
