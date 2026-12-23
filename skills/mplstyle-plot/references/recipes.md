# Plotting recipes for mplstyle-plot

Read this file before generating a new plotting script. All referenced runtime files are
bundled inside this skill directory; the user's working directory does not need to contain
the original project.

## Skeleton

The generated script is saved to `<cwd>/<output_dir>/<file_stem>.py` and images are saved
next to it. Replace `<absolute skill directory>` with the directory containing this skill's
`SKILL.md`.

```python
from pathlib import Path
import sys

import matplotlib

matplotlib.use("Agg")

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator

SKILL_DIR = Path(r"<absolute skill directory>")
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from origin_style import (  # noqa: E402
    apply_origin_style,
    compact_layout,
    label_panels,
    line_with_symbol_gap,
    origin_axes,
    origin_category_axis,
    origin_twinx,
    symbol_style,
    use_chinese,
)

PALETTE = "classic"       # classic | colorblind | tableau | tab10
OUTPUT_DIR = Path(__file__).resolve().parent
FILE_STEM = "origin_plot"
EXPORT = "both"           # both | png | pdf

apply_origin_style(palette=PALETTE)
# For Chinese labels, call after apply_origin_style:
# use_chinese(single_font=False)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
COLORS = list(mpl.rcParams["axes.prop_cycle"].by_key()["color"])
```

## Axis limits, major ticks, margins

Keep data-area margins at zero by default; pick a nice major interval and round the limits
to it so there is no awkward whitespace.

```python
def nice_step(span, target=6):
    """Pick a 1/2/2.5/5 x 10^n major interval with about target ticks."""
    raw = max(abs(float(span)) / target, 1e-12)
    magnitude = 10 ** np.floor(np.log10(raw))
    for factor in (1.0, 2.0, 2.5, 5.0, 10.0):
        step = factor * magnitude
        if step >= raw:
            return step
    return 10.0 * magnitude


def set_axis(ax, x, y, x_pad=0.0, y_pad=0.0):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    x_step = nice_step(x.max() - x.min())
    y_step = nice_step(y.max() - y.min())
    x_lo = np.floor((x.min() - x_pad * (x.max() - x.min())) / x_step) * x_step
    x_hi = np.ceil((x.max() + x_pad * (x.max() - x.min())) / x_step) * x_step
    y_lo = np.floor((y.min() - y_pad * (y.max() - y.min())) / y_step) * y_step
    y_hi = np.ceil((y.max() + y_pad * (y.max() - y.min())) / y_step) * y_step
    ax.set_xlim(x_lo, x_hi)
    ax.set_ylim(y_lo, y_hi)
    ax.xaxis.set_major_locator(MultipleLocator(x_step))
    ax.yaxis.set_major_locator(MultipleLocator(y_step))
```

- Major ticks: explicit `MultipleLocator`, at most 8 major intervals.
- If the user asks for 5% margins, call `ax.margins(x=0.05, y=0.05, tight=False)` after
  setting locators and before `origin_axes(ax)`; `tight=True` (the Matplotlib default)
  does not round to major ticks.
- Do not call `margins()` after an explicit `set_xlim`/`set_ylim`; autoscale is off then.

## Frame mode

```python
if frame_mode == "closed":
    origin_axes(ax, box=True, opposite_ticks=False)
elif frame_mode == "open":
    origin_axes(ax, box=False)
elif frame_mode == "all_axes":
    origin_axes(ax, box=True, opposite_ticks=True)
```

Vertical log axes are fine; for `origin_twinx(..., log=True)`, use the helper rather than
manual tick configuration.

## Line / scatter markers

For `ax.plot`:

```python
ms = 7.5
mew = 0.8
if marker in ("^", "v", "D"):
    ms += 1.2
kw = symbol_style(symbol_kind, color, ms=ms, mew=mew)
ax.plot(x, y, color=color, lw=1.2, marker=marker, markevery=8, label=label, **kw)
```

For `ax.scatter` (`s` is area in pt^2, so always `s = ms ** 2`):

```python
if symbol_kind == "solid":
    kw = dict(c=color, edgecolors="face", linewidths=mew)
elif symbol_kind == "hollow":
    kw = dict(facecolors="none", edgecolors=color, linewidths=max(mew, 1.1))
elif symbol_kind == "blackedge":
    kw = dict(c=color, edgecolors="black", linewidths=mew)
elif symbol_kind == "halo":
    kw = dict(c=color, edgecolors="white", linewidths=1.0)
elif symbol_kind == "lightfill":
    rgb = np.asarray(mpl.colors.to_rgb(color))
    light = tuple(rgb + (1 - rgb) * 0.6)
    kw = dict(c=light, edgecolors=color, linewidths=1.0)
else:  # half is not supported by scatter; use plot(linestyle="none")
    raise ValueError("half markers are only supported via ax.plot")
ax.scatter(x, y, s=ms ** 2, marker="o", zorder=3, label=label, **kw)
```

