"""Figure A: single-axis line plot in Origin classic style.

Left/bottom are true axes with inward major and minor ticks. Top/right are
frame lines only, with no ticks or labels.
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
    origin_axes,
)

FIG_DIR = ROOT / "figures"


def main() -> None:
    apply_origin_style()
    FIG_DIR.mkdir(exist_ok=True)

    x = np.linspace(300, 700, 81)
    y_a = 0.85 * np.exp(-0.5 * ((x - 420) / 55) ** 2) + 0.22 * np.exp(
        -0.5 * ((x - 610) / 35) ** 2
    )
    y_b = (
        0.65 * np.exp(-0.5 * ((x - 445) / 50) ** 2)
        + 0.16
        + 0.10 * np.exp(-0.5 * ((x - 620) / 45) ** 2)
    )
    y_c = (
        0.50 * np.exp(-0.5 * ((x - 470) / 65) ** 2)
        + 0.12
        + 0.08 * np.exp(-0.5 * ((x - 590) / 40) ** 2)
    )

    series = [
        (y_a, "Sample A", ORIGIN_COLORS[0], "o"),
        (y_b, "Sample B", ORIGIN_COLORS[1], "s"),
        (y_c, "Sample C", ORIGIN_COLORS[2], "^"),
    ]

    fig, ax = plt.subplots(figsize=(5.2, 3.9))
    for y, label, color, marker in series:
        ax.plot(
            x,
            y,
            color=color,
            lw=1.2,
            marker=marker,
            markevery=8,
            label=label,
        )

    ax.set_xlabel("Wavelength (nm)")
    ax.set_ylabel("Absorbance (a.u.)")
    ax.set_xlim(300, 700)
    ax.set_ylim(0.0, 1.0)
    ax.xaxis.set_major_locator(MultipleLocator(100))
    ax.yaxis.set_major_locator(MultipleLocator(0.2))
    origin_axes(ax, box=True)
    ax.legend(loc="upper right")

    peak = int(np.argmax(y_a))
    ax.annotate(
        r"$\lambda_{\mathrm{max}} = 420\ \mathrm{nm}$",
        xy=(x[peak], y_a[peak]),
        xytext=(310, 0.95),
        ha="left",
        va="top",
        fontsize=11,
        arrowprops=dict(arrowstyle="->", lw=1.0, color="black"),
    )

    fig.tight_layout(pad=0.4)
    fig.savefig(FIG_DIR / "fig_a_line.png")
    fig.savefig(FIG_DIR / "fig_a_line.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
