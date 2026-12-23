# Matplotlib / Origin 风格绘图术语表

本术语表帮助使用者理解项目中的图形元素、参数名和 AI 提示词用语。写 prompt 时，不必记住所有参数；
只要能准确描述“想改哪个元素、改成什么效果”，就可以对照本文找到对应的 API 或提示词说法。

相关文件：

- 通用提示词模板：[`origin_plot_prompt.md`](origin_plot_prompt.md)
- 完整示例提示词：[`example_prompts.md`](example_prompts.md)
- 样式与辅助函数：[`../origin.mplstyle`](../origin.mplstyle)、[`../origin_style.py`](../origin_style.py)
- 配色循环目录：[`../palettes/`](../palettes/)

> 术语约定：英文斜体或代码字体（如 `Axes`、`spine`）表示 Matplotlib 里的对象或参数名；
> 中文解释尽量贴近日常绘图习惯。

---

## 1. 画布、面板与布局

### Figure｜画布

整张输出图片，对应 `matplotlib.figure.Figure`。一个 Figure 可以包含一个或多个绘图区域（Axes）。

- 相关参数：`figsize`（英寸）、`figure.dpi`、`savefig.dpi`
- 提示词示例：“画布大小 5.2 × 3.9 英寸”

### Axes｜坐标区 / 子图 / 面板

真正画数据的那块矩形区域，通常由 `fig, ax = plt.subplots()` 或 `fig.add_subplot(...)` 创建。
**注意：Matplotlib 的 `Axes` 不是“坐标轴”；“坐标轴”是 `Axis`。**

- `ax.plot(...)`、`ax.set_xlabel(...)`、`origin_axes(ax)` 都操作 `Axes`
- 组合图里的每个小图通常是一个独立 `Axes`
- 提示词示例：“每个面板一个 Axes”“不要给 colorbar、inset 传面板编号”

### Axis｜坐标轴

一个 Axes 里的 x 方向或 y 方向，包含刻度、刻度标签、轴标题等。

- x 轴：`ax.xaxis`；y 轴：`ax.yaxis`
- 双 Y 轴里右侧真轴由 `origin_twinx(ax)` 返回的第二个 `Axes` 提供
- 提示词示例：“x 轴主刻度间隔 2”“y 轴使用对数刻度”

### Subplot / Panel｜子图 / 面板

组合图中的一个绘图格子。`subplots(2, 2)` 产生 4 个面板，`subplot_mosaic` 和
`GridSpec` / `subgridspec` 可以创建不规则布局。

- 面板本身没有默认标题；项目默认用 `label_panels()` 在面板左上角外侧加 `a, b, c…`
- 面板内的小编号 `i, ii, iii` 用 `inner_label()` 添加
- 提示词示例：“2×2 面板”“顶部 3 个面板、底部 4 个面板”

### GridSpec / subgridspec / subplot_mosaic｜布局网格

控制多个面板的行列比例、合并关系和间距。

- `GridSpec`：基础网格
- `subgridspec`：在某个格子里再切子网格，适合 3+4 这类不规则布局
- `subplot_mosaic`：用字母矩阵描述布局，便于按名字取 `Axes`
- 提示词示例：“顶部宽高比 3 个面板，宽度比例 1.0:1.15:1.2”

### Constrained layout｜约束布局

让 Matplotlib 自动计算轴标签、刻度标签和面板之间的位置，避免重叠。
项目默认通过 `compact_layout(fig)` 使用它：

```python
from origin_style import compact_layout

compact_layout(fig, w_pad=0.08, h_pad=0.14, wspace=0.03, hspace=0.03)
```

| 参数 | 单位/含义 |
|---|---|
| `w_pad` | 左右面板包围盒间距，英寸 |
| `h_pad` | 上下面板包围盒间距，英寸 |
| `wspace` | 额外横向间距，占平均面板宽度的比例 |
| `hspace` | 额外纵向间距，占平均面板高度的比例 |

整体外框可用 constrained layout 的 `rect=(left, bottom, width, height)` 调整：

```python
fig.get_layout_engine().set(rect=(0.03, 0.03, 0.94, 0.94))
```

### 留白（Margin）的四种含义

绘图里的“margin”可能指不同东西，对 AI 说明时要分清：

