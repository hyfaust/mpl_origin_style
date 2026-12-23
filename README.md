# Origin Classic Style for Matplotlib

把 OriginLab 经典论文图风格复刻到 Matplotlib 的轻量样式项目，包含：

- **`origin.mplstyle`**：声明式 rcParams，一行加载全局样式
- **`origin_style.py`**：可复用 Python 辅助函数
  - 坐标轴/框线模式：`origin_axes`、`origin_category_axis`、`origin_twinx`、`origin_colorbar`
  - 实心/空心/黑边/白边/半填充/浅填充符号：`symbol_style`
  - Origin 的 Gap to Symbol：`line_with_symbol_gap`
  - 组合图面板编号与布局：`label_panels`、`inner_label`、`compact_layout`
  - 配色循环：`apply_origin_style(palette=...)`、`use_palette()`，内置 `classic` / `colorblind` / `tableau` / `tab10`
  - 中文字体：`use_chinese`、`cn_tick_font`
- **`prompts/origin_plot_prompt.md`**：面向 AI 的长版/短版提示词与一句话开关
- **`prompts/example_prompts.md`**：对应图 A/C/E/G/H 的完整可复制绘图提示词示例
- **`prompts/glossary.md`**：绘图术语表，解释图形元素、参数名与对 AI 的调整用语
- **`skills/mplstyle-plot/`**：可独立迁移的通用 Agent Skill，已打包运行所需的 `origin_style.py`、`origin.mplstyle`、`palettes/`、`examples/` 与 `references/`
- **`examples/` + `figures/`**：十一张示例图及其可运行源码（PNG + PDF），含四种配色方案示例图

核心原则：

1. **左/下是真坐标轴**（带朝内主/次刻度），**上/右是纯框线**（默认不画刻度）。
2. **默认使用彩色实心符号**（填充 = 边 = 线色），空心/黑边/白边等按需切换。
3. **默认组图样式**：不写子图题，只用左上角面板编号，并用 `compact_layout()` 收紧上下行间距；
   旧的“子图题当编号”方案仅作为可选样式保留（`label_panels(..., loc='title')`）。

## 核心特征

| 元素 | 表现 |
|---|---|
| 左 / 下轴线 | `1.0pt` 黑色轴线，刻度朝内，主刻度 `6pt`，次刻度 `3pt`，标签只在左/下 |
| 上 / 右边框 | 与轴线同宽同色的框线，默认**无刻度、无标签** |
| 字体 | 西文/数字 Times 系，中文宋体（SimSun）回退，公式 STIX |
| 字号 | 正文 `11.5pt`，轴标题 `12.5pt`，刻度 `11pt`，图例 `11pt` |
| 线条与符号 | 细实线 `1.2pt`；默认彩色实心符号 `mfc='auto'`、`mec='auto'`、`mew=0.8`、`ms=7.5`；`symbol_style()` 可切换 6 种外观 |
| 符号断线 | `line_with_symbol_gap()` 复刻 Origin 的 Gap to Symbol（线在符号周围断开） |
| 配色 | 默认 Origin 经典 10 色；`colorblind`、`tableau`、`tab10` 为可选内置循环，切换只改 `axes.prop_cycle` |
| 图例 | 无边框，贴角落，`handlelength=2.4` |
| 面板编号 | 默认组图：`label_panels()` 写左上角外侧粗体无衬线 `a, b, c…` + `compact_layout()` 紧凑行距；`inner_label()` 写面板内 `i, ii, iii`；子图题式编号为可选项 |
| 画布与导出 | 无网格、白底；PNG `300dpi` + PDF（TrueType 嵌入，文字可选） |

## 目录结构

```text
mpl_origin_style/
├── origin.mplstyle              # 声明式 Matplotlib 样式
├── palettes/                    # 可选配色循环（仅 axes.prop_cycle）
│   ├── classic.mplstyle         # Origin 经典（默认）
│   ├── colorblind.mplstyle      # 色觉友好 6 色
│   ├── tableau.mplstyle         # 色觉友好 10 色
│   └── tab10.mplstyle           # Matplotlib tab10（可选，非默认）
├── origin_style.py              # 可复用辅助函数与常量
├── requirements.txt
├── README.md
├── prompts/
│   ├── origin_plot_prompt.md    # AI 提示词模板
│   ├── example_prompts.md       # 对应图 A/C/E/G/H 的完整提示词示例
│   └── glossary.md              # 绘图术语表与调整用语速查
├── skills/mplstyle-plot/        # 可独立迁移的通用交互式绘图 Skill
│   ├── SKILL.md                 # 工作流、参数默认值与相对路径约定
│   ├── origin_style.py          # 随 skill 打包的辅助函数
│   ├── origin.mplstyle          # 随 skill 打包的基础样式
│   ├── palettes/                # 随 skill 打包的可选配色循环
│   ├── examples/                # 随 skill 打包的参考脚本
│   ├── references/
│   │   ├── parameter-form.md    # 参数定义、默认值与通用提问/文本回退
│   │   ├── recipes.md           # 数据加载与各图型代码配方
│   │   └── glossary.md          # 术语与调整用语速查
│   └── requirements.txt
├── examples/
│   ├── fig_a_line.py            # 单轴折线图
│   ├── fig_b_box_modes.py       # 三种框线模式对比
│   ├── fig_c_multipanel.py      # 2x2 多面板（带 a-d 面板编号）
│   ├── fig_d_chinese.py         # 中文标签图
│   ├── fig_e_symbol_styles.py   # 六种符号外观对比
│   ├── fig_f_symbol_gap.py      # 默认连线 vs Origin 符号断线
│   ├── fig_g_composite_panels.py# 3+4 不规则组合图（a-g 面板编号）
│   └── fig_h_palettes.py        # 四种内置配色方案示例（输出 4 张图）
├── scripts/
│   ├── generate_examples.py     # 一键重新渲染全部示例
│   └── sync_skill_bundle.py     # 同步根目录运行文件到 skills/mplstyle-plot/
└── figures/
    ├── fig_a_line.{png,pdf}
    ├── fig_b_box_modes.{png,pdf}
    ├── fig_c_multipanel.{png,pdf}
    ├── fig_d_chinese.{png,pdf}
    ├── fig_e_symbol_styles.{png,pdf}
    ├── fig_f_symbol_gap.{png,pdf}
    ├── fig_g_composite_panels.{png,pdf}
    ├── fig_h_palette_classic.{png,pdf}
    ├── fig_h_palette_colorblind.{png,pdf}
    ├── fig_h_palette_tableau.{png,pdf}
    └── fig_h_palette_tab10.{png,pdf}
```

