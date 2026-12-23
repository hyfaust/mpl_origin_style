"""Reusable helpers for the Origin-style Matplotlib theme.

Design rules
------------
* Left / bottom sides are true axes: 1.0 pt line, inward major ticks (6 pt),
  inward minor ticks (3 pt), tick labels only on the left / bottom.
* Top / right sides are frame lines only: same width and colour as the axes,
  no ticks and no labels.
* ``origin_axes(ax, box=...)`` switches the frame mode explicitly; the helper
  never adds top/right ticks unless ``opposite_ticks=True`` is requested.
* ``origin_twinx`` is the single supported exception: the right spine becomes
  a real coloured axis (ticks + label), while the top spine stays a black
  frame line.

Typical use
-----------
>>> import matplotlib.pyplot as plt
>>> from origin_style import apply_origin_style, origin_axes
>>> apply_origin_style()
>>> fig, ax = plt.subplots()
>>> ax.plot([0, 1], [0, 1], 'o-')
>>> origin_axes(ax)
"""

from __future__ import annotations

import string
from pathlib import Path

import matplotlib as mpl
import matplotlib.style as mstyle
import numpy as np
from matplotlib import font_manager
from matplotlib.colors import to_rgb
from matplotlib.ticker import AutoMinorLocator, LogLocator, NullFormatter, NullLocator
from matplotlib.transforms import ScaledTranslation

ORIGIN_COLORS = [
    "#000000",
    "#FF0000",
    "#0000FF",
    "#008000",
    "#800080",
    "#FF8000",
    "#008080",
    "#000080",
    "#808000",
    "#800000",
]

ORIGIN_MARKERS = ["o", "s", "^", "D", "v"]

_STYLE_FILE = Path(__file__).with_name("origin.mplstyle")
_PALETTE_DIR = Path(__file__).with_name("palettes")
_PALETTE_FILES = {
    "classic": _PALETTE_DIR / "classic.mplstyle",
    "colorblind": _PALETTE_DIR / "colorblind.mplstyle",
    "tableau": _PALETTE_DIR / "tableau.mplstyle",
    "tab10": _PALETTE_DIR / "tab10.mplstyle",
}
_PALETTE_ALIASES = {
    "origin": "classic",
    "origin-classic": "classic",
    "seaborn-v0_8-colorblind": "colorblind",
    "seaborn-colorblind": "colorblind",
    "tableau-colorblind10": "tableau",
}
PALETTE_NAMES = tuple(_PALETTE_FILES)

_CHINESE_FONT_FALLBACK = [
    "Times New Roman",
    "Tinos",
    "Liberation Serif",
    "STIXGeneral",
    "SimSun",
    "Songti SC",
    "STSong",
    "Noto Serif CJK SC",
    "Source Han Serif SC",
    "DejaVu Serif",
]


def apply_origin_style(
    style_file: str | Path | None = None, palette: str | None = None
) -> None:
    """Load the bundled ``origin.mplstyle`` into Matplotlib rcParams.

    Parameters
    ----------
    style_file:
        Optional path to another ``.mplstyle`` file. Defaults to the
        ``origin.mplstyle`` stored next to this module.
    palette:
        Optional bundled colour cycle applied after the base style. When
        omitted, the colour cycle defined by ``style_file`` is kept
        (``origin.mplstyle`` defaults to ``classic``). See ``PALETTE_NAMES``
        for valid names.

    Notes
    -----
    Palette overlays contain only ``axes.prop_cycle``; fonts, axes, ticks,
    marker styles and export settings from ``origin.mplstyle`` are preserved.
    """
    path = Path(style_file) if style_file is not None else _STYLE_FILE
    mstyle.use(path)
    if palette is not None:
        use_palette(palette)


def use_palette(name: str = "classic") -> None:
    """Switch only the active colour cycle to a bundled palette.

    The palette is loaded from ``palettes/<name>.mplstyle``, which contains
    only ``axes.prop_cycle``; other Origin style settings remain untouched.
    Call this after ``apply_origin_style()`` or pass ``palette=name`` to
    ``apply_origin_style``.

    Parameters
    ----------
    name:
        ``"classic"`` (default Origin 10-colour cycle), ``"colorblind"``
        (seaborn-v0_8-colorblind, 6 colours), ``"tableau"``
        (tableau-colorblind10, 10 colours), or ``"tab10"`` (optional
        Matplotlib cycle, not an Origin-style default).
    """
    key = _PALETTE_ALIASES.get(name, name)
    try:
        path = _PALETTE_FILES[key]
    except KeyError:
        valid = ", ".join(PALETTE_NAMES)
        raise ValueError(
            f"Unknown palette {name!r}; expected one of: {valid}"
        ) from None
    mstyle.use(path)