| 类型 | 控制什么 | 当前配置/API |
|---|---|---|
| 数据区自动留白 | 数据点与坐标轴边界之间的关系 | `axes.xmargin`、`axes.ymargin`，默认 `0`；`ax.margins(...)` |
| 面板间距 | 多个子图之间的空隙 | `compact_layout(fig, w_pad=..., h_pad=..., wspace=..., hspace=...)` |
| 导出白边 | 裁切后图片四周额外留白 | `savefig.pad_inches: 0.03`；`fig.savefig(..., pad_inches=...)` |
| 图例/刻度/色标间隙 | 图例、刻度标签、色标与坐标区的距离 | `legend.borderaxespad`、`tick_params(pad=...)`；色标 `pad` 当前在 `origin_colorbar()` 内固定为 `0.03` |

补充：

- `ax.margins(x=0.05, y=0.05)` 默认 `tight=True`，精确按数据区间加 5%，**不向主刻度圆整**
- `ax.margins(x=0.05, y=0.05, tight=False)` 才会再按主刻度向外圆整
- `ax.set_xlim(...)` / `ax.set_ylim(...)` 会关闭该轴 autoscale，之后 `margins()` 不再改变它

### figsize / dpi / pixel｜尺寸与分辨率

- `figsize=(宽, 高)`：单位是英寸，不是像素
- `figure.dpi`：屏幕显示或交互时使用的分辨率
- `savefig.dpi`：导出图片的分辨率；项目默认 300 dpi
- `bbox_inches="tight"`：按实际包含的文字、图例、面板编号裁切图片
- `pad_inches`：`bbox_inches="tight"` 时四周额外留白；`bbox_inches=None` 时保留原始画布尺寸

提示词示例：“画布 10.4 × 7.8 英寸，导出 300 dpi PNG，四周白边 0.08 英寸”。

### Panel label / Inner label｜面板编号

- **面板编号**：面板左上角外侧的 `a, b, c…`，由 `label_panels(fig, axes, style='nature', loc='outer')` 添加
- **面板内小编号**：图像或示意图内部的 `i, ii, iii`，由 `inner_label(ax, 'ii')` 添加
- 项目默认组图样式：**不写子图题**，只用左上角编号 + `compact_layout(fig)` 紧凑行距

`label_panels` 常用参数：

| 参数 | 取值 |
|---|---|
| `style` | `nature`（`a`）、`science`（`A`）、`paren`（`(a)`）、`paren-upper`（`(A)`）、`dot`（`a.`） |
| `loc` | `outer`（左上角外侧，默认）、`corner`（紧贴角）、`inner`（面板内部）、`title`（可选子图题式） |
| `fontsize` / `fontweight` | 默认 12pt、粗体无衬线 |

> `loc='title'` 或 `ax.set_title(...)` 是“子图题式编号”的可选旧方案，不是默认组图样式。

### Inset axes｜内嵌子图

在一个面板内部再放一个小坐标区，常用来放局部放大、短循环、补充曲线等。

```python
ax_in = ax.inset_axes([0.52, 0.21, 0.42, 0.30])  # left, bottom, width, height（Axes 分数）
```

`inset_axes` 里的坐标区也可以调用 `origin_axes(ax_in)` 应用相同的轴线规则。

### Legend｜图例

解释曲线/柱子/散点对应哪个系列的图例框。

- 样式默认：`legend.frameon: False`，即无边框
- 常用参数：`loc`（位置）、`ncol`（列数）、`fontsize`、`handlelength`、`borderaxespad`
- 双 Y 轴时需要合并左右两个 `Axes` 的 handles 和 labels
- 提示词示例：“图例放右上角，无边框，两列”“合并双 Y 轴图例放下方右侧”

### Colorbar｜色标

把连续变量（如强度、温度）映射为颜色时使用的颜色条。

- 项目函数：`origin_colorbar(mappable, fig, ax=None, label='', **kw)`
- `mappable` 是 `imshow`、`pcolormesh`、`scatter` 等返回对象
- 通过 `cmap` 指定颜色映射，如 `viridis`、`plasma`、`cividis`、`RdBu_r`
- 提示词示例：“加黑框朝内刻度的色标，标题 Intensity (a.u.)”