## 安装与字体

```bash
pip install -r requirements.txt
```

依赖只有 `matplotlib>=3.6` 与 `numpy>=1.23`。`matplotlib>=3.6` 是字体逐字形回退
（`font.family` 列表）所必需的版本。

推荐字体：

- Windows：`Times New Roman` + `SimSun 宋体`（通常已预装）
- macOS：`Times New Roman` + `Songti SC` / `STSong`
- Linux：安装 `Liberation Serif`（Times 替代）与 `Noto Serif CJK SC`（宋体替代）等

检查本机字体是否可用：

```python
from matplotlib import font_manager

installed = {f.name for f in font_manager.fontManager.ttflist}
for name in ["Times New Roman", "SimSun", "Songti SC", "STSong",
             "Liberation Serif", "Noto Serif CJK SC", "STIXGeneral"]:
    print(f"{name}: {name in installed}")
```

## 快速开始

### 1. 项目内 Python 调用（推荐）

```python
import matplotlib.pyplot as plt
from origin_style import ORIGIN_COLORS, apply_origin_style, origin_axes, symbol_style

apply_origin_style()  # 加载同目录下的 origin.mplstyle

fig, ax = plt.subplots(figsize=(5.2, 3.9))
ax.plot(
    [0, 1, 2, 3],
    [0, 1, 4, 9],
    color=ORIGIN_COLORS[0],
    lw=1.2,
    marker="o",       # 默认彩色实心符号：填充 = 边 = 线色
    label="Sample A",
)
ax.set_xlabel("Time (s)")
ax.set_ylabel("Signal (a.u.)")
ax.set_xlim(0, 3)
ax.set_ylim(0, 10)

origin_axes(ax)            # 封闭框：上/右只画框线，不画刻度
# origin_axes(ax, box=False)                # 开放框：只保留左/下轴线
# origin_axes(ax, box=True, opposite_ticks=True)  # 四边刻度（All Axes On）

ax.legend(loc="upper left")
fig.savefig("demo.png")    # 300 dpi, tight bbox
fig.savefig("demo.pdf")    # pdf.fonttype=42
plt.close(fig)
```

需要其他符号外观时：

```python
# hollow / solid / blackedge / halo / lightfill / half
kw = symbol_style("blackedge", color=ORIGIN_COLORS[2], ms=8)
ax.plot(x, y, "-o", color=ORIGIN_COLORS[2], **kw)
```

`apply_origin_style()` 是显式调用，`import origin_style` 不会隐式污染 rcParams。

### 2. 切换内置配色循环

默认仍是 Origin 经典配色。切换时只覆盖 `axes.prop_cycle`，不会改动字体、轴线、刻度、
符号或导出设置：

```python
from origin_style import apply_origin_style, use_palette

apply_origin_style(palette="colorblind")   # classic / colorblind / tableau / tab10

# 已经加载样式后也可随时切换：
use_palette("tableau")
use_palette("classic")                     # 恢复默认
```

不要用 `plt.style.use("seaborn-v0_8-colorblind")` 覆盖已加载的 Origin 样式；它会把字体、
网格、坐标轴等其它 rcParams 一起改掉。内置调色板定义在 `palettes/*.mplstyle` 中，
每个文件只包含 `axes.prop_cycle`。

### 3. 直接加载 `.mplstyle`

```python
import matplotlib.pyplot as plt

plt.style.use("origin.mplstyle")   # 或绝对路径 / pathlib.Path
```

若想使用 `plt.style.use("origin")` 这一行写法，可把 `origin.mplstyle` 复制到
Matplotlib 的样式目录：

```python
import shutil
from pathlib import Path
import matplotlib

dst = Path(matplotlib.get_configdir()) / "stylelib" / "origin.mplstyle"
dst.parent.mkdir(parents=True, exist_ok=True)
shutil.copy("origin.mplstyle", dst)

# 之后任意脚本：
# plt.style.use("origin")
```

> 只加载 `origin.mplstyle` 时，默认框线已经是“上/右可见但无刻度”，符号已经是实心彩色。
> 但**次刻度需要 `origin_axes(ax)` 来安装 `AutoMinorLocator`**；如果只需要基础样式也可以手动
> `ax.xaxis.set_minor_locator(AutoMinorLocator(2))`。

## 轴线与框线规则

Origin 的 **Opposite Lines** 主题是“顶/右只显示框线、不带刻度”，本项目默认复刻该行为。
在 Origin 中框线的粗细/颜色跟随轴线，因此这里统一为 `1.0pt` 黑色。

| 调用 | 左/下 | 上/右 | 适用场景 |
|---|---|---|---|
| `origin_axes(ax)`（默认 `box=True`） | 真轴 + 朝内刻度 + 数字标签 | 纯框线，无刻度无标签 | 论文正图、多面板统一外观 |
| `origin_axes(ax, box=False)` | 真轴 + 朝内刻度 + 数字标签 | 隐藏 | 开放坐标、汇报示意图、曲线顶到边界显得拥挤时 |
| `origin_axes(ax, box=True, opposite_ticks=True)` | 真轴 + 朝内刻度 + 数字标签 | 框线 + 朝内刻度（仍无标签） | All Axes On、相图/地图等需要四边读数的图 |
| `origin_twinx(ax, color, log)` | 左轴保持真轴 | **右轴升级为染色真轴**，顶边仍为黑色框线 | 双 Y 轴（唯一的“右侧带刻度”合法例外） |

## 符号与线条

### 默认：彩色实心符号

Origin 的符号由形状 + Edge Color + Fill Color 组成；现代 Origin 默认填充与边都跟随线色。
`origin.mplstyle` 现在默认：