def use_chinese(single_font: bool = False) -> None:
    """Configure mixed Latin/CJK typography.

    By default Latin text uses the Times family and CJK glyphs fall back to
    SimSun / Songti. Use ``single_font=True`` where per-glyph font fallback is
    unavailable; SimSun also contains serif Latin glyphs.
    """
    if single_font:
        mpl.rcParams["font.family"] = "SimSun"
    else:
        installed = {entry.name for entry in font_manager.fontManager.ttflist}
        available = [name for name in _CHINESE_FONT_FALLBACK if name in installed]
        mpl.rcParams["font.family"] = available or ["DejaVu Serif"]
    mpl.rcParams["axes.unicode_minus"] = False
    mpl.rcParams["mathtext.fontset"] = "stix"


def _sync_frame_style(ax) -> float:
    edge_width = float(mpl.rcParams["axes.linewidth"])
    edge_color = mpl.rcParams["axes.edgecolor"]
    for name in ("left", "bottom"):
        ax.spines[name].set_linewidth(edge_width)
        ax.spines[name].set_color(edge_color)
    for name in ("top", "right"):
        ax.spines[name].set_linewidth(edge_width)
        ax.spines[name].set_color(edge_color)
    return edge_width


def origin_axes(ax, nminor: int = 2, box: bool = True, opposite_ticks: bool = False):
    """Apply the Origin axis/frame contract to an existing Axes.

    Parameters
    ----------
    ax:
        Matplotlib Axes to style.
    nminor:
        Number of subdivisions per major interval for linear axes
        (``AutoMinorLocator(nminor)``). Ignored on logarithmic axes, whose
        existing log minor locator is preserved.
    box:
        ``True`` (default) draws a closed frame: top/right spines visible but
        tick-free. ``False`` leaves only the left/bottom axes.
    opposite_ticks:
        ``True`` enables ticks on the top/right spines ("All Axes On"). Labels
        remain on the left/bottom only. Implies visible top/right spines.

    Returns
    -------
    matplotlib.axes.Axes
        The same Axes, for call chaining.
    """
    if ax.get_xscale() == "linear":
        ax.xaxis.set_minor_locator(AutoMinorLocator(nminor))
    if ax.get_yscale() == "linear":
        ax.yaxis.set_minor_locator(AutoMinorLocator(nminor))

    ax.tick_params(
        which="both",
        direction="in",
        bottom=True,
        left=True,
        top=bool(opposite_ticks),
        right=bool(opposite_ticks),
        labeltop=False,
        labelright=False,
    )
    ax.tick_params(which="major", length=6, width=1.0)
    ax.tick_params(which="minor", length=3, width=0.8)

    _sync_frame_style(ax)
    frame_visible = bool(box or opposite_ticks)
    for name in ("top", "right"):
        ax.spines[name].set_visible(frame_visible)
    ax.grid(False)
    return ax


def origin_category_axis(ax):
    """Disable minor ticks on the category (x) axis of bar / box plots."""
    ax.xaxis.set_minor_locator(NullLocator())
    ax.tick_params(which="minor", axis="x", bottom=False, top=False)
    return ax


