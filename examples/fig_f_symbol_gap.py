"""Figure F: default line/marker connection vs Origin "Gap to Symbol".

Left: the line is drawn continuously underneath the solid markers.
Right: line_with_symbol_gap() masks the line around each marker.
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
    line_with_symbol_gap,
    origin_axes,
    symbol_style,
)

FIG_DIR = ROOT / "figures"


def main() -> None:
    apply_origin_style()
    FIG_DIR.mkdir(exist_ok=True)

    x = np.linspace(0.0, 10.0, 9)
    y = 2.2 + np.sin(0.9 * x) + 0.09 * x
    color = ORIGIN_COLORS[2]

    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.8))
    compact_layout(fig)

    for ax in axes:
        ax.set_xlabel("Position (a.u.)")
        ax.set_ylabel("Signal (a.u.)")
        ax.set_xlim(-0.5, 10.5)
        ax.set_ylim(1.6, 4.2)
        ax.xaxis.set_major_locator(MultipleLocator(2))
        ax.yaxis.set_major_locator(MultipleLocator(0.5))
        origin_axes(ax)

    axes[0].plot(
        x,
        y,
        color=color,
        lw=1.2,
        marker="o",
        **symbol_style("solid", color, ms=12),
    )
    line_with_symbol_gap(axes[1], x, y, color=color, marker="o", ms=12, lw=1.2)

    axes[0].text(
        0.04,
        0.95,
        "default: line passes under markers",
        transform=axes[0].transAxes,
        ha="left",
        va="top",
        fontsize=10,
    )
    axes[1].text(
        0.04,
        0.95,
        "line_with_symbol_gap: gap = 20% of ms",
        transform=axes[1].transAxes,
        ha="left",
        va="top",
        fontsize=10,
    )

    label_panels(fig, axes, style="nature", loc="outer")
    fig.savefig(FIG_DIR / "fig_f_symbol_gap.png")
    fig.savefig(FIG_DIR / "fig_f_symbol_gap.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