---

## 2. 坐标轴、刻度与框线

### Spine｜轴脊 / 坐标轴边框

Axes 四条边上的线：`left`、`bottom`、`top`、`right`。
本项目把左/下当作真坐标轴，把上/右当作可选纯框线。

- 轴线和框线统一为 `1.0pt` 黑色
- `origin_axes(ax, box=True)` 时上/右 spine 可见但不画刻度
- `box=False` 只保留左/下 spine
- 提示词示例：“开放框，只保留左/下轴线”“上/右只画框线，不要刻度”

### 真坐标轴 vs 纯框线

- **真坐标轴**：有轴线、朝内主/次刻度、刻度标签，并可带轴标题。默认是左/下
- **纯框线**：只有一条与轴线同宽同色的线，不画刻度、不写标签。默认是上/右
- 例外：双 Y 轴时右侧升级为第二组真轴，使用 `origin_twinx()`；上边仍是黑色框线

### Box / opposite_ticks｜框线模式开关

`origin_axes(ax, nminor=2, box=True, opposite_ticks=False)`

| 调用 | 效果 | 项目用语 |
|---|---|---|
| `origin_axes(ax)` | 左/下真轴 + 上/右纯框线 | 封闭框、默认 Opposite Lines |
| `origin_axes(ax, box=False)` | 只保留左/下轴线 | 开放框 |
| `origin_axes(ax, box=True, opposite_ticks=True)` | 四边都有刻度，标签仍在左/下 | 四边刻度、All Axes On |

### Tick｜刻度

坐标轴上的短标记。分为：

- **主刻度（major tick）**：项目默认长度 `6pt`
- **次刻度（minor tick）**：项目默认长度 `3pt`（为主刻度的一半）
- **刻度标签（tick label）**：刻度旁的数字或类别文本
- **刻度线方向（direction）**：默认 `in`，朝坐标区内部
- **刻度线宽（width）**：主刻度 `1.0`，次刻度 `0.8`
- **刻度标签间距（pad）**：当前 `4pt`

提示词示例：“主刻度 6pt、次刻度 3pt，朝内，刻度标签只在左/下”。

### Tick locator｜刻度定位器

决定主刻度或次刻度出现在哪里。

| 定位器 | 用途 |
|---|---|
| `MultipleLocator(step)` | 显式指定主刻度间隔，如 `MultipleLocator(100)` |
| `AutoMinorLocator(n)` | 自动产生次刻度；`n=2` 表示每个主刻度区间分成 2 份 |
| `NullLocator()` | 不显示刻度，类别轴关闭次刻度时使用 |
| `LogLocator(...)` | 对数轴的刻度，`origin_twinx(log=True)` 已自动配置 |

项目建议：主刻度用 `MultipleLocator` 显式指定，数量控制在 8 个以内；先设置定位器和范围，再调用
`origin_axes(ax)`。

### xlim / ylim｜坐标范围

坐标轴显示的数据范围。

- `ax.set_xlim(min, max)`、`ax.set_ylim(min, max)`
- 项目默认 `axes.xmargin=0`、`axes.ymargin=0`，并且希望数据区不留多余空白
- 显式设置范围后，该轴 autoscale 关闭，之后的 `margins()` 不会改变范围
- 提示词示例：“x 范围 0–10，主刻度间隔 2；y 范围 0–100，主刻度间隔 20”

### Autoscale / autolimit_mode｜自动缩放与范围圆整

- **Autoscale**：根据数据自动决定坐标范围
- `axes.autolimit_mode: round_numbers`：允许时按主刻度向外取整
- `axes.autolimit_mode: data`：按数据范围加 margin，不做刻度取整
- `ax.margins(tight=True)`（默认）按数据区间精确加余量，不取整；`tight=False` 才会调用定位器取整

### Scale｜坐标轴刻度类型

- `linear`：线性坐标（默认）
- `log`：对数坐标，如 `ax.set_yscale("log")`
- 双 Y 轴对数右轴：`origin_twinx(ax, color="#FF0000", log=True)`

### Axis label｜轴标题

x 轴与 y 轴的文字说明，默认格式是“名称 (单位)”，如 `"Wavelength (nm)"`。