def origin_twinx(ax, color: str = "#FF0000", log: bool = False):
    """Create a properly styled secondary y-axis.

    The right spine becomes a true axis (coloured ticks and label); ticks are
    inward and only shown on the right. The top spine remains a black frame
    line. The primary Axes' right spine is hidden so the two do not overlap.

    Parameters
    ----------
    ax:
        Primary Axes.
    color:
        Colour for the right axis line, ticks, tick labels and axis label.
        Use the same colour as the secondary curve.
    log:
        Use a base-10 logarithmic scale on the secondary axis.

    Returns
    -------
    matplotlib.axes.Axes
        The secondary Axes created by ``ax.twinx()``.
    """
    ax2 = ax.twinx()
    if log:
        ax2.set_yscale("log")
        ax2.yaxis.set_minor_locator(
            LogLocator(base=10, subs=np.arange(2, 10) * 0.1, numticks=12)
        )
        ax2.yaxis.set_minor_formatter(NullFormatter())
    else:
        ax2.yaxis.set_minor_locator(AutoMinorLocator(2))

    edge_width = float(mpl.rcParams["axes.linewidth"])
    edge_color = mpl.rcParams["axes.edgecolor"]

    ax.spines["right"].set_visible(False)

    ax2.tick_params(
        which="both",
        axis="y",
        direction="in",
        right=True,
        left=False,
        labelright=True,
        labelleft=False,
        colors=color,
    )
    ax2.tick_params(which="major", length=6, width=1.0)
    ax2.tick_params(which="minor", length=3, width=0.8)

    ax2.spines["right"].set_visible(True)
    ax2.spines["right"].set_color(color)
    ax2.spines["right"].set_linewidth(edge_width)
    ax2.spines["top"].set_visible(True)
    ax2.spines["top"].set_color(edge_color)
    ax2.spines["top"].set_linewidth(edge_width)
    ax2.spines["left"].set_visible(False)
    ax2.spines["bottom"].set_visible(False)

    ax2.yaxis.label.set_color(color)
    ax2.yaxis.label.set_fontsize(mpl.rcParams["axes.labelsize"])
    ax2.tick_params(axis="y", which="both", labelsize=mpl.rcParams["ytick.labelsize"])
    return ax2


def origin_colorbar(mappable, fig, ax=None, label: str = "", **kw):
    """Create a colourbar with a black outline and inward ticks.

    Extra keyword arguments are forwarded to ``fig.colorbar``.
    """
    cb = fig.colorbar(mappable, ax=ax, shrink=0.92, pad=0.03, aspect=18, **kw)
    cb.set_label(label, fontsize=12)
    cb.outline.set_linewidth(1.0)
    cb.ax.tick_params(
        which="both", direction="in", labelsize=10, width=1.0, length=4
    )
    return cb


def cn_tick_font(ax, latin: str = "Times New Roman"):
    """Force Latin fonts on tick labels when CJK fallback misbehaves.

    Useful when a mixed-language figure shows boxes or wrong glyph shapes on
    the numeric tick labels.
    """
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        label.set_fontfamily(latin)
    return ax


def symbol_style(
    kind: str = "solid",
    color: str | tuple = "#0000FF",
    ms: float = 7.5,
    mew: float = 0.8,
) -> dict:
    """Return ``plot()`` keyword arguments for common Origin symbol styles.

    Parameters
    ----------
    kind:
        One of ``"solid"`` (fill = edge = line colour, modern Origin default),
        ``"hollow"`` (classic / dense data), ``"blackedge"`` (colour fill with
        black edge), ``"halo"`` (colour fill with white edge for dense points),
        ``"lightfill"`` (light tint of the colour as fill, colour as edge), or
        ``"half"`` (left-half fill, useful to separate two series).
    color:
        Symbol / line colour.
    ms:
        Marker size in points (diameter for ``plot``; for ``scatter`` use
        ``s = ms**2`` because ``s`` is an area in pt^2).
    mew:
        Marker edge width in points. Origin specifies border width as a
        percentage of the symbol half-diameter; scale with
        ``mew = ms / 2 * pct / 100`` (20% at ms=7.5 gives about 0.8 pt).

    Returns
    -------
    dict
        Keyword arguments suitable for ``ax.plot(..., **symbol_style(...))``.
    """
    if kind == "solid":
        kwargs = dict(mfc=color, mec=color, mew=mew)
    elif kind == "hollow":
        kwargs = dict(mfc="none", mec=color, mew=max(mew, 1.1))
    elif kind == "blackedge":
        kwargs = dict(mfc=color, mec="black", mew=mew)
    elif kind == "halo":
        kwargs = dict(mfc=color, mec="white", mew=1.0)
    elif kind == "lightfill":
        rgb = np.asarray(to_rgb(color), dtype=float)
        light = tuple(float(v) for v in rgb + (1.0 - rgb) * 0.6)
        kwargs = dict(mfc=light, mec=color, mew=1.0)
    elif kind == "half":
        kwargs = dict(mfc=color, mec=color, mew=mew, fillstyle="left")
    else:
        valid = "solid, hollow, blackedge, halo, lightfill, half"
        raise ValueError(f"Unknown symbol style {kind!r}; expected one of: {valid}")
    return dict(markersize=ms, **kwargs)


