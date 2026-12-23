"""Figure D: Chinese labels with Times-style Latin glyphs and STIX math.

Chinese axis titles, legend entries and annotation use SimSun / Songti,
while numeric tick labels are forced to Times New Roman with cn_tick_font().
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
    cn_tick_font,
    origin_axes,
    use_chinese,
)

FIG_DIR = ROOT / "figures"


def main() -> None:
    apply_origin_style()
    use_chinese()
    FIG_DIR.mkdir(exist_ok=True)

    x = np.linspace(20, 300, 57)
    y_a = 0.118 + 3.6e-4 * x + 1.1e-6 * x**2
    y_b = 0.095 + 2.8e-4 * x + 2.0e-7 * x**2

    fig, ax = plt.subplots(figsize=(5.6, 4.0))
    ax.plot(
        x,
        y_a,
        color=ORIGIN_COLORS[0],
        lw=1.2,
        marker="o",
        markevery=7,
        label="样品 A",
    )
    ax.plot(
        x,
        y_b,
        color=ORIGIN_COLORS[1],
        lw=1.2,
        marker="s",
        markevery=7,
        label="样品 B",
    )

    ax.set_xlabel("温度 (°C)")
    # Unicode superscripts avoid mixing CJK and mathtext in one Text object;
    # Matplotlib routes any string containing '$' entirely through mathtext,
    # whose default fonts have no CJK glyphs.
    ax.set_ylabel("热导率 (W·m⁻¹·K⁻¹)")
    ax.set_xlim(20, 300)
    ax.set_ylim(0.08, 0.36)
    ax.xaxis.set_major_locator(MultipleLocator(50))
    ax.yaxis.set_major_locator(MultipleLocator(0.05))
    origin_axes(ax)
    cn_tick_font(ax)
    ax.legend(loc="upper left")

    ax.annotate(
        "特征点",
        xy=(100.0, 0.118 + 3.6e-4 * 100.0 + 1.1e-6 * 100.0**2),
        xytext=(38.0, 0.285),
        fontsize=11,
        ha="left",
        arrowprops=dict(arrowstyle="->", lw=1.0, color="black"),
    )

    fig.tight_layout(pad=0.4)
    fig.savefig(FIG_DIR / "fig_d_chinese.png")
    fig.savefig(FIG_DIR / "fig_d_chinese.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