```text
lines.linewidth: 1.2
lines.markersize: 7.5
lines.markerfacecolor: auto      # 跟随线色 -> 彩色实心
lines.markeredgecolor: auto      # 边色也跟随线色
lines.markeredgewidth: 0.8
scatter.edgecolors: face         # scatter 默认边=填充
```

因此 `ax.plot(..., color=C, marker="o")` 直接得到彩色实心符号。
**需要空心符号时**才显式用 `symbol_style("hollow", ...)` 或 `mfc="none"`。

### `symbol_style()` 的六种外观

| `kind` | 填充 / 边 | 适用场景 |
|---|---|---|
| `solid`（默认） | 填充 = 边 = 线色 | 现代 Origin 默认观感 |
| `hollow` | 填充透明，边 = 线色，`mew >= 1.1` | 经典风格、数据极密、曲线交叉多 |
| `blackedge` | 彩填 + 黑边 | 黑白打印、需要高对比 |
| `halo` | 彩填 + 白边 `1.0pt` | 散点上千个、需要把点从线/背景中分离 |
| `half` | 左半填充（`fillstyle='left'`） | 两组对照，区分系列 |
| `lightfill` | 颜色的浅色版填充 + 原色边 | 与 Origin 2025b 浅填柱状逻辑协调 |

```python
from origin_style import symbol_style

for kind in ["solid", "hollow", "blackedge", "halo", "half", "lightfill"]:
    ax.plot(x, y, "-o", color="#0000FF", **symbol_style(kind, "#0000FF", ms=8))

# 三角/菱形视觉重量偏小，可把 ms 加 1-1.5pt
ax.plot(x, y, "-^", color="#FF0000", **symbol_style("solid", "#FF0000", ms=8.5))
```

### 四个容易露馅的细节

1. **`plot` 的 `ms` 是直径，`scatter` 的 `s` 是面积**

   ```python
   ms = 7.5
   ax.scatter(x, y, s=ms**2, c=color, edgecolors="face", linewidths=0.8)
   ```

   `scatter(s=ms)` 只有直径 `sqrt(ms)`，肉眼几乎看不见。

2. **Origin 的描边宽度是“符号半直径的百分比”**

   Origin 的 Symbol Border Width 默认按符号半直径百分比给出；matplotlib 的 `mew` 是绝对磅。
   换算式：`mew = ms / 2 * pct / 100`。例如 `ms=8`、Origin `20%` → `mew=0.8`。
   改 `ms` 时同步改 `mew`。

3. **实心符号会遮挡误差棒、网格和下方曲线**

   让符号的 `zorder` 高于线和误差棒（例如误差棒 `zorder=2`、符号 `zorder=3`），
   或先画误差棒再画符号。`line_with_symbol_gap()` 默认线 `zorder=3`、符号 `zorder=4`。

4. **全局 rc 同时影响图例**

   改变 `lines.markerfacecolor` 会让图例符号同步变化。若只想调图例符号大小，用
   `legend.markerscale`、`legend.numpoints=1`、`legend.scatterpoints=1`。

补充：`alpha=0.5` 会同时作用于边和填充；只想要填充半透明、边保持实色，请给
`mfc=(r, g, b, 0.4)` 这样的 RGBA 元组，`mec` 仍用实色。

### Gap to Symbol：线与符号留缝

Origin 的线在符号周围断开（Gap 按符号直径/大小百分比设定），matplotlib 默认线从符号底下穿过。
`line_with_symbol_gap()` 在屏幕空间计算曲线到符号中心的距离，并用掩码截断曲线：

```python
from origin_style import line_with_symbol_gap

# 先设置最终 xlim / ylim，并完成影响布局的操作
ax.set_xlim(0, 10)
ax.set_ylim(1.5, 4.2)
origin_axes(ax)

line_with_symbol_gap(
    ax, x, y, color="#0000FF", marker="o", ms=7.5, lw=1.2
)  # gap 默认 = ms * 20% = 1.5pt
```

要求与注意：

- `x` 必须严格单调递增（内部使用 `np.interp`）。
- **先设好 `xlim/ylim` 再调用**；`figsize`、坐标范围或布局改变后像素距离会变，需要重新调用。
- 默认 `gap = ms * gap_pct / 100`（`gap_pct=20`）；也可显式传 `gap=2.0`（单位 pt）。
- 数据点很多时内部是广播距离矩阵，点数或符号极多时可换用 `scipy.spatial.cKDTree`。

## 面板编号与组合图

### 默认组图样式：无子图题 + 左上角编号 + 紧凑行距

默认组图（Nature/Science 风格）**不写 `ax.set_title(...)` 子图题**：描述性信息放进图注，
面板内只保留必要参数文字，例如：

```python
ax.text(0.97, 0.95, "Current: 100 μA", transform=ax.transAxes,
        ha="right", va="top", fontsize=9)
```

面板编号不是标题，而是独立 `Text` 对象；用 `label_panels()` 锚定每个面板左上角，
以 **offset points** 偏移，保证不同宽度/高度的面板字母位置一致；再用 `compact_layout(fig)`
把上下行间距收紧到只够容纳外侧编号：

```python
from origin_style import compact_layout, label_panels, inner_label

fig, axs = plt.subplots(2, 3, figsize=(9.8, 5.4))
compact_layout(fig)   # 默认 w_pad=0.08, h_pad=0.14, wspace=0.03, hspace=0.03

# ...完成绘图，不调用 set_title...

label_panels(fig, axs, style="nature", loc="outer")  # a b c d e f
fig.savefig("fig.pdf", bbox_inches="tight")           # 防止外侧字母被裁切
```

`compact_layout(fig)` 把图切到 constrained layout 并设置紧凑间距：

| 参数 | 默认值 | 含义 |
|---|---|---|
| `w_pad` | `0.08` in | 左右面板包围盒间距 |
| `h_pad` | `0.14` in | 上下面板包围盒间距，刚好容纳外侧编号 |
| `wspace` | `0.03` | 额外水平间距（平均面板宽度的比例） |
| `hspace` | `0.03` | 额外垂直间距（平均面板高度的比例） |

需要更松或更紧时直接覆盖，例如 `compact_layout(fig, h_pad=0.18)`。

