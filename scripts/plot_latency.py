"""Plot latency distributions as ECDF or box plots.

Latency and other long-tailed data should not be summarized by a single mean.
This script renders the full distribution and annotates P50/P95/P99 so tail
behavior is visible. See guidelines/data-visualization.md (ECDF / box plot).

Input CSV must have one column of raw latency observations, plus an optional
grouping column for comparing methods.

Examples
--------
    python plot_latency.py latency.csv --value latency_ms --group method \
        --kind ecdf --title "End-to-end latency (32 concurrent)" \
        --xlabel "Latency (ms)" --output ../examples/figures/latency-ecdf.png

    python plot_latency.py latency.csv --value latency_ms --group method \
        --kind box --output ../examples/figures/latency-box.png
"""

from __future__ import annotations

import argparse

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from pc_style import add_theme_argument, apply_style, save_figure

PERCENTILES = [50, 95, 99]


def _ecdf(values):
    ordered = np.sort(values)
    y = np.arange(1, len(ordered) + 1) / len(ordered)
    return ordered, y


def plot_ecdf(df, value, group, title, xlabel):
    fig, ax = plt.subplots(figsize=(6.4, 3.8), constrained_layout=True)
    groups = df.groupby(group, sort=False) if group else [("", df)]
    for name, g in groups:
        x, y = _ecdf(g[value].to_numpy())
        label = str(name) if group else None
        ax.step(x, y, where="post", label=label)
    for p in PERCENTILES:
        q = np.percentile(df[value].to_numpy(), p)
        ax.axvline(q, color="#667085", linestyle="--", linewidth=0.7)
        ax.text(q, 0.02, f"P{p}", fontsize=7, color="#667085",
                rotation=90, va="bottom", ha="right")
    if group:
        ax.legend(title=group, frameon=False)
    ax.set_title(title or "", loc="left", fontweight="bold", pad=8)
    ax.set_xlabel(xlabel or value)
    ax.set_ylabel("Cumulative proportion")
    ax.set_ylim(0, 1.02)
    ax.grid()
    ax.set_axisbelow(True)
    return fig


def plot_box(df, value, group, title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(6.4, 3.8), constrained_layout=True)
    if group:
        labels = list(df[group].drop_duplicates())
        data = [df.loc[df[group] == name, value].to_numpy() for name in labels]
    else:
        labels = [value]
        data = [df[value].to_numpy()]
    bp = ax.boxplot(data, showfliers=True, widths=0.55, patch_artist=True)
    ax.set_xticks(range(1, len(labels) + 1))
    ax.set_xticklabels(labels)
    for patch in bp["boxes"]:
        patch.set_facecolor("#0072B2")
        patch.set_alpha(0.18)
        patch.set_edgecolor("#0072B2")
    for element in ("whiskers", "caps", "medians"):
        for line in bp[element]:
            line.set_color("#0072B2")
    ax.set_title(title or "", loc="left", fontweight="bold", pad=8)
    ax.set_xlabel(xlabel or (group or ""))
    ax.set_ylabel(ylabel or value)
    ax.grid(axis="y")
    ax.set_axisbelow(True)
    return fig


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="CSV of raw latency observations")
    parser.add_argument("--output", required=True)
    parser.add_argument("--value", required=True, help="Column of raw observations")
    parser.add_argument("--group", help="Optional grouping column (method)")
    parser.add_argument("--kind", choices=["ecdf", "box"], default="ecdf")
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
    required = {args.value} | ({args.group} if args.group else set())
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")

    if args.kind == "ecdf":
        fig = plot_ecdf(df, args.value, args.group, args.title, args.xlabel)
    else:
        fig = plot_box(df, args.value, args.group, args.title, args.xlabel, args.ylabel)

    path = save_figure(fig, args.output, dpi=args.dpi)
    plt.close(fig)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
