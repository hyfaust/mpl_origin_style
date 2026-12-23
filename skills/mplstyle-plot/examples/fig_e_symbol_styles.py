"""Figure E: six Origin symbol appearances using symbol_style().

Panels show hollow, solid (new default), colour fill + black edge, colour fill
+ white halo, half fill, and light fill + dark edge.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from origin_style import (  # noqa: E402
    ORIGIN_COLORS,
    apply_origin_style,
    compact_layout,
    label_panels,
    origin_axes,
    symbol_style,
)

FIG_DIR = ROOT / "figures"


def main() -> None:
    apply_origin_style()
    FIG_DIR.mkdir(exist_ok=True)

    rng = np.random.default_rng(5)
    x = np.arange(0.0, 10.1, 1.0)
    y = 62.0 * (1.0 - np.exp(-0.35 * x)) + rng.normal(0.0, 1.5, x.size)
    color = ORIGIN_COLORS[2]

    modes = [
        ("hollow", "hollow (classic)"),
        ("solid", "solid (default)"),
        ("blackedge", "colour fill + black edge"),
        ("halo", "colour fill + white halo"),
        ("half", "half fill"),
        ("lightfill", "light fill + dark edge"),
    ]

    fig, axes = plt.subplots(2, 3, figsize=(9.8, 5.4))
    compact_layout(fig)

    for ax, (kind, description) in zip(axes.flat, modes):
        ax.plot(
            x,
            y,
            "-",
            color=color,
            lw=1.2,
            marker="o",
            zorder=3,
            **symbol_style(kind, color, ms=8),
        )
        ax.set_xlabel("Time (min)")
        ax.set_ylabel("Conversion (%)")
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 70)
        ax.xaxis.set_major_locator(MultipleLocator(2))
        ax.yaxis.set_major_locator(MultipleLocator(10))
        origin_axes(ax)
        ax.text(
            0.04,
            0.95,
            description,
            transform=ax.transAxes,
            ha="left",
            va="top",
            fontsize=10,
        )

    label_panels(fig, axes, style="nature", loc="outer")
    fig.savefig(FIG_DIR / "fig_e_symbol_styles.png")
    fig.savefig(FIG_DIR / "fig_e_symbol_styles.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
