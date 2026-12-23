"""Figure H: four bundled palette cycles rendered with the same data.

Each palette gets one figure with:
  (a) six line series with solid markers using the first six cycle colours;
  (b) one bar per colour in the full cycle, with the hex code printed inside.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.ticker import MultipleLocator

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from origin_style import (  # noqa: E402
    ORIGIN_MARKERS,
    PALETTE_NAMES,
    apply_origin_style,
    compact_layout,
    label_panels,
    origin_axes,
    origin_category_axis,
    symbol_style,
    use_palette,
)

FIG_DIR = ROOT / "figures"
PALETTE_LABELS = {
    "classic": "classic (Origin, 10 colours)",
    "colorblind": "colorblind (seaborn, 6 colours)",
    "tableau": "tableau (colorblind10, 10 colours)",
    "tab10": "tab10 (Matplotlib, 10 colours)",
}


def _text_color(color: str) -> str:
    """Choose black or white text for readable labels on a filled bar."""
    red, green, blue = to_rgb(color)
    luminance = 0.299 * red + 0.587 * green + 0.114 * blue
    return "white" if luminance < 0.55 else "black"


def render_palette(name: str) -> None:
    use_palette(name)
    colors = list(mpl.rcParams["axes.prop_cycle"].by_key()["color"])

    x = np.linspace(0.0, 10.0, 9)
    fig, (ax_lines, ax_bars) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    compact_layout(fig, w_pad=0.12, h_pad=0.14, wspace=0.03, hspace=0.03)

    for i in range(6):
        color = colors[i]
        y = 5.0 + 8.5 * i + 1.8 * np.sin(0.7 * x + 0.6 * i) + 0.8 * x
        ax_lines.plot(
            x,
            y,
            color=color,
            marker=ORIGIN_MARKERS[i % len(ORIGIN_MARKERS)],
            markevery=2,
            label=f"Series {i + 1}",
            **symbol_style("solid", color, ms=6.0, mew=0.7),
        )
    ax_lines.set_xlabel("Time (min)")
    ax_lines.set_ylabel("Response (a.u.)")
    ax_lines.set_xlim(0, 10)
    ax_lines.set_ylim(0, 100)
    ax_lines.xaxis.set_major_locator(MultipleLocator(2))
    ax_lines.yaxis.set_major_locator(MultipleLocator(20))
    origin_axes(ax_lines)
    ax_lines.legend(
        loc="upper left",
        ncol=2,
        fontsize=8.0,
        handlelength=1.6,
        columnspacing=1.0,
    )
    ax_lines.text(
        0.97,
        0.96,
        PALETTE_LABELS[name],
        transform=ax_lines.transAxes,
        ha="right",
        va="top",
        fontsize=9,
    )

    heights = np.array([42, 58, 51, 67, 74, 63, 70, 55, 61, 49], dtype=float)
    count = len(colors)
    positions = np.arange(count)
    bar_heights = heights[:count]
    ax_bars.bar(
        positions,
        bar_heights,
        width=0.72,
        color=colors,
        edgecolor="black",
        linewidth=0.8,
    )
    for pos, height, color in zip(positions, bar_heights, colors):
        ax_bars.text(
            pos,
            4,
            color.upper(),
            rotation=90,
            ha="center",
            va="bottom",
            fontsize=6.5,
            color=_text_color(color),
        )
    ax_bars.set_xlabel("Palette index")
    ax_bars.set_ylabel("Example value (a.u.)")
    ax_bars.set_xlim(-0.6, count - 0.4)
    ax_bars.set_ylim(0, 85)
    ax_bars.set_xticks(positions, [str(i + 1) for i in range(count)])
    ax_bars.yaxis.set_major_locator(MultipleLocator(20))
    origin_axes(ax_bars)
    origin_category_axis(ax_bars)

    label_panels(fig, [ax_lines, ax_bars], style="nature", loc="outer")
    fig.savefig(FIG_DIR / f"fig_h_palette_{name}.png")
    fig.savefig(FIG_DIR / f"fig_h_palette_{name}.pdf")
    plt.close(fig)


def main() -> None:
    apply_origin_style()
    FIG_DIR.mkdir(exist_ok=True)
    for name in PALETTE_NAMES:
        render_palette(name)
    use_palette("classic")


if __name__ == "__main__":
    main()