> **可选旧方案：子图题式编号**。只有在明确要求“用子图题当编号”时才使用
> `label_panels(fig, axs, style="nature", loc="title")` 或手动 `ax.set_title(...)`。
> 该方案由布局引擎为标题留白，不需要额外的外侧行距，但**不是默认组图样式**。

### `style` 编号格式

| `style` | 输出 | 常见期刊 |
|---|---|---|
| `nature`（默认） | `a` | Nature 系列（粗体小写） |
| `science` | `A` | Science 系列（粗体大写） |
| `paren` | `(a)` | Elsevier / ACS |
| `paren-upper` | `(A)` | 括号大写 |
| `dot` | `a.` | 带点编号 |

### `loc` 位置预设

| `loc` | 行为 | 说明 |
|---|---|---|
| `outer`（默认） | 锚点 `(0, 1)`，偏移 `dx=-30pt, dy=4pt`，`ha='left', va='bottom'` | 面板左上角外侧，字母在 y 轴标签之外的顶部区域 |
| `corner` | 偏移 `dx=-6pt, dy=4pt` | 紧贴左上角外沿 |
| `inner` | 偏移 `dx=6pt, dy=-6pt`，`va='top'` | 面板内部左上角 |
| `title`（可选） | `ax.set_title(..., loc='left', pad=6)` | 子图题式编号的旧方案，仅在明确要求时使用；布局引擎会为标题留白 |

`dx`/`dy` 可显式覆盖预设（单位 pt）。面板内子图编号用 `inner_label(ax, "iii")`
（斜体粗体，默认位于 `(0.03, 0.97)`）。

### 不规则组合图骨架

```python
from origin_style import compact_layout, label_panels

fig = plt.figure(figsize=(11.8, 6.4))
compact_layout(fig)   # 默认组图：紧凑行距 + 无子图题 + 左上角编号

gs = fig.add_gridspec(2, 1, height_ratios=[1.0, 1.15])
gtop = gs[0].subgridspec(1, 3, width_ratios=[1.0, 1.15, 1.20])
gbot = gs[1].subgridspec(1, 4, width_ratios=[1.25, 1.0, 1.0, 1.0])
axs = [fig.add_subplot(gtop[0, i]) for i in range(3)] + [
    fig.add_subplot(gbot[0, i]) for i in range(4)
]

# ...绘制 a-g 面板...

label_panels(fig, axs, style="nature", loc="outer")
fig.savefig("composite.png")
fig.savefig("composite.pdf")
```

组合图注意：

- **默认选择**：无子图题 + `label_panels(..., loc="outer")` + `compact_layout(fig)`。
  默认行距已经调紧；只有在本机字体或自定义编号尺寸更大导致拥挤时，才需要增大 `h_pad`。
- `constrained_layout` / `tight_layout` 不会为 `ax.text` 这类自由文本留白；
  导出保持 `bbox_inches="tight"`（本样式已默认）。
- 子图题式编号（`loc="title"` 或手动 `set_title`）只是**可选样式**，不要默认启用。
- 双 Y 轴或带 colorbar 的面板：`label_panels` 传入**主 Axes**，不要传 `fig.axes`
  （里面混有 colorbar、inset、twin Axes）。`subplot_mosaic` 的 dict 按名字取主面板。
- 面板编号惯例用无衬线粗体（`fontfamily='sans-serif'`），即使正文是 Times/宋体。
- 不要在导出位图上后期贴字：用 `label_panels` 直接写进 PDF/SVG，配合 `pdf.fonttype=42`，
  字母仍是可编辑、可检索的文本。

## `origin.mplstyle` 参数说明

| 分组 | 关键设置 | 作用 |
|---|---|---|
| 字体 | `font.family`、`mathtext.fontset`、`axes.unicode_minus` | Times + 宋体回退；公式 STIX；负号用 ASCII 连字符 |
| 字号 | `font.size`、`axes.labelsize`、`*tick.labelsize`、`legend.fontsize` | Times 同磅值显小，已整体上调 0.5–1pt |
| 轴线/框线 | `axes.linewidth`、`axes.edgecolor`、`axes.spines.*`、`axes.grid` | 1.0pt 黑框；无网格；上/右 spine 可见 |
| 留白 | `axes.xmargin`、`axes.ymargin`、`axes.autolimit_mode` | 边距为 0；自动限值取整 |
| 刻度 | `xtick.direction`、`xtick.top`、`ytick.right`、`xtick.major/minor.size/width` | 朝内；上/右默认不画刻度；主 6pt / 次 3pt |
| 线条与符号 | `lines.linewidth`、`lines.markersize`、`lines.markerfacecolor`、`lines.markeredgecolor`、`lines.markeredgewidth`、`scatter.edgecolors`、`errorbar.capsize` | 1.2pt 细线；默认彩色实心符号 `ms=7.5`、`mew=0.8`；误差棒 cap 3 |
| 图例 | `legend.frameon`、`legend.handlelength`、`legend.labelspacing`、`legend.borderaxespad` | 无边框、紧凑、贴角落 |
| 画布/导出 | `figure.dpi`、`savefig.dpi`、`savefig.bbox`、`savefig.pad_inches`、`pdf.fonttype`、`ps.fonttype` | 300dpi、tight 裁切、TrueType 嵌入 |
| 颜色循环 | `axes.prop_cycle` | 默认 Origin 经典 10 色；`palettes/*.mplstyle` 提供 `colorblind` / `tableau` / `tab10` 可选循环 |

> `origin.mplstyle` 中 `axes.prop_cycle` 的十六进制颜色省略了前导 `#`
> （写成 `'000000'` 而不是 `'#000000'`），因为 `#` 在 mplstyle 文件中会开启注释。
> Python 代码里使用 `ORIGIN_COLORS` 时仍带 `#`。

## `origin_style.py` API

### `apply_origin_style(style_file=None, palette=None)`

加载内置 `origin.mplstyle`（或指定的 `.mplstyle` 路径）到全局 rcParams。
`palette` 可选，在基础样式之后叠加对应的配色循环；省略时保留 `style_file` 自带的颜色循环
（内置 `origin.mplstyle` 默认是 `classic`）。

```python
apply_origin_style()
apply_origin_style("my_origin_variant.mplstyle")
apply_origin_style(palette="colorblind")
```