def line_with_symbol_gap(
    ax,
    x,
    y,
    color,
    marker: str = "o",
    ms: float = 7.5,
    gap: float | None = None,
    gap_pct: float = 20.0,
    lw: float = 1.2,
    n: int = 3000,
    zorder: float = 3,
):
    """Draw a curve whose line is interrupted around symbols.

    Reproduces Origin's "Gap to Symbol": the line is masked wherever it comes
    within ``ms / 2 + gap`` points of a symbol centre. By default
    ``gap = ms * gap_pct / 100`` (20% of the marker size).

    Parameters
    ----------
    ax:
        Target Axes. Set final ``xlim`` / ``ylim`` before calling: the mask is
        computed in screen space, so re-call after changing axis limits or
        figure size.
    x, y:
        Data arrays; ``x`` must be strictly increasing (for interpolation).
    color:
        Line and solid-marker colour.
    marker:
        Marker shape.
    ms:
        Marker size in points.
    gap:
        Explicit gap in points. Defaults to ``ms * gap_pct / 100``.
    gap_pct:
        Gap as a percentage of the marker size when ``gap`` is ``None``.
    lw:
        Line width.
    n:
        Number of densely interpolated curve points used to evaluate the gap.
    zorder:
        Line zorder; symbols are drawn at ``zorder + 1`` so they stay above
        lines and error bars.

    Returns
    -------
    tuple
        ``(line, markers)`` artists created on ``ax``.
    """
    x_arr = np.asarray(x, dtype=float)
    y_arr = np.asarray(y, dtype=float)
    if x_arr.ndim != 1 or y_arr.shape != x_arr.shape:
        raise ValueError("x and y must be 1-D arrays of equal length")
    if x_arr.size < 2 or np.any(np.diff(x_arr) <= 0):
        raise ValueError("x must be strictly increasing for interpolation")

    if gap is None:
        gap = ms * gap_pct / 100.0

    x_dense = np.linspace(x_arr[0], x_arr[-1], n)
    y_dense = np.interp(x_dense, x_arr, y_arr)

    fig = ax.figure
    fig.canvas.draw()
    centers = ax.transData.transform(np.column_stack([x_arr, y_arr]))
    curve = ax.transData.transform(np.column_stack([x_dense, y_dense]))
    distances = np.sqrt(
        ((curve[:, None, :] - centers[None, :, :]) ** 2).sum(axis=-1)
    ).min(axis=1)
    radius_px = (ms / 2.0 + gap) * fig.dpi / 72.0

    (line,) = ax.plot(
        x_dense,
        np.ma.masked_where(distances < radius_px, y_dense),
        "-",
        color=color,
        lw=lw,
        zorder=zorder,
    )
    (markers,) = ax.plot(
        x_arr,
        y_arr,
        marker=marker,
        linestyle="none",
        color=color,
        zorder=zorder + 1,
        **symbol_style("solid", color, ms=ms),
    )
    return line, markers


_PANEL_STYLES = {
    "nature": lambda s: s,
    "science": lambda s: s.upper(),
    "paren": lambda s: f"({s})",
    "paren-upper": lambda s: f"({s.upper()})",
    "dot": lambda s: f"{s}.",
}

_PANEL_PRESETS = {
    # (anchor x, anchor y, dx_pt, dy_pt, ha, va)
    "outer": (0, 1, -30, 4, "left", "bottom"),
    "corner": (0, 1, -6, 4, "left", "bottom"),
    "inner": (0, 1, 6, -6, "left", "top"),
}