- `ax.set_xlabel(...)`、`ax.set_ylabel(...)`
- 项目字号：轴标题 `12.5pt`，刻度标签 `11pt`
- 中文和数学公式不要写在同一个字符串里；中文用 Unicode 上标或拆成两个 Text 对象
- 提示词示例：“x 轴标题 Wavelength (nm)，y 轴标题 Absorbance (a.u.)”

### Grid｜网格

穿过绘图区的参考线。项目默认关闭：`axes.grid: False`，调用 `origin_axes()` 时也会强制关闭。

- 提示词示例：“无网格、无背景色、无阴影”

### zorder｜绘制层级

数值越大，绘制越靠上。用来解决“符号被线/误差棒盖住”或“注释被遮挡”。

- 误差棒可设为 `zorder=2`
- 实心符号设为 `zorder=3` 或更高
- `line_with_symbol_gap()` 默认线 `zorder=3`、符号 `zorder=4`
- 提示词示例：“符号 zorder 高于线和误差棒”

---

## 3. 图形元素与统计图

### Line plot｜折线图

`ax.plot(x, y, ...)` 绘制曲线。常用参数：

- `lw` / `linewidth`：线宽，项目默认 `1.2pt`
- `ls` / `linestyle`：实线 `"-"`、虚线 `"--"`、点线 `":"`、点划线 `"-."`
- `color`：曲线颜色
- `marker`：数据点符号，如 `"o"`、`"s"`、`"^"`、`"D"`、`"v"`
- `markevery`：每隔多少个点画一个符号，适合密集曲线抽稀
- `label`：图例文本

### Scatter｜散点图

`ax.scatter(x, y, s=..., c=..., ...)` 绘制散点。

- **`s` 是符号面积，单位 pt²**，不是直径；与 `plot` 的 `ms`（直径，pt）不同
- 换算：`s = ms ** 2`。例如 `ms=7.5` → `s=56.25`
- 填充色：`c=` 或 `facecolors=`
- 描边色：`edgecolors='face'`（边同填充色）、`'white'`（白边 halo）等
- 描边宽：`linewidths=...`
- 项目默认 `scatter.edgecolors: face`

提示词示例：“scatter 用 s=7.5**2、edgecolors='face'、linewidths=0.8、zorder=3”。

### Marker｜符号 / 数据点标记

折线和散点图上的点符号。相关属性：

| 属性 | 说明 |
|---|---|
| `marker` | 形状：`o` 圆、`s` 方、`^` 三角、`D` 菱形、`v` 倒三角 |
| `ms` / `markersize` | 直径（`plot`），单位 pt |
| `mfc` / `markerfacecolor` | 填充色；`'none'` 为空心；默认 `auto` 跟随线色 |
| `mec` / `markeredgecolor` | 描边色；默认 `auto` 跟随线色 |
| `mew` / `markeredgewidth` | 描边宽，绝对 pt，默认 `0.8` |
| `fillstyle` | 填充方式，如 `'full'`、`'left'`、`'right'`、`'top'`、`'bottom'` |
| `markevery` | 抽稀间隔 |

项目默认使用**彩色实心符号**（填充 = 边 = 线色）。如果需要特殊外观，使用 `symbol_style()`：

| `kind` | 填充 / 边 | 适用场景 |
|---|---|---|
| `solid` | 填充 = 边 = 线色 | 现代 Origin 默认观感（项目默认） |
| `hollow` | 填充透明，边 = 线色，`mew≥1.1` | 经典风格、密集数据 |
| `blackedge` | 彩填 + 黑边 | 黑白打印、高对比 |
| `halo` | 彩填 + 白边 | 散点较多、需要与背景/线分离 |
| `half` | 左半填充 | 两组对照 |
| `lightfill` | 浅色填充 + 原色边 | 与浅填柱状图协调 |

> Origin 的 Border Width 是“符号半直径的百分比”，Matplotlib 的 `mew` 是绝对 pt。
> 换算：`mew = ms / 2 * 百分比 / 100`。例如 `ms=8`、20% → `mew=0.8`。

### Gap to Symbol｜符号断线

Origin 里曲线在符号周围会留出缝隙，像珠子串在线上；Matplotlib 原生没有。项目提供：