### `use_palette(name='classic')`

只切换 `axes.prop_cycle`，不改其它 rcParams；可在 `apply_origin_style()` 之后随时调用。
调色板文件在 `palettes/<name>.mplstyle`，每个文件仅包含 `axes.prop_cycle`。

| 名称 | 来源 | 色数 | 说明 |
|---|---|---|---|
| `classic`（默认） | Origin 经典 | 10 | 黑、红、蓝、绿、紫、橙、青、藏青、橄榄、栗色 |
| `colorblind` | `seaborn-v0_8-colorblind` | 6 | 色觉友好 |
| `tableau` | `tableau-colorblind10` | 10 | 色觉友好，色阶更多 |
| `tab10` | Matplotlib `tab10` | 10 | 通用备选；非 Origin 默认，仅明确需要时使用 |

支持别名：`origin` / `origin-classic` → `classic`，`seaborn-v0_8-colorblind` →
`colorblind`，`tableau-colorblind10` → `tableau`。

```python
from origin_style import apply_origin_style, use_palette

apply_origin_style(palette="colorblind")
use_palette("tableau")
use_palette("classic")
```

> `symbol_style(..., color=...)` 与 `origin_twinx(..., color=...)` 的默认颜色是固定的，
> 切换配色循环后仍需显式传入对应颜色；`ax.plot(...)` 未指定颜色时会自动跟随
> `axes.prop_cycle`，并且 `lines.markerfacecolor/edgecolor: auto` 会让符号同步跟随线色。

### `origin_axes(ax, nminor=2, box=True, opposite_ticks=False)`

对已有 `Axes` 应用轴线/框线契约，并返回 `ax`。

- `nminor=2`：线性轴使用 `AutoMinorLocator(2)`，即每两个主刻度之间插入 1 条次刻度；
  如果轴已经是对数刻度，则保留其 log 次刻度定位器，不覆盖。
- `box=True`：上/右框线可见、无刻度；`box=False`：隐藏上/右，只留左/下。
- `opposite_ticks=True`：上/右显示朝内刻度（`All Axes On`），但标签仍只在左/下。
- 同时把轴线/框线线宽同步为 `axes.linewidth`、颜色同步为 `axes.edgecolor`，并确保网格关闭。

> 先设置主刻度定位器（如 `MultipleLocator`）并设定 `xlim/ylim`，再调用 `origin_axes(ax)`，
> 这样次刻度会基于你的主刻度自动生成。

### `origin_category_axis(ax)`

用于柱状图/箱线图的类别 x 轴：关闭 x 轴次刻度，避免类别间出现无意义的小刻度。
应在 `origin_axes(ax)` 之后调用。

### `origin_twinx(ax, color='#FF0000', log=False)`

创建双 Y 轴并返回 `ax2`：

- 右侧升级为真轴：右侧轴线、刻度、刻度标签、轴标题使用 `color`
- 左/下属于主图，主图的右 spine 会被隐藏以避免与右侧红轴重叠
- 上边保持黑色框线
- `log=True` 时右轴使用对数刻度并配置 log 次刻度
- 刻度朝内，主刻度 6pt / 次刻度 3pt

```python
origin_axes(ax)
ax2 = origin_twinx(ax, color="#FF0000", log=True)
ax2.plot(x, y2, color=ORIGIN_COLORS[1], marker="s")

handles1, labels1 = ax.get_legend_handles_labels()
handles2, labels2 = ax2.get_legend_handles_labels()
ax.legend(handles1 + handles2, labels1 + labels2, loc="lower right")
```

### `origin_colorbar(mappable, fig, ax=None, label='', **kw)`

建立黑框、朝内刻度的色标；其余关键字参数转发给 `fig.colorbar`。

```python
mesh = ax.pcolormesh(X, Y, Z, cmap="viridis")
cb = origin_colorbar(mesh, fig, ax=ax, label="Intensity (a.u.)")
```

### `symbol_style(kind='solid', color='#0000FF', ms=7.5, mew=0.8)`

返回可直接 `**` 解包给 `ax.plot(...)` 的符号关键字参数：`markersize`、`mfc`、`mec`、`mew`（`half` 额外带 `fillstyle='left'`）。
`kind` 取值见上方表格；未知取值抛 `ValueError`。

> `symbol_style` 返回的是 `ax.plot(...)` 的关键字参数。`scatter` 请传
> `s=ms**2`、`edgecolors='face'`（或 `'white'`）、`linewidths=0.6~0.8`。

### `line_with_symbol_gap(ax, x, y, color, marker='o', ms=7.5, gap=None, gap_pct=20.0, lw=1.2, n=3000, zorder=3)`

绘制“线在符号周围断开”的曲线，返回 `(line, markers)` 两个 `Line2D`。
`gap=None` 时按 `ms * gap_pct / 100` 计算；`x` 必须严格递增；需在 `xlim/ylim` 最终确定后调用，
改变 figsize 或坐标范围后重新调用。默认线 `zorder=3`、符号 `zorder=4`。

### `compact_layout(fig, w_pad=0.08, h_pad=0.14, wspace=0.03, hspace=0.03)`

默认组图布局：把图设为 constrained layout 并应用紧凑间距，配合无子图题 +
`label_panels(..., loc='outer')` 使用。返回 `fig`。默认值只给面板外侧编号留必要空间；
可按需覆盖 `h_pad` / `w_pad` / `hspace` / `wspace`。若使用可选的子图题式编号
（`loc='title'`），布局引擎已经为标题留白，不需要额外增大行距。

### `label_panels(fig, axes, labels=None, style='nature', loc='outer', dx=None, dy=None, fontsize=12, fontweight='bold', fontfamily='sans-serif', color='black')`

为每个面板加编号，返回 `Text` 列表。

- `axes` 支持 list / tuple / ndarray，也支持 `subplot_mosaic` 的 dict（按值顺序）。
- `labels=None` 自动生成 `a, b, c, ...`；`labels` 中的 `''` 或 `None` 跳过该面板。
- `style` 见上表。
- `loc` 取 `outer` / `corner` / `inner` / `title`；默认 `outer`（左上角外侧编号）。
  `title` 是可选子图题方案（`ax.set_title(..., loc='left')`），仅在明确需要子图题时使用。