def compact_layout(
    fig,
    w_pad: float = 0.08,
    h_pad: float = 0.14,
    wspace: float = 0.03,
    hspace: float = 0.03,
):
    """Apply the default compact constrained layout for title-less composites.

    This pairs with ``label_panels(..., loc='outer')``: panels have no subplot
    titles and only top-left labels, so the row gap only needs to be large
    enough to keep those outside labels clear of the row above.

    The optional title-based numbering (``label_panels(..., loc='title')``)
    already reserves title space in constrained layout and does not require
    the extra row clearance.

    Parameters
    ----------
    fig:
        Figure to configure. The layout engine is set to ``"constrained"``.
    w_pad, h_pad:
        Padding between subplot bounding boxes in inches.
    wspace, hspace:
        Additional spacing as a fraction of the average subplot size.

    Returns
    -------
    matplotlib.figure.Figure
        The same figure, for call chaining.
    """
    fig.set_layout_engine(
        "constrained", w_pad=w_pad, h_pad=h_pad, wspace=wspace, hspace=hspace
    )
    return fig


def label_panels(
    fig,
    axes,
    labels=None,
    style: str = "nature",
    loc: str = "outer",
    dx: float | None = None,
    dy: float | None = None,
    fontsize: float = 12,
    fontweight: str = "bold",
    fontfamily: str = "sans-serif",
    color: str = "black",
):
    """Add panel labels (a, b, c, ...) to a collection of Axes.

    Parameters
    ----------
    fig:
        Figure containing the axes.
    axes:
        A list/tuple/ndarray of Axes, or a dict such as from
        ``subplot_mosaic``. Pass only the main panel axes (exclude colorbar or
        twin axes), and the main axes of a twin-axis panel.
    labels:
        Optional explicit labels; an empty string or ``None`` skips a panel.
        Defaults to lowercase letters a, b, c, ...
    style:
        ``"nature"`` (lowercase), ``"science"`` (uppercase), ``"paren"``
        (``(a)``), ``"paren-upper"`` (``(A)``), or ``"dot"`` (``a.``).
    loc:
        ``"outer"`` (outside the top-left corner, default), ``"corner"``
        (tight outside corner), ``"inner"`` (inside top-left), or ``"title"``
        (left-aligned title, so constrained layout reserves space for it).
    dx, dy:
        Offset in points for non-title locations, overriding the preset.
    fontsize, fontweight, fontfamily, color:
        Text styling. Panel labels conventionally use bold sans-serif even
        when the figure text uses a serif face.

    Returns
    -------
    list
        The created Text artists.
    """
    if isinstance(axes, dict):
        axes_list = list(axes.values())
    elif isinstance(axes, (list, tuple, np.ndarray)):
        axes_list = list(np.ravel(axes))
    else:
        axes_list = [axes]

    if labels is None:
        letters = string.ascii_lowercase
        labels = [
            letters[i] if i < 26 else letters[i // 26 - 1] + letters[i % 26]
            for i in range(len(axes_list))
        ]

    if style not in _PANEL_STYLES:
        raise ValueError(f"Unknown panel style {style!r}")
    fmt = _PANEL_STYLES[style]

    if loc != "title":
        if loc not in _PANEL_PRESETS:
            raise ValueError(f"Unknown panel location {loc!r}")
        ax0, ay0, dx0, dy0, ha, va = _PANEL_PRESETS[loc]
        dx = dx0 if dx is None else dx
        dy = dy0 if dy is None else dy

    texts = []
    for ax, label in zip(axes_list, labels):
        if not label:
            continue
        text = fmt(label)
        if loc == "title":
            artist = ax.set_title(
                text,
                loc="left",
                pad=6,
                fontsize=fontsize,
                fontweight=fontweight,
                family=fontfamily,
                color=color,
            )
        else:
            transform = ax.transAxes + ScaledTranslation(
                dx / 72.0, dy / 72.0, fig.dpi_scale_trans
            )
            artist = ax.text(
                ax0,
                ay0,
                text,
                transform=transform,
                ha=ha,
                va=va,
                fontsize=fontsize,
                fontweight=fontweight,
                family=fontfamily,
                color=color,
                clip_on=False,
                zorder=10,
            )
        texts.append(artist)
    return texts


def inner_label(
    ax,
    text: str,
    x: float = 0.03,
    y: float = 0.97,
    fontsize: float = 11,
    fontstyle: str = "italic",
    fontweight: str = "bold",
):
    """Add an inset roman-numeral label (i, ii, iii, ...) inside a panel."""
    return ax.text(
        x,
        y,
        text,
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=fontsize,
        fontstyle=fontstyle,
        fontweight=fontweight,
    )
