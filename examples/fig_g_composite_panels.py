"""Figure G: 3+4 composite figure with Nature-style panel labels.

Demonstrates an irregular subgridspec layout, a-g bold sans-serif labels at the
outer top-left of each panel, no subplot titles, inner annotations, an inset
axes, an image panel with roman-numeral labels, solid symbols, a twin log axis,
grouped bars and a scatter panel.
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
    inner_label,
    label_panels,
    origin_axes,
    origin_category_axis,
    origin_twinx,
)

FIG_DIR = ROOT / "figures"


def main() -> None:
    apply_origin_style()
    FIG_DIR.mkdir(exist_ok=True)
    rng = np.random.default_rng(12)

    fig = plt.figure(figsize=(11.8, 6.4))
    compact_layout(fig)

    gs = fig.add_gridspec(2, 1, height_ratios=[1.0, 1.15])
    gtop = gs[0].subgridspec(1, 3, width_ratios=[1.0, 1.15, 1.20])
    gbot = gs[1].subgridspec(1, 4, width_ratios=[1.25, 1.0, 1.0, 1.0])
    axs = [fig.add_subplot(gtop[0, i]) for i in range(3)] + [
        fig.add_subplot(gbot[0, i]) for i in range(4)
    ]
    ax_a, ax_b, ax_c, ax_d, ax_e, ax_f, ax_g = axs

    # ------------------------------------------------------------------ (a)
    x_cap = np.linspace(0.0, 14.0, 8)
    for i, current in enumerate([10, 100, 200]):
        voltage = 1.8 - 0.04 * x_cap - (0.0005 * current) * np.sqrt(x_cap)
        ax_a.plot(
            x_cap,
            voltage,
            color=ORIGIN_COLORS[i],
            lw=1.2,
            marker="o",
            label=f"{current} μA",
        )
    ax_a.set_xlabel("Capacity (μAh)")
    ax_a.set_ylabel("Voltage (V)")
    ax_a.set_xlim(0, 14)
    ax_a.set_ylim(0.6, 2.0)
    ax_a.xaxis.set_major_locator(MultipleLocator(2))
    ax_a.yaxis.set_major_locator(MultipleLocator(0.5))
    origin_axes(ax_a)
    ax_a.legend(loc="upper right", fontsize=8.5)

    # ------------------------------------------------------------------ (b)
    temperature_b = np.linspace(300.0, 400.0, 9)
    rate_b = 2.0e-4 * np.exp((temperature_b - 300.0) / 35.0)
    ax_b.plot(
        temperature_b,
        rate_b,
        color=ORIGIN_COLORS[1],
        lw=1.2,
        marker="^",
        ms=8.5,
    )
    ax_b.set_yscale("log")
    ax_b.set_xlabel("Temperature (K)")
    ax_b.set_ylabel(r"Rate constant (s$^{-1}$)")
    ax_b.set_xlim(300, 400)
    ax_b.set_ylim(1e-4, 5e-3)
    ax_b.xaxis.set_major_locator(MultipleLocator(25))
    origin_axes(ax_b)

    # ------------------------------------------------------------------ (c)
    cycles = np.arange(0, 401, 25)
    retention = 100.0 * np.exp(-cycles / 2500.0) + rng.normal(0.0, 0.25, cycles.size)
    ax_c.plot(cycles, retention, color=ORIGIN_COLORS[0], lw=1.2, marker="o")
    ax_c.set_xlabel("Cycle number")
    ax_c.set_ylabel("Capacity retention (%)")
    ax_c.set_xlim(0, 400)
    ax_c.set_ylim(60, 105)
    ax_c.xaxis.set_major_locator(MultipleLocator(100))
    ax_c.yaxis.set_major_locator(MultipleLocator(10))
    origin_axes(ax_c)
    ax_c.text(
        0.50,
        0.92,
        "Current: 100 μA",
        transform=ax_c.transAxes,
        ha="center",
        va="top",
        fontsize=9,
    )

    ax_in = ax_c.inset_axes([0.52, 0.21, 0.42, 0.30])
    x_in = np.linspace(0.0, 10.0, 6)
    ax_in.plot(
        x_in,
        1.8 - 0.06 * x_in,
        color=ORIGIN_COLORS[2],
        lw=1.0,
        marker="s",
        ms=4.0,
    )
    ax_in.plot(
        x_in,
        1.7 - 0.06 * x_in,
        color=ORIGIN_COLORS[1],
        lw=1.0,
        marker="s",
        ms=4.0,
    )
    ax_in.set_xlabel("Capacity (μAh)", fontsize=7, labelpad=1)
    ax_in.set_xlim(0, 10)
    ax_in.set_ylim(1.0, 1.9)
    ax_in.set_xticks([0, 5, 10])
    ax_in.set_yticks([1.2, 1.5, 1.8])
    origin_axes(ax_in)
    ax_in.tick_params(which="both", direction="in", labelsize=6.5, length=3, width=0.8)
    ax_in.tick_params(which="minor", length=1.5)

    # ------------------------------------------------------------------ (d)
    ax_d.set_axis_off()
    yy, xx = np.mgrid[0:200, 0:200]
    image = (
        0.72
        + 0.10 * np.sin(xx / 17.0)
        + 0.08 * np.cos(yy / 21.0)
        + 0.06 * np.sin((xx + yy) / 29.0)
    )
    image[:100, :100] += 0.05
    image[:100, 100:] -= 0.04
    image[100:, :100] -= 0.05
    image[100:, 100:] += 0.04
    ax_d.imshow(np.clip(image, 0.0, 1.0), cmap="gray", vmin=0, vmax=1, aspect="auto")
    for text, (xx0, yy0) in zip(
        ["i", "ii", "iii", "iv"],
        [(0.04, 0.96), (0.54, 0.96), (0.04, 0.46), (0.54, 0.46)],
    ):
        inner_label(ax_d, text, x=xx0, y=yy0, fontsize=10)

    # ------------------------------------------------------------------ (e)
    temperature_e = np.linspace(300.0, 500.0, 9)
    conversion = 100.0 / (1.0 + np.exp(-(temperature_e - 390.0) / 28.0))
    rate_e = 2.0e-4 * np.exp((temperature_e - 300.0) / 45.0)
    ax_e.plot(
        temperature_e,
        conversion,
        color=ORIGIN_COLORS[0],
        lw=1.2,
        marker="o",
        label="Conversion",
    )
    ax_e.set_xlabel("Temperature (K)")
    ax_e.set_ylabel("Conversion (%)")
    ax_e.set_xlim(300, 500)
    ax_e.set_ylim(0, 100)
    ax_e.xaxis.set_major_locator(MultipleLocator(50))
    ax_e.yaxis.set_major_locator(MultipleLocator(25))
    origin_axes(ax_e)

    ax_e2 = origin_twinx(ax_e, color="#FF0000", log=True)
    ax_e2.plot(
        temperature_e,
        rate_e,
        color=ORIGIN_COLORS[1],
        lw=1.2,
        marker="s",
        label="Rate constant",
    )
    ax_e2.set_ylabel(r"Rate (s$^{-1}$)")
    handles_e1, labels_e1 = ax_e.get_legend_handles_labels()
    handles_e2, labels_e2 = ax_e2.get_legend_handles_labels()
    ax_e.legend(
        handles_e1 + handles_e2,
        labels_e1 + labels_e2,
        loc="lower right",
        fontsize=8,
    )

    # ------------------------------------------------------------------ (f)
    categories = ["A", "B", "C", "D"]
    idx = np.arange(len(categories))
    width = 0.34
    mean_1 = np.array([42.0, 52.0, 48.0, 58.0])
    mean_2 = np.array([36.0, 45.0, 53.0, 49.0])
    err_1 = np.array([3.5, 4.0, 3.0, 4.5])
    err_2 = np.array([2.8, 3.6, 4.2, 3.1])
    err_kw = dict(ecolor="black", capsize=3, elinewidth=1.0, capthick=1.0)

    ax_f.bar(
        idx - width / 2,
        mean_1,
        width,
        yerr=err_1,
        color=ORIGIN_COLORS[1],
        edgecolor="black",
        linewidth=0.8,
        label="Series 1",
        error_kw=err_kw,
    )
    ax_f.bar(
        idx + width / 2,
        mean_2,
        width,
        yerr=err_2,
        color=ORIGIN_COLORS[2],
        edgecolor="black",
        linewidth=0.8,
        label="Series 2",
        error_kw=err_kw,
    )
    ax_f.set_xlabel("Category")
    ax_f.set_ylabel("Response (a.u.)")
    ax_f.set_xticks(idx, categories)
    ax_f.set_xlim(-0.6, len(categories) - 0.4)
    ax_f.set_ylim(0, 85)
    ax_f.yaxis.set_major_locator(MultipleLocator(20))
    origin_axes(ax_f)
    origin_category_axis(ax_f)
    ax_f.legend(loc="upper left", fontsize=8, ncol=1)

    # ------------------------------------------------------------------ (g)
    x_g = np.linspace(2.0, 20.0, 24)
    y_g = 3.5 + 2.4 * x_g + rng.normal(0.0, 2.2, x_g.size)
    slope, intercept = np.polyfit(x_g, y_g, 1)
    ax_g.scatter(
        x_g,
        y_g,
        s=7.5**2,
        c=ORIGIN_COLORS[2],
        edgecolors="face",
        linewidths=0.8,
        label="Data",
        zorder=3,
    )
    ax_g.plot(
        x_g,
        intercept + slope * x_g,
        color=ORIGIN_COLORS[1],
        lw=1.2,
        label="Linear fit",
    )
    ax_g.set_xlabel("Concentration (mmol/L)")
    ax_g.set_ylabel("Response (a.u.)")
    ax_g.set_xlim(0, 22)
    ax_g.set_ylim(0, 60)
    ax_g.xaxis.set_major_locator(MultipleLocator(10))
    ax_g.yaxis.set_major_locator(MultipleLocator(20))
    origin_axes(ax_g)
    ax_g.legend(loc="lower right", fontsize=8)

    label_panels(fig, axs, style="nature", loc="outer", fontsize=12)
    fig.savefig(FIG_DIR / "fig_g_composite_panels.png")
    fig.savefig(FIG_DIR / "fig_g_composite_panels.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