```python
line_with_symbol_gap(ax, x, y, color, marker="o", ms=7.5, gap=None, gap_pct=20.0)
```

- 默认 `gap = ms * 20%`
- `x` 必须严格递增
- 必须在最终 `xlim/ylim` 和布局确定后调用；改动 figsize 或坐标范围后重新调用
- 返回 `(line, markers)`

### alpha / 透明度

`alpha=0.5` 会同时作用于填充和描边；如果只想让填充半透明、描边保持实色，用 RGBA 元组：

```python
mfc=(r, g, b, 0.4)  # 只让填充半透明
```

### Error bar｜误差棒

表示数据的不确定度。柱状图常用：

```python
error_kw = dict(ecolor="black", capsize=3, elinewidth=1.0, capthick=1.0)
ax.bar(x, height, yerr=err, color=C, edgecolor="black", linewidth=0.8, error_kw=error_kw)
```

- 项目默认：黑色误差棒、`capsize=3`
- 符号要在更高 `zorder`，避免被实心符号遮挡

### Bar chart｜柱状图

`ax.bar(...)`，可画单系列或分组柱状图。

- 项目默认：实心填充 + 黑色描边 `0.8pt`
- 分组柱：`x + width/2` 和 `x - width/2`
- 类别 x 轴应在 `origin_axes(ax)` 之后调用 `origin_category_axis(ax)` 关闭次刻度
- 提示词示例：“分组柱宽 0.32，两系列颜色红/蓝，黑边 0.8pt，误差棒 capsize=3”

### Histogram｜直方图

`ax.hist(data, bins=..., density=True, ...)`，常用于展示分布。

- `density=True` 表示概率密度，使直方图可与正态 PDF 曲线叠加
- 可叠加理论的 `Normal fit` 曲线
- 面板内可用 `ax.text` 写 `N`、`Mean`、`SD`

### Legend｜图例（补充）

- `frameon=False` 无边框（项目默认）
- `borderaxespad`：图例与坐标区边缘的距离，默认 `0.6`
- `ncol`：图例列数
- `handlelength`：图例中线段长度，默认 `2.4`
- `markerscale`：图例符号相对图中符号的缩放
- 双 Y 轴合并 handles/labels：

```python
h1, l1 = ax.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, loc="lower right")
```

### Annotation / Text｜标注与文字

- `ax.annotate(text, xy=..., xytext=..., arrowprops=...)`：带箭头的标注
- `ax.text(x, y, text, transform=ax.transAxes)`：文字；`ax.transAxes` 使用 0–1 的面板比例坐标
- `clip_on=False`：允许文字画在坐标区外（面板编号常用）
- 白底黑框参数表：`bbox=dict(boxstyle="square,pad=0.35", facecolor="white", edgecolor="black", linewidth=0.8)`
- 拟合参数表常用字段：`Intercept`、`Slope`、`Pearson's r`、`Adj. R-Square`

### cmap / colormap｜连续颜色映射

用于热图、等高线、连续散点着色的颜色映射，和曲线“颜色循环”是两套独立概念。

- 顺序型：`viridis`、`plasma`、`cividis`、`magma`
- 发散型：`RdBu_r`、`coolwarm`
- 用法：`ax.imshow(Z, cmap="viridis")` 或 `ax.pcolormesh(X, Y, Z, cmap="viridis")`
- 色标使用 `origin_colorbar(...)`

---

## 4. 配色、字体与导出

### rcParams / `.mplstyle`｜全局样式

- `matplotlib.rcParams`：Matplotlib 的全局参数
- `.mplstyle`：声明式样式文件，如 `origin.mplstyle`
- `apply_origin_style()`：加载项目样式；可选 `palette=` 指定配色循环
- 样式包含字体、字号、轴线、刻度、符号、图例、画布、导出等设置

### Color cycle / palette｜曲线颜色循环

`axes.prop_cycle` 决定未显式指定颜色的曲线、柱子、符号依次用什么颜色。

- 项目默认：`classic`（Origin 经典 10 色：黑、红、蓝、绿、紫、橙、青、藏青、橄榄、栗色）
- 可选内置：`colorblind`（6 色）、`tableau`（10 色）、`tab10`（10 色，可选非默认）
- 切换方式：

