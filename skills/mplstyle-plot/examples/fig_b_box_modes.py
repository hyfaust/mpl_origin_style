"""Figure B: comparison of the three Origin frame modes.

(a) box=False              -> open frame, left/bottom axes only
(b) box=True               -> closed frame, top/right are tick-free frame lines
(c) opposite_ticks=True    -> all four sides carry inward ticks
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

from origin_style import ORIGIN_COLORS, apply_origin_style, origin_axes  # noqa: E402

FIG_DIR = ROOT / "figures"


def main() -> None:
    apply_origin_style()
    FIG_DIR.mkdir(exist_ok=True)

    x = np.linspace(0, 10, 101)
    y = np.exp(-x / 4.0) * np.sin(2.0 * x)

    modes = [
        ("(a) box=False", {"box": False}),
        ("(b) box=True (default)", {"box": True}),
        ("(c) opposite_ticks=True", {"box": True, "opposite_ticks": True}),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(12.0, 3.8))
    for ax, (title, kwargs) in zip(axes, modes):
        ax.plot(
            x,
            y,
            color=ORIGIN_COLORS[0],
            lw=1.2,
            marker="o",
            markevery=10,
        )
        ax.set_title(title, fontsize=11.5, pad=8)
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Signal (a.u.)")
        ax.set_xlim(0, 10)
        ax.set_ylim(-1.0, 1.0)
        ax.xaxis.set_major_locator(MultipleLocator(2))
        ax.yaxis.set_major_locator(MultipleLocator(0.5))
        origin_axes(ax, **kwargs)

        if title.startswith("(b)"):
            ax.annotate(
                "frame line, no ticks",
                xy=(5.0, 0.99),
                xytext=(3.6, 0.70),
                fontsize=10,
                ha="left",
                arrowprops=dict(arrowstyle="->", lw=1.0, color="black"),
            )
        elif title.startswith("(c)"):
            ax.annotate(
                "ticks on all sides",
                xy=(7.0, 0.99),
                xytext=(4.8, 0.70),
                fontsize=10,
                ha="left",
                arrowprops=dict(arrowstyle="->", lw=1.0, color="black"),
            )

    fig.tight_layout(pad=0.6)
    fig.savefig(FIG_DIR / "fig_b_box_modes.png")
    fig.savefig(FIG_DIR / "fig_b_box_modes.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