For `gap_mode="gap"`, use `line_with_symbol_gap` after final limits and layout are set:

```python
line, markers = line_with_symbol_gap(
    ax, x, y, color=color, marker="o", ms=ms, gap_pct=20.0, lw=1.2
)
markers.set_label(label)
```

The helper currently draws solid markers; if the user selected another symbol style with
`gap`, either use `gap` with solid markers and say so, or fall back to a continuous line with
the requested style. Do not silently drop the symbol style.

## Plot-type defaults

### Line (`line`)

- Demo data: 81 x points on `[0, 10]`; 3 smooth series; `markevery` around 8.
- Labels: `Time (s)` / `Response (a.u.)` unless overridden.
- Legend: frameless, `loc="upper left"` or `"upper right"`, keep inside axes.

### Scatter + fit (`scatter`)

- Demo: 24 x points on `[2, 20]`, linear trend with small noise, seed 7.
- Draw scatter (`zorder=3`), fit line (`lw=1.2`), and white-box parameter text:
  `Intercept`, `Slope`, `Pearson's r`, `Adj. R-Square`.
- Labels: `Concentration (mmol/L)` / `Response (a.u.)`.

### Grouped bar (`bar`)

- Demo: categories `A`–`D`, 2 series with y error bars.
- Bars: solid fill, black edge `0.8pt`; error bars black, `capsize=3`, `elinewidth=1.0`,
  `capthick=1.0`.
- Call `origin_axes(ax)` then `origin_category_axis(ax)` to remove x minor ticks.
- Use `ax.set_xticks(idx, categories)` and `ax.set_xlim(-0.6, len(categories) - 0.4)`.

### Histogram + normal fit (`histogram`)

- Demo: 1000 normal samples, seed 7; 18 bins, `density=True`.
- White bars with black edge `0.8pt`; normal curve in the second cycle colour.
- Add a compact stats text (`N`, `Mean`, `SD`) inside the panel.
- Labels: `Measured value (mm)` / `Probability density`; do not use category axis.

### Composite (`composite`)

- Default 2×2: (a) scatter + fit + table, (b) grouped bar, (c) histogram + normal,
  (d) dual Y with `origin_twinx(..., color=COLORS[1], log=True)`.
- Use `fig, axes = plt.subplots(2, 2, figsize=(10.4, 7.8))`, then `compact_layout(fig)`.
- Never use `ax.set_title` as a panel title. Call
  `label_panels(fig, axes, style="nature", loc="outer")` unless `panel_labels == "none"`.
- For 1×2 / 2×1 use the same two-panel recipes with `figsize=(9.4, 3.8)` or `(5.2, 7.0)`.
- For 3+4, follow `examples/fig_g_composite_panels.py` with `subgridspec` and
  `compact_layout(fig)`; pass only main panel axes to `label_panels`.

## Data loading

Dependencies are only `matplotlib` and `numpy`; prefer standard library `csv`/`json`.

- CSV/TSV: detect delimiter (`,` / `\t`), read the header if present; first column is x
  (or category labels for bar), remaining numeric columns are y series. If no header,
  name series `Series 1`, `Series 2`, ...
- JSON: accept arrays of records (`[{"x": 1, "y": 2}, ...]`) or a dict of arrays
  (`{"x": [...], "y": [...]}` or `{"x": [...], "A": [...], "B": [...]}`).
- Inline data: parse CSV/TSV text with headers or JSON. If parsing fails, show the error
  and ask using the host's question mechanism; never invent data.
- `legend_labels` provided by the user overrides file columns; keep the order aligned with
  the series.

## Chinese labels and fonts

- Call `use_chinese(single_font=False)` for `language == "zh"`; use
  `single_font=True` for `zh_single`.
- Avoid a single string containing both Chinese text and `$...$`; use Unicode superscripts
  (for example `m⁻¹`) or split into separate `Text` artists.
- Panel labels stay sans-serif bold (`fontfamily="sans-serif"` is the helper default).

## Export and verification

```python
if EXPORT in ("both", "png"):
    fig.savefig(OUTPUT_DIR / f"{FILE_STEM}.png", dpi=300, bbox_inches="tight")
if EXPORT in ("both", "pdf"):
    fig.savefig(OUTPUT_DIR / f"{FILE_STEM}.pdf", bbox_inches="tight")
plt.close(fig)
print(OUTPUT_DIR / f"{FILE_STEM}.png")
```

After running the script, open the PNG with the host's image viewer/read tool and check:

- top/right only frame lines (no ticks/labels);
- left/bottom inward major `6pt` + minor `3pt` ticks;
- no grid, no clipped labels/legend/panel letters;
- symbols match the selected style, markers are above lines/error bars;
- Chinese text has no missing-glyph boxes, negative sign displays correctly;
- PNG is 300 dpi and PDF embeds TrueType (`pdf.fonttype=42`).

`compact_layout(fig)` is already called before `line_with_symbol_gap` in composite patterns;
if figure size or axis limits change after a gap call, call the gap helper again.