```python
apply_origin_style(palette="colorblind")
# 或加载后：
use_palette("tableau")
use_palette("classic")
```

- `PALETTE_NAMES = ('classic', 'colorblind', 'tableau', 'tab10')`
- palette 文件只包含 `axes.prop_cycle`，不会改动字体、轴线、刻度、符号和导出设置
- 不要用 `plt.style.use("seaborn-v0_8-colorblind")` 直接覆盖整套 Origin 样式

### 显式颜色 vs 自动颜色

- `symbol_style(kind, color)` 的 `color` 默认是蓝色 `#0000FF`；`origin_twinx()` 的默认颜色是红色 `#FF0000`
- 这些默认值不会自动跟随 palette；切换配色后，使用它们时建议显式传入 `colors[i]`
- `ax.plot(...)` 不指定 `color=` 时会自动使用 `axes.prop_cycle`

### Font / mathtext｜字体与公式

- 正文/数字：Times 系衬线字体（Times New Roman，回退 Tinos / Liberation Serif / STIXGeneral）
- 中文：宋体（SimSun / Songti SC / STSong 等回退）
- 公式：`mathtext.fontset: stix`
- `use_chinese()`：设置中英混排字体；`single_font=True` 时只用 SimSun
- 字号：正文 `11.5pt`、轴标题 `12.5pt`、刻度 `11pt`、图例 `11pt`
- `axes.unicode_minus=False`：保证负号正常显示
- **注意**：同一个 Text 字符串里同时有中文和 `$...$` 会被整体送进 mathtext，中文可能缺字形；
  中文需要上标时可用 Unicode 上标（如 `m⁻¹·K⁻¹`），或拆成两个 `Text`

### Export｜导出

- 项目默认：`savefig.dpi: 300`、`savefig.bbox: tight`、`savefig.pad_inches: 0.03`
- PDF 文字可选中：`pdf.fonttype: 42`、`ps.fonttype: 42`（TrueType 嵌入，避免 Type 3）
- 常用导出：

```python
fig.savefig("fig.png", bbox_inches="tight")
fig.savefig("fig.pdf", bbox_inches="tight")
```

---

## 5. 本项目 Origin 风格专有约定

| 约定 | 含义 |
|---|---|
| Opposite Lines | 顶/右只有框线，不带刻度、不带标签（默认） |
| All Axes On | 顶/右也显示朝内刻度；`origin_axes(..., opposite_ticks=True)` |
| 开放框 | 只保留左/下轴线；`origin_axes(..., box=False)` |
| 默认实心符号 | `lines.markerfacecolor/edgecolor: auto`，填充=边=线色 |
| Gap to Symbol | 线在符号周围断开；`line_with_symbol_gap()` |
| 默认组图样式 | 无子图题 + 左上角 `a, b, c…` + `compact_layout()` 紧凑行距 |
| 子图题式编号（可选） | `label_panels(..., loc='title')` 或手动 `ax.set_title(...)`，仅明确要求时用 |
| 默认配色 | `classic` Origin 10 色；其它配色通过 `apply_origin_style(palette=...)` / `use_palette()` |
| 无网格/无背景色 | `axes.grid: False`，白底，无阴影、无渐变 |

---

## 6. 常用调整怎么说（提示词速查）

