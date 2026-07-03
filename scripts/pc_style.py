"""Shared Matplotlib style for precise-content-skills plotting scripts.

Provides a restrained, publication-oriented style with three background themes
(neutral / warm-paper / solarized) that mirror design/design-tokens.css.
Colors are color-blind accessible (Okabe-Ito / Petroff). See design/colors.md.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from cycler import cycler

# Color-blind-accessible categorical palette (shared across all themes).
ACCESSIBLE_COLORS = [
    "#0072B2",  # blue
    "#D55E00",  # vermillion
    "#009E73",  # bluish green
    "#CC79A7",  # reddish purple
    "#E69F00",  # orange
    "#56B4E9",  # sky blue
    "#000000",  # black
]

# Background / text tokens per theme (mirrors design-tokens.css).
THEMES = {
    "neutral": {
        "bg": "#FFFFFF",
        "bg_subtle": "#F7F8FA",
        "text": "#171717",
        "text_secondary": "#59636E",
        "grid": "#E8EBEF",
    },
    "warm-paper": {
        "bg": "#FAF7F0",
        "bg_subtle": "#F3EEE3",
        "text": "#2B2620",
        "text_secondary": "#6B6255",
        "grid": "#EDE6D8",
    },
    "solarized": {
        "bg": "#FDF6E3",
        "bg_subtle": "#EEE8D5",
        "text": "#073642",
        "text_secondary": "#586E75",
        "grid": "#E4DECB",
    },
}


def apply_style(theme: str = "neutral") -> dict:
    """Apply the publication style for the given theme and return its token map."""
    if theme not in THEMES:
        raise ValueError(f"unknown theme: {theme!r}; choose from {sorted(THEMES)}")
    tokens = THEMES[theme]

    plt.rcParams["axes.prop_cycle"] = cycler(color=ACCESSIBLE_COLORS)
    plt.rcParams.update(
        {
            "figure.facecolor": tokens["bg"],
            "axes.facecolor": tokens["bg"],
            "savefig.facecolor": tokens["bg"],
            "text.color": tokens["text"],
            "axes.labelcolor": tokens["text"],
            "axes.edgecolor": tokens["text_secondary"],
            "xtick.color": tokens["text_secondary"],
            "ytick.color": tokens["text_secondary"],
            "grid.color": tokens["grid"],
            "font.family": "sans-serif",
            "font.sans-serif": [
                "Arial",
                "Helvetica",
                "Noto Sans CJK SC",
                "Source Han Sans SC",
                "DejaVu Sans",
            ],
            "font.size": 9,
            "axes.titlesize": 10,
            "axes.labelsize": 9,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.fontsize": 8,
            "axes.linewidth": 0.8,
            "lines.linewidth": 1.6,
            "lines.markersize": 4.5,
            "grid.linewidth": 0.6,
            "grid.alpha": 0.9,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.unicode_minus": False,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )
    return tokens


def save_figure(fig: plt.Figure, output: str, dpi: int = 300) -> Path:
    """Save a figure as PNG/JPEG/SVG/PDF with publication defaults."""
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)

    suffix = path.suffix.lower()
    if suffix not in {".png", ".jpg", ".jpeg", ".svg", ".pdf"}:
        raise ValueError("output extension must be png, jpg, jpeg, svg, or pdf")

    kwargs = {
        "bbox_inches": "tight",
        "pad_inches": 0.04,
        "dpi": dpi,
        "metadata": {"Creator": "precise-content-skills"},
    }
    if suffix in {".jpg", ".jpeg"}:
        kwargs["pil_kwargs"] = {"quality": 95, "subsampling": 0}
    fig.savefig(path, **kwargs)
    return path


def add_theme_argument(parser) -> None:
    """Register the shared --theme option on an argparse parser."""
    parser.add_argument(
        "--theme",
        choices=sorted(THEMES),
        default="neutral",
        help="background theme (default: neutral / white)",
    )