- `dx`/`dy` 为 pt 偏移，覆盖 `loc` 预设。
- 其他文本样式参数：`fontsize`、`fontweight`、`fontfamily`、`color`。

### `inner_label(ax, text, x=0.03, y=0.97, fontsize=11, fontstyle='italic', fontweight='bold')`

在面板内部写斜体粗体小编号（`i`、`ii`、`iii`…）。

### `use_chinese(single_font=False)`

设置中英混排字体：

- 默认从候选列表中选择**本机已安装**的字体组成 `font.family` 列表，避免 `findfont` 警告。
- `single_font=True`：强制 `font.family = 'SimSun'`。宋体自带的拉丁字形本身也是衬线体，
  适合逐字形回退不可用的环境。
- 同时设置 `axes.unicode_minus = False` 与 `mathtext.fontset = 'stix'`。

### `cn_tick_font(ax, latin='Times New Roman')`

当混排回退异常时，把 x/y 刻度标签单独设为拉丁字体（如 Times New Roman），
中文轴标题/图例继续走宋体。

### 常量

- `ORIGIN_COLORS = ['#000000', '#FF0000', '#0000FF', '#008000', '#800080',
  '#FF8000', '#008080', '#000080', '#808000', '#800000']`
- `ORIGIN_MARKERS = ['o', 's', '^', 'D', 'v']`
- `PALETTE_NAMES = ('classic', 'colorblind', 'tableau', 'tab10')`

## 示例图

一键重新生成（会覆盖 `figures/` 中同名文件）：

```bash
python scripts/generate_examples.py
```

也可以单独运行某个示例：

```bash
python examples/fig_a_line.py
python examples/fig_b_box_modes.py
python examples/fig_c_multipanel.py
python examples/fig_d_chinese.py
python examples/fig_e_symbol_styles.py
python examples/fig_f_symbol_gap.py
python examples/fig_g_composite_panels.py
python examples/fig_h_palettes.py
```

### 图 A｜单轴折线图

标准形态：左/下真轴 + 朝内主次刻度；上/右干净框线无刻度；Times 系字体；
默认彩色实心符号 ○/□/△；`lambda_max` 标注使用 STIX 数学字体。

![图 A：单轴折线图](figures/fig_a_line.png)

### 图 B｜三种框线模式对比

同一数据对比 `box=False`（开放框）、`box=True`（推荐默认，上/右纯框线）、
`opposite_ticks=True`（四边带刻度）。以后只需说“要 (b) 那种”，AI 就不会理解偏。

![图 B：三种框线模式对比](figures/fig_b_box_modes.png)

### 图 C｜2×2 多面板（a–d 面板编号，紧凑行距）

默认组图样式：无子图题，`compact_layout(fig)` 收紧上下行间距，面板编号由
`label_panels()` 统一写在各面板左上角外侧：

- **(a)** 散点 + 拟合线 + 白底黑框参数表
- **(b)** 分组柱 + 误差棒；类别轴已关闭次刻度，上/右仍是纯框线
- **(c)** 直方图 + 正态拟合曲线 + 统计文字
- **(d)** 双 Y 轴：右侧是红色真轴（对数刻度），上边仍是黑色框线

![图 C：2x2 多面板](figures/fig_c_multipanel.png)

### 图 D｜中文标签版

中文轴标题/图例/注释 + 数字刻度 Times 系衬线 + 实心符号。中文单位写成 Unicode 上标
`W·m⁻¹·K⁻¹`，原因见下方“中文与公式混排”注意事项。

![图 D：中文标签](figures/fig_d_chinese.png)

### 图 E｜六种符号外观

同一组数据对比 `hollow`、`solid`（默认）、`blackedge`、`halo`、`half`、`lightfill`；
每个面板左上角有 `label_panels()` 生成的 a–f 编号，外观名称写在图内；上下行使用
`compact_layout(fig)` 紧凑排布。

![图 E：六种符号外观](figures/fig_e_symbol_styles.png)

### 图 F｜默认连线 vs Origin 符号断线

左：线从实心符号底下穿过；右：`line_with_symbol_gap()` 在符号周围留出 `ms * 20%` 的缝隙。

![图 F：符号断线对比](figures/fig_f_symbol_gap.png)

### 图 G｜3+4 不规则组合图（a–g 面板编号）

- 顶部 3 面板 / 底部 4 面板的 `subgridspec` 布局；`compact_layout(fig)` 默认紧凑行距
- 无子图题；粗体无衬线 `a`–`g` 位于各面板左上角外侧
- (c) 含内嵌插图与图内说明文字 `Current: 100 μA`
- (d) 图像面板含面板内斜体粗体 `i`–`iv`
- (e) 双 Y 轴（红色对数右轴）、(f) 分组柱、(g) 实心散点 + 拟合线

![图 G：3+4 组合图](figures/fig_g_composite_panels.png)

### 图 H｜四种内置配色方案对比

同一组数据分别使用四种内置配色循环渲染，每个配色各一张图：

- **(a)** 6 条带实心符号的折线，展示线色、符号色与图例循环
- **(b)** 当前循环全部颜色的柱状色块，柱内标注对应十六进制色值

四张图由 `examples/fig_h_palettes.py` 一次生成，切换方式见
`apply_origin_style(palette=...)` / `use_palette()`。

#### `classic`（默认，10 色，Origin 经典）

![图 H-1：classic 配色示例](figures/fig_h_palette_classic.png)

#### `colorblind`（6 色，`seaborn-v0_8-colorblind`）

![图 H-2：colorblind 配色示例](figures/fig_h_palette_colorblind.png)

#### `tableau`（10 色，`tableau-colorblind10`）

![图 H-3：tableau 配色示例](figures/fig_h_palette_tableau.png)

#### `tab10`（10 色，Matplotlib `tab10`，可选非默认）

![图 H-4：tab10 配色示例](figures/fig_h_palette_tab10.png)

## 通用交互式 Skill

项目内置可独立迁移的 Agent Skill：`skills/mplstyle-plot/`。它不要求用户手写长提示词，
而是先通过宿主提供的提问/表单能力收集绘图参数（每项提供选项并标注、预选默认值），再生成
并运行独立的 `origin_style` 脚本，最后读取生成的 PNG 检查效果。

