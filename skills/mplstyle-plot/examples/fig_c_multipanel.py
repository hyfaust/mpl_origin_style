"""Figure C: 2x2 multipanel overview of common Origin-style plots.

(a) scatter + linear fit + parameter table
(b) grouped bars + error bars with category x-axis
(c) histogram + normal curve + statistics
(d) dual y-axis (right side is a true red log axis, top stays a black frame)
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
    origin_category_axis,
    origin_twinx,
)

FIG_DIR = ROOT / "figures"


def main() -> None:
    apply_origin_style()
    FIG_DIR.mkdir(exist_ok=True)
    rng = np.random.default_rng(7)

    fig, axes = plt.subplots(2, 2, figsize=(10.4, 7.8))
    compact_layout(fig)
    ax_a, ax_b, ax_c, ax_d = axes.flat

    # ------------------------------------------------------------------ (a)
    x_fit = np.linspace(2, 20, 24)
    y_fit = 3.5 + 2.4 * x_fit + rng.normal(0.0, 2.2, x_fit.size)
    slope, intercept = np.polyfit(x_fit, y_fit, 1)
    y_hat = intercept + slope * x_fit
    corr = float(np.corrcoef(x_fit, y_fit)[0, 1])
    n = x_fit.size
    adj_r2 = 1.0 - (1.0 - corr**2) * (n - 1) / (n - 2)

    ax_a.plot(
        x_fit,
        y_fit,
        linestyle="none",
        marker="o",
        color=ORIGIN_COLORS[0],
        label="Experimental",
    )
    ax_a.plot(x_fit, y_hat, color=ORIGIN_COLORS[1], lw=1.2, label="Linear fit")
    ax_a.set_xlabel("Concentration (mmol/L)")
    ax_a.set_ylabel("Response (a.u.)")
    ax_a.set_xlim(0, 22)
    ax_a.set_ylim(0, 60)
    ax_a.xaxis.set_major_locator(MultipleLocator(5))
    ax_a.yaxis.set_major_locator(MultipleLocator(10))
    origin_axes(ax_a)
    ax_a.legend(loc="lower right")
    params = (
        "Linear fit\n"
        f"Intercept = {intercept:.2f}\n"
        f"Slope = {slope:.3f}\n"
        f"Pearson's r = {corr:.3f}\n"
        f"Adj. R-Square = {adj_r2:.3f}"
    )
    ax_a.text(
        0.04,
        0.96,
        params,
        transform=ax_a.transAxes,
        ha="left",
        va="top",
        fontsize=9.8,
        linespacing=1.35,
        bbox=dict(
            boxstyle="square,pad=0.35",
            facecolor="white",
            edgecolor="black",
            linewidth=0.8,
        ),
    )

    # ------------------------------------------------------------------ (b)
    categories = ["A", "B", "C", "D"]
    idx = np.arange(len(categories))
    width = 0.32
    mean_s1 = np.array([42.0, 52.0, 47.5, 58.0])
    mean_s2 = np.array([36.0, 44.5, 53.0, 49.0])
    err_s1 = np.array([3.5, 4.0, 3.0, 4.5])
    err_s2 = np.array([2.8, 3.6, 4.2, 3.1])
    err_kw = dict(ecolor="black", capsize=3, elinewidth=1.0, capthick=1.0)

    ax_b.bar(
        idx - width / 2,
        mean_s1,
        width,
        yerr=err_s1,
        color=ORIGIN_COLORS[1],
        edgecolor="black",
        linewidth=0.8,
        label="Series 1",
        error_kw=err_kw,
    )
    ax_b.bar(
        idx + width / 2,
        mean_s2,
        width,
        yerr=err_s2,
        color=ORIGIN_COLORS[2],
        edgecolor="black",
        linewidth=0.8,
        label="Series 2",
        error_kw=err_kw,
    )
    ax_b.set_xlabel("Category")
    ax_b.set_ylabel("Response (a.u.)")
    ax_b.set_xticks(idx, categories)
    ax_b.set_xlim(-0.6, len(categories) - 0.4)
    ax_b.set_ylim(0, 70)
    ax_b.yaxis.set_major_locator(MultipleLocator(10))
    origin_axes(ax_b)
    origin_category_axis(ax_b)
    ax_b.legend(loc="upper left", ncol=2)

    # ------------------------------------------------------------------ (c)
    data = rng.normal(0.0, 1.0, 1000)
    mu, sigma = float(data.mean()), float(data.std(ddof=1))
    ax_c.hist(
        data,
        bins=18,
        density=True,
        facecolor="white",
        edgecolor="black",
        linewidth=0.8,
        label="Data",
    )
    xs = np.linspace(data.min() - 0.3, data.max() + 0.3, 300)
    pdf = np.exp(-0.5 * ((xs - mu) / sigma) ** 2) / (sigma * np.sqrt(2.0 * np.pi))
    ax_c.plot(xs, pdf, color=ORIGIN_COLORS[1], lw=1.4, label="Normal fit")
    ax_c.set_xlabel("Measured value (mm)")
    ax_c.set_ylabel("Probability density")
    ax_c.set_xlim(-4.5, 4.5)
    ax_c.set_ylim(0, 0.46)
    ax_c.xaxis.set_major_locator(MultipleLocator(1))
    ax_c.yaxis.set_major_locator(MultipleLocator(0.1))
    origin_axes(ax_c)
    ax_c.legend(loc="upper left")
    stats_text = f"N = {data.size}\nMean = {mu:.2f}\nSD = {sigma:.2f}"
    ax_c.text(
        0.97,
        0.95,
        stats_text,
        transform=ax_c.transAxes,
        ha="right",
        va="top",
        fontsize=10,
        linespacing=1.35,
    )

    # ------------------------------------------------------------------ (d)
    temperature = np.linspace(300, 500, 11)
    conversion = 100.0 / (1.0 + np.exp(-(temperature - 380.0) / 28.0))
    rate_constant = 1.0e-4 * np.exp((temperature - 300.0) / 50.0)

    ax_d.plot(
        temperature,
        conversion,
        color=ORIGIN_COLORS[0],
        lw=1.2,
        marker="o",
        label="Conversion",
    )
    ax_d.set_xlabel("Temperature (K)")
    ax_d.set_ylabel("Conversion (%)")
    ax_d.set_xlim(300, 500)
    ax_d.set_ylim(0, 100)
    ax_d.xaxis.set_major_locator(MultipleLocator(50))
    ax_d.yaxis.set_major_locator(MultipleLocator(20))
    origin_axes(ax_d)

    ax_d2 = origin_twinx(ax_d, color="#FF0000", log=True)
    ax_d2.plot(
        temperature,
        rate_constant,
        color=ORIGIN_COLORS[1],
        lw=1.2,
        marker="s",
        label="Rate constant",
    )
    ax_d2.set_ylabel(r"Rate constant (s$^{-1}$)")

    handles_a, labels_a = ax_d.get_legend_handles_labels()
    handles_b, labels_b = ax_d2.get_legend_handles_labels()
    ax_d.legend(handles_a + handles_b, labels_a + labels_b, loc="lower right")

    label_panels(fig, axes, style="nature", loc="outer")
    fig.savefig(FIG_DIR / "fig_c_multipanel.png")
    fig.savefig(FIG_DIR / "fig_c_multipanel.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