| 你想调整什么 | 推荐对 AI 说的话 | 对应 API / 参数 |
|---|---|---|
| 只保留左/下轴线 | “用开放框，调用 `origin_axes(ax, box=False)`” | `box=False` |
| 上/右只画框线 | “默认封闭框，上/右纯框线不画刻度” | `origin_axes(ax, box=True)` |
| 四边都要刻度 | “四边刻度 / All Axes On，用 `opposite_ticks=True`” | `opposite_ticks=True` |
| 改数据区留白 | “数据区加 5% margin，使用 `ax.margins(x=0.05, y=0.05)`；不要向主刻度圆整” | `tight=True`（默认） |
| 加 margin 后向刻度圆整 | “用 `ax.margins(x=0.05, y=0.05, tight=False)`，按 `MultipleLocator` 圆整” | `tight=False` |
| 收紧多面板行距 | “用 `compact_layout(fig)`，调整 `h_pad` 为 0.14” | `compact_layout(fig, h_pad=...)` |
| 增加导出四周白边 | “保存时 `pad_inches=0.08`” | `fig.savefig(..., pad_inches=0.08)` |
| 改轴范围/主刻度 | “xlim 设为 0–10，x 主刻度用 `MultipleLocator(2)`” | `set_xlim` / `MultipleLocator` |
| 换配色 | “用 `apply_origin_style(palette='colorblind')`” | `apply_origin_style(palette=...)` |
| 已加载后换配色 | “用 `use_palette('tableau')`，不要整体 `plt.style.use`” | `use_palette(name)` |
| 空心符号 | “用 `symbol_style('hollow', color)`，`mfc='none'`，`mew=1.1`” | `symbol_style(kind=...)` |
| 符号彩填+黑边 | “用 `symbol_style('blackedge', color)`” | `symbol_style` |
| 密集散点分离 | “用 `symbol_style('halo', color)` 或 scatter 加白边” | `edgecolors='white'` |
| 改符号大小/描边 | “符号 ms=8，mew 按 Origin 20% 算成 0.8” | `ms`、`mew` |
| 线在符号处断开 | “用 `line_with_symbol_gap(...)`，gap 为 ms 的 20%” | `line_with_symbol_gap` |
| 双 Y 轴 | “右轴用 `origin_twinx(ax, color='#FF0000', log=True)`，合并图例” | `origin_twinx` |
| 柱状图类别轴 | “先 `origin_axes(ax)`，再 `origin_category_axis(ax)`” | `origin_category_axis` |
| 不要子图题 | “组合图不写 `set_title`，只加左上角编号” | `label_panels(..., loc='outer')` |
| 面板编号换风格 | “编号用括号 `(a)`”或“粗体大写 A” | `style='paren'` / `style='science'` |
| 面板内小编号 | “图像面板里加斜体粗体 i、ii、iii” | `inner_label(ax, 'ii')` |
| 子图题式编号（仅明确需要） | “仅本次改用子图题编号” | `label_panels(..., loc='title')` |
| 中文标签 | “调用 `use_chinese()`；混排异常时用 `single_font=True`” | `use_chinese()` |
| 拟合参数表 | “左上角白底黑框参数表，包含 Intercept/Slope/Pearson's r/Adj. R-Square” | `ax.text(..., bbox=...)` |
| 色标 | “用 `origin_colorbar(mesh, fig, ax, label='...')`” | `origin_colorbar` |
| 导出 PDF/PNG | “导出 300 dpi PNG 与 PDF，PDF 文字可选中” | `savefig`、`pdf.fonttype` |

---

## 7. 常见误区

1. **`Axes` ≠ `Axis`**：`Axes` 是一块绘图区（面板），`Axis` 是 x 或 y 坐标轴。
2. **`plot` 的 `ms` 是直径，`scatter` 的 `s` 是面积**：`scatter` 统一用 `s = ms**2`。
3. **Origin 的描边百分比不是 Matplotlib 的绝对 pt**：`mew = ms / 2 * pct / 100`。
4. **`tight_layout()` / `subplots_adjust()` 与 constrained layout 不要混用**：本项目默认用
   `compact_layout(fig)`；若用 `compact_layout`，调整面板间距请改它的参数或 `rect`。
5. **`bbox_inches='tight'` 与 `pad_inches` 不是同一层留白**：前者是裁切方式，后者是裁切后的四周白边。
6. **`ax.margins()` 默认不向主刻度圆整**：需要圆整时加 `tight=False`，并提前设置主刻度 locator。
7. **`set_xlim()` / `set_ylim()` 会关闭该轴 autoscale**：之后再改 `margins()` 不生效。
8. **`plt.style.use('seaborn-...')` 会覆盖整套样式**：换配色只用 `apply_origin_style(palette=...)`
   或 `use_palette(...)`。
9. **实心符号可能遮挡误差棒/曲线**：误差棒放低 `zorder`，符号放高 `zorder`。
10. **中文和 `$...$` 不要写在同一个 Text 字符串里**：用 Unicode 上标或拆成两个 Text。
11. **面板编号不是子图题**：默认用独立 `Text`（`label_panels`），不是 `ax.set_title(...)`。
12. **`figsize` 单位是英寸，不是像素**：像素 = 英寸 × dpi。