**Skill 目录已自包含运行所需文件**：`origin_style.py`、`origin.mplstyle`、
`palettes/`、`examples/`、`references/` 和 `requirements.txt` 都在 `mplstyle-plot/` 内。
迁移时只需要复制整个 `mplstyle-plot/` 目录到目标 AI 工具的 skills 根目录，不需要移动
完整项目目录，也不需要把 `origin_style.py` 复制到用户工作目录。

```text
<skills-root>/mplstyle-plot/
├── SKILL.md
├── origin_style.py
├── origin.mplstyle
├── palettes/
├── examples/
├── references/
└── requirements.txt
```

安装位置示例：

- Claude Code：项目级 `.claude/skills/mplstyle-plot/` 或用户级 `~/.claude/skills/mplstyle-plot/`
- OMP：`.omp/skills/mplstyle-plot/`，或使用 `--skill skills/mplstyle-plot`
- 其它支持 Agent Skills 的工具：按工具文档指定的 skills 根目录放置

触发方式取决于宿主：自动匹配 skill 描述、输入 `/mplstyle-plot` / `/skill:mplstyle-plot`，
或直接说“用 mplstyle-plot 画一张折线图”。Skill 会读取 `references/parameter-form.md`，
优先使用宿主的交互式提问/表单能力；没有结构化表单时使用精简文本选项，不能交互时按默认值
继续。

默认值（直接提交即可）：

- 数据：内置示例数据
- 图型：折线图 + 符号
- 配色：`classic`
- 框线：封闭框（上/右仅框线、无刻度）
- 符号：`solid` 彩色实心；连线：连续连线
- 标签：英文 Times 系列字体
- 面板编号：单图无编号，组合图默认 `nature` 左上角编号
- 输出：当前工作目录 `mplstyle_output/` 下的脚本与 300dpi PNG / PDF

仓库根目录的 `origin_style.py`、`origin.mplstyle`、`palettes/`、`examples/` 与
`prompts/glossary.md` 是源文件；修改后运行 `python scripts/sync_skill_bundle.py`
同步到 `skills/mplstyle-plot/`。

## AI 提示词

完整模板见 [`prompts/origin_plot_prompt.md`](prompts/origin_plot_prompt.md)，包含：

- **长版｜正式出图**：角色、坐标系规则、符号规则、默认组图（无子图题 + 左上角编号 + 紧凑行距）、字体、禁止项、导出与交付格式
- **短版｜日常快速**：一行式风格要求
- **一句话开关**：开放框、四边刻度、实心/空心/黑边/白边/半填充、符号断线、双 Y 轴、类别轴、色标、面板编号风格与位置
- **通用验收清单**

完整填写示例见 [`prompts/example_prompts.md`](prompts/example_prompts.md)：按本项目的
图 A、图 C、图 E、图 G、图 H 分别给出了可直接复制修改的长版提示词。
绘图术语与调整用语速查见 [`prompts/glossary.md`](prompts/glossary.md)。

使用方式：把长版提示词复制给 AI，并填写末尾的“数据 / 图型 / 布局 / 轴范围 / 标注 / 配色循环”，
同时把项目中的 `origin_style.py`、`origin.mplstyle` 与 `palettes/` 提供给 AI 即可。

## 中英文混排与常见问题

### 1. 中文显示为方框 / 缺字形

- 确认 Matplotlib ≥ 3.6，并调用 `apply_origin_style(); use_chinese()`。
- 仍然异常时用 `use_chinese(single_font=True)` 强制 `SimSun`，或用 `cn_tick_font(ax)`
  把刻度标签单独设为 Times。
- Linux 上安装中文字体（如 `fonts-noto-cjk`）后，`use_chinese()` 会自动把已安装的
  `Noto Serif CJK SC` 纳入回退列表。
- 检查 `axes.unicode_minus=False`，避免负号显示为方框。

### 2. 中文和公式不能写在同一个 Text 字符串里

Matplotlib 对**包含 `$...$` 的整个字符串**走 mathtext 排版；mathtext 的默认字体没有中文字形，
因此 `r"热导率 (W·m$^{-1}$·K$^{-1}$)"` 这类写法会让中文缺字形或错位。可选方案：

1. 使用 Unicode 上标，避免 `$`：`"热导率 (W·m⁻¹·K⁻¹)"`（图 D 采用此写法）
2. 把中文和公式拆成两个 `Text`/`ax.text` 对象定位
3. 中文标签只用普通文字，把数学公式放到英文注释/图例中（如图 A 的 `lambda_max`）

### 3. `findfont: Font family '...' not found` 警告

`origin.mplstyle` 的 `font.family` 是候选列表，会按顺序尝试。若本机未安装某个候选，
可以用 `use_chinese()`（它会过滤已安装字体），或直接编辑 `origin.mplstyle` 里的
`font.family` / `font.serif` 列表，只保留本机已有字体。Windows 上
`Times New Roman, SimSun, STSong, STIXGeneral, DejaVu Serif` 通常都能解析。

### 4. `.mplstyle` 中颜色写成 `#000000` 导致加载失败

`.mplstyle` 以 `#` 作为注释起始符，所以 `axes.prop_cycle` 里的十六进制颜色必须写成
`'000000'`（不带 `#`）。Python 代码中则相反，`ORIGIN_COLORS` 正常使用 `'#000000'`。

### 5. 没有次刻度

`origin.mplstyle` 打开了 `xtick.minor.visible` / `ytick.minor.visible`，但次刻度定位器默认是
`NullLocator`。调用 `origin_axes(ax)` 才会安装 `AutoMinorLocator`；类别轴则应在
`origin_axes(ax)` 后调用 `origin_category_axis(ax)` 关闭 x 次刻度。

### 6. 双 Y 轴右侧出现黑色/红色重叠

请通过 `origin_twinx(ax, color=...)` 创建右侧真轴，而不是手动 `ax.twinx()`：该函数会隐藏主图
右 spine、把副轴右 spine 染成对应颜色，并保持顶边为黑色框线。

### 7. PDF 文字不可选中

`origin.mplstyle` 已设置 `pdf.fonttype: 42` 与 `ps.fonttype: 42`（TrueType 嵌入）。
如果你在代码里覆盖为 `3`（Type 3）会失去可选中文字；请保持 42。

### 8. 轴范围有留白或刻度数量过多

rcParams 已将 `axes.xmargin` / `axes.ymargin` 设为 `0`，但示例图仍显式设置 `xlim/ylim`。
注意 `ax.margins(x=0.05, y=0.05)` 默认 `tight=True`，会按数据区间精确加 5% 余量，
**不会**向主刻度取整；若希望加余量后再向主刻度取整，使用
`ax.margins(x=0.05, y=0.05, tight=False)`（此时 `axes.autolimit_mode: round_numbers` 生效）。
显式 `set_xlim` / `set_ylim` 会关闭该轴 autoscale，之后的 `margins()` 不再改变它。
主刻度请用 `MultipleLocator` 显式指定，数量控制在 8 个以内；先设定位器与范围，再调用
`origin_axes(ax)`。

### 9. 符号是空心的 / 图例也变空心

当前默认已是实心：`lines.markerfacecolor: auto`、`lines.markeredgecolor: auto`。
如果图例或线仍为空心，检查是否有旧的 `lines.markerfacecolor: none`、代码里显式的
`mfc='none'`，或在 import 后是否又调用了别的 `plt.style.use(...)` 覆盖 rcParams。
需要单条曲线空心时用 `**symbol_style('hollow', color)`，不要改全局 rc。

### 10. `scatter` 的点太小

`plot(ms=7.5)` 是直径 7.5pt；`scatter(s=7.5)` 是面积 7.5pt²（直径约 2.7pt）。
统一换算 `s = ms**2`，例如 `s=56.25`；并设置 `edgecolors='face'`（样式已默认）。

### 11. 实心符号盖住误差棒 / 描边比例不对

- 误差棒放在 `zorder=2`，符号放在 `zorder=3` 以上；`line_with_symbol_gap` 默认已满足。
- Origin 的 Border Width 是半直径百分比，matplotlib `mew` 是绝对磅：
  `mew = ms / 2 * pct / 100`；放大 `ms` 时同步增大 `mew`。
- `alpha` 同时影响填充和边；只让填充半透明请用 RGBA 的 `mfc=(r, g, b, 0.4)`。

### 12. `line_with_symbol_gap` 的缝隙位置不对

该函数按屏幕像素计算断线范围。必须在最终 `xlim/ylim` 设定后调用；如果之后改动
`figsize`、`set_xlim`/`set_ylim` 或触发会改变轴尺寸的布局，请重新调用。`x` 必须严格递增。

### 13. 面板编号被裁切、压到上一行或上下行间距不合适

- 默认组图用 `compact_layout(fig)`：无子图题 + 外侧左上角编号，默认
  `w_pad=0.08, h_pad=0.14, wspace=0.03, hspace=0.03`，上下行间距已经收紧。
- 导出保持 `bbox_inches='tight'`（样式已默认），防止外侧字母被裁切。
- 若自定义编号字号更大导致拥挤，增大 `compact_layout(fig, h_pad=...)`；若想更紧可减小 `h_pad`。
- 仅当明确需要子图题式编号时，才用 `label_panels(..., loc='title')`；此时布局引擎会为标题留白。
- `label_panels` 只传入主面板 Axes；不要把 colorbar、inset、twin Axes 传进去。
- 外侧编号默认 `dx=-30pt, dy=4pt`，面板密集时可用 `dx`/`dy` 微调或改 `loc='corner'`。

### 14. 切换配色循环时其它样式被一起改掉

不要用 `plt.style.use("seaborn-v0_8-colorblind")` 覆盖已加载的 Origin 样式。使用
`apply_origin_style(palette="colorblind")` 或 `use_palette("colorblind")`；palette 文件只含
`axes.prop_cycle`，不会改动字体、轴线、刻度、符号与导出设置。切换后如使用
`symbol_style` 或 `origin_twinx`，记得显式传入对应颜色，不要依赖它们的固定默认色。

## 验收清单

- [ ] 上/右只有与轴线同宽同色的框线，默认无刻度、无标签
- [ ] 左/下是真坐标轴，主刻度 6pt、次刻度 3pt，全部朝内
- [ ] 刻度标签只在左/下，负号正常
- [ ] 无网格、无背景色、无阴影，数据区无多余留白
- [ ] 左右轴端点取整，主刻度 ≤ 8 个
- [ ] 默认符号为彩色实心（填充 = 边 = 线色）；只有明确要求时才用空心
- [ ] 三角/菱形符号已加大 1–1.5pt；符号 `zorder` 高于线与误差棒
- [ ] `scatter` 使用 `s=ms**2`；需要时使用 `blackedge`/`halo`/`half`/`lightfill`
- [ ] 要求 Gap to Symbol 时使用 `line_with_symbol_gap()`，`gap ≈ ms × 20%`
- [ ] 默认组图没有子图题；面板编号为粗体无衬线 `a, b, c…`，在左上角外侧且未被裁切
- [ ] 默认组图使用 `compact_layout(fig)`，上下行间距紧凑，没有多余空白或编号压行
- [ ] 子图题式编号（`set_title` / `loc='title'`）仅在明确要求时使用
- [ ] 面板内编号 `i, ii, iii` 使用 `inner_label()`；参数文字用 `ax.text(..., transform=ax.transAxes)`
- [ ] 图例无边框、贴角落，不遮挡数据
- [ ] 默认配色循环为 `classic`；如切换，使用 `apply_origin_style(palette=...)` / `use_palette()`，未整体覆盖其它样式
- [ ] 中英文混排正常显示，中文没有方框
- [ ] PNG 为 300dpi，PDF 文字可选中
- [ ] 双 Y 轴时右侧为染色真轴且带刻度，顶边仍为黑框线

## 环境与兼容性

- 测试环境：Windows 10 x64，Python 3.11.9，Matplotlib 3.10.6
- 需要 Python ≥ 3.10 与 Matplotlib ≥ 3.6
- 样式文件中的参数均为标准 rcParams
- 示例脚本通过 `matplotlib.use("Agg")` 无界面渲染，可跨环境运行
