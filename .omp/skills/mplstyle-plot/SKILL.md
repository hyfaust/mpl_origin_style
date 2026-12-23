---
name: mplstyle-plot
description: 交互式调用本项目 Origin 风格 mplstyle/Matplotlib 绘图。先通过 ask 表单收集数据来源、图型、配色、框线、符号、语言与导出参数（每项标注并预选默认值），再生成、运行并检查独立的 origin_style 绘图脚本。Use when the user wants to plot with origin.mplstyle / origin_style.py, asks for Origin-style figures, or says mplstyle 绘图、Origin 风格画图、交互式绘图。
---

# Interactive Origin mplstyle plotting

本 skill 把长提示词变成一次结构化交互：用 `ask` 表单让用户选择参数，然后按项目既有
Origin 规则生成并运行脚本，最后检查输出图。**不要要求用户手写长提示词。**

## 定位项目根目录

项目根目录是同时包含 `origin_style.py` 和 `origin.mplstyle` 的目录。

- 如果当前工作目录就是项目根，直接使用当前目录。
- 否则向上查找 `origin_style.py`；仍找不到时用 `ask` 让用户填写项目路径。
- 本 skill 位于 `<root>/.omp/skills/mplstyle-plot/`，参考实现位于
  `references/recipes.md`（`skill://mplstyle-plot/references/recipes.md`）；
  项目已有示例在 `examples/`，可用作代码模板。

## 工作流

### 1. 新建图：始终先用 `ask` 收集参数

用下面“主表单”调用 `ask` 工具。**带“默认”的选项必须预选**；如果用户在初始消息里
已经给了某些参数，把对应选项预选或在文本框中预填，其余保持默认，让用户确认或修改。
直接提交默认值应当能生成一张可检查的示例图。

如果当前环境没有交互 UI（`ask` 不可用），不要阻塞：按默认值或用户已给出的参数继续，
并在最终回复中列出采用的默认值。

#### 主表单 HTML（复制给 `ask` 工具的 `html` 参数）

```html
<form>
<p>请选择绘图参数；带“默认”的选项已预选。直接提交即可按默认配置生成 Origin 风格示例图。</p>
<fieldset>
<legend>1. 数据来源</legend>
<label><input type="radio" name="data_source" value="demo" checked> 内置示例数据（默认）</label>
<label><input type="radio" name="data_source" value="file"> CSV / TSV / JSON 文件</label>
<label><input type="radio" name="data_source" value="inline"> 我将在下一问粘贴数据</label>
<label>数据文件路径（仅选“文件”时填写；留空会在下一问补问）
<input type="text" name="data_file" placeholder="例如 data/measurement.csv"></label>
</fieldset>
<fieldset>
<legend>2. 图型</legend>
<label><input type="radio" name="plot_type" value="line" checked> 折线图 + 符号（默认）</label>
<label><input type="radio" name="plot_type" value="scatter"> 散点图 / 线性拟合 + 参数表</label>
<label><input type="radio" name="plot_type" value="bar"> 柱状图 / 分组柱状图 + 误差棒</label>
<label><input type="radio" name="plot_type" value="histogram"> 直方图 + 正态拟合曲线</label>
<label><input type="radio" name="plot_type" value="composite"> 多面板组合图（默认 2×2 四面板）</label>
</fieldset>
<fieldset>
<legend>3. 配色循环</legend>
<label><input type="radio" name="palette" value="classic" checked> classic — Origin 经典 10 色（默认）</label>
<label><input type="radio" name="palette" value="colorblind"> colorblind — 色觉友好 6 色</label>
<label><input type="radio" name="palette" value="tableau"> tableau — 色觉友好 10 色</label>
<label><input type="radio" name="palette" value="tab10"> tab10 — Matplotlib 默认（可选，非 Origin 默认）</label>
</fieldset>
<fieldset>
<legend>4. 框线与刻度</legend>
<label><input type="radio" name="frame_mode" value="closed" checked> 封闭框：左/下真轴，上/右仅框线无刻度（默认）</label>
<label><input type="radio" name="frame_mode" value="open"> 开放框：只保留左/下轴线</label>
<label><input type="radio" name="frame_mode" value="all_axes"> 四边刻度：All Axes On</label>
</fieldset>
<fieldset>
<legend>5. 符号外观</legend>
<label><input type="radio" name="symbol_style" value="solid" checked> solid — 彩色实心，填充=边=线色（默认）</label>
<label><input type="radio" name="symbol_style" value="hollow"> hollow — 空心符号</label>
<label><input type="radio" name="symbol_style" value="blackedge"> blackedge — 彩填 + 黑边</label>
<label><input type="radio" name="symbol_style" value="halo"> halo — 彩填 + 白边</label>
<label><input type="radio" name="symbol_style" value="lightfill"> lightfill — 浅填 + 深边</label>
<label><input type="radio" name="symbol_style" value="half"> half — 半填充（left）</label>
</fieldset>
<fieldset>
<legend>6. 连线与符号间隙</legend>
<label><input type="radio" name="gap_mode" value="continuous" checked> 连续连线，线从符号下方穿过（默认）</label>
<label><input type="radio" name="gap_mode" value="gap"> Origin Gap to Symbol：线在符号周围断开</label>
<label><input type="radio" name="gap_mode" value="none"> 只画符号，不连线</label>
</fieldset>
<fieldset>
<legend>7. 标签语言与字体</legend>
<label><input type="radio" name="language" value="en" checked> 英文标签：Times New Roman / STIX（默认）</label>
<label><input type="radio" name="language" value="zh"> 中文标签：Times New Roman + 宋体混排</label>
<label><input type="radio" name="language" value="zh_single"> 中文标签：单字体 SimSun 兼容模式</label>
</fieldset>
<fieldset>
<legend>8. 面板编号</legend>
<label><input type="radio" name="panel_labels" value="auto" checked> 自动：单图无编号，组合图用 nature 左上角编号（默认）</label>
<label><input type="radio" name="panel_labels" value="none"> 不显示面板编号</label>
<label><input type="radio" name="panel_labels" value="nature"> 粗体小写 a, b, c（nature）</label>
<label><input type="radio" name="panel_labels" value="science"> 粗体大写 A, B, C（science）</label>
<label><input type="radio" name="panel_labels" value="paren"> 括号编号 (a), (b), (c)</label>
</fieldset>
<fieldset>
<legend>9. 标签与文字</legend>
<label>X 轴标题（留空自动，默认 X (a.u.)）
<input type="text" name="x_label" placeholder="留空自动：X (a.u.)"></label>
<label>Y 轴标题（留空自动，默认 Y (a.u.)）
<input type="text" name="y_label" placeholder="留空自动：Y (a.u.)"></label>
<label>图例 / 数据列名（逗号分隔；留空自动）
<input type="text" name="legend_labels" placeholder="例如 Sample A, Sample B"></label>
<label>图标题（留空不显示；项目默认无标题）
<input type="text" name="title" placeholder="留空不显示"></label>
</fieldset>
<fieldset>
<legend>10. 输出</legend>
<label><input type="radio" name="export" value="both" checked> PNG + PDF（默认：PNG 300 dpi，PDF TrueType 嵌入）</label>
<label><input type="radio" name="export" value="png"> 仅 PNG</label>
<label><input type="radio" name="export" value="pdf"> 仅 PDF</label>
<label>图片输出目录（默认 figures/generated）
<input type="text" name="output_dir" value="figures/generated"></label>
<label>文件名前缀（默认 origin_plot）
<input type="text" name="file_stem" value="origin_plot"></label>
</fieldset>
</form>
```

### 2. 只有需要时才追加简短第二问

不要重复问主表单已有的内容。以下情况才再次调用 `ask`：

- `data_source=file` 且 `data_file` 为空：询问数据文件路径（`name="data_file"`，`required`）。
- `data_source=inline` 或用户明确要粘贴数据：用 `<textarea name="inline_data">` 询问
  CSV/TSV 文本或 JSON 数组；不要把数据示例写进代码中冒充用户数据。
- `plot_type=composite`：询问组合图布局，默认 2×2 四面板
  （a 散点拟合、b 分组柱、c 直方图、d 双 Y 对数轴）。
  布局选项：`2x2`（默认）、`1x2`（横向双面板）、`2x1`（纵向双面板）、
  `3+4`（不规则七面板，参考 `examples/fig_g_composite_panels.py`）。
  可附带可选文本框 `composite_panels`（逗号分隔的面板内容；留空按布局默认）。
- 文件列含义无法自动判断（第一列是否为 x、哪些列是 y）时，再询问列名或列索引。

第二问示例：

```html
<form>
<p>组合图布局；默认 2×2 四面板（a 散点拟合、b 分组柱、c 直方图、d 双 Y 对数轴）。</p>
<fieldset>
<legend>布局</legend>
<label><input type="radio" name="composite_layout" value="2x2" checked> 2×2 四面板（默认）</label>
<label><input type="radio" name="composite_layout" value="1x2"> 1×2 横向双面板</label>
<label><input type="radio" name="composite_layout" value="2x1"> 2×1 纵向双面板</label>
<label><input type="radio" name="composite_layout" value="3+4"> 3+4 不规则七面板（图 G 风格）</label>
</fieldset>
<label>面板内容（逗号分隔；留空按布局默认）
<input type="text" name="composite_panels" placeholder="例如 散点拟合, 分组柱, 直方图, 双Y轴"></label>
</form>
```

### 3. 生成并运行独立脚本

先读取 `references/recipes.md`（`skill://mplstyle-plot/references/recipes.md`），并按 `plot_type`
参考项目示例：

| `plot_type` | 主要代码参考 |
|---|---|
| `line` | `examples/fig_a_line.py` |
| `scatter` / 多面板 | `examples/fig_c_multipanel.py` |
| `bar` / `histogram` / 双 Y | `examples/fig_c_multipanel.py` |
| `gap_mode=gap` | `examples/fig_f_symbol_gap.py` |
| `composite` 3+4 | `examples/fig_g_composite_panels.py` |
| 配色循环 | `examples/fig_h_palettes.py` |

生成脚本时遵守：

- 脚本保存到 `<root>/examples/generated/<file_stem>.py`，图片保存到
  `<root>/<output_dir>/<file_stem>.png|pdf`（默认 `figures/generated`）；自动创建目录。
- 脚本首行使用 `matplotlib.use("Agg")`，头部把项目根目录插入 `sys.path`，然后从
  `origin_style` 导入所需函数。脚本必须可单独运行。
- 先 `apply_origin_style(palette=palette)`（默认 `classic`）。中文模式在之后调用
  `use_chinese(single_font=(language == "zh_single"))`。不要用其他 `plt.style.use(...)`
  整体覆盖样式。
- 框线：`closed` → `origin_axes(ax, box=True, opposite_ticks=False)`；
  `open` → `origin_axes(ax, box=False)`；`all_axes` → `origin_axes(ax, box=True, opposite_ticks=True)`。
- 符号：用 `symbol_style(kind, color, ms=..., mew=...)`；默认 `solid`、`ms=7.5`、
  `mew=0.8`；三角/菱形 `ms` 加 1–1.5pt。`ax.plot` 未指定颜色时跟随当前 `axes.prop_cycle`；
  需要显式颜色时从 `mpl.rcParams["axes.prop_cycle"].by_key()["color"]` 取色。
- 连线：`continuous` 用普通 `ax.plot`；`gap` 用 `line_with_symbol_gap()`，必须在设置
  最终 `xlim`/`ylim` 与布局后调用（当前 helper 固定画实心符号）；`none` 用
  `linestyle="none"` 只画符号。
- 轴：用 `MultipleLocator` 显式设置主刻度（≤8 个），显式 `set_xlim`/`set_ylim` 取整，
  数据区默认无额外留白（`axes.xmargin = axes.ymargin = 0`）；柱状图和类别轴调用
  `origin_category_axis(ax)`；直方图不使用类别轴。
- 组图：默认**不写子图题**；设置布局后调用 `compact_layout(fig)`；
  `panel_labels` 为 `auto` 时仅组合图调用 `label_panels(fig, axes, style="nature", loc="outer")`，
  其它非 `none` 值按所选风格调用；单图默认不编号。不要把 colorbar、inset 或 twin Axes
  传给 `label_panels`。
- 导出：PNG 用 `dpi=300, bbox_inches="tight"`；PDF 使用样式中的 `pdf.fonttype=42`；
  最后 `plt.close(fig)`。导出后打印生成文件路径。
- 生成脚本后运行 `python examples/generated/<file_stem>.py`（设置合理超时），检查退出码。
  再用 `read` 查看生成的 PNG，确认：上/右无刻度、左/下次刻度存在、无网格、符号外观正确、
  标签/图例不裁切、中文字体正常；有问题就修正后重跑。

### 4. 最终回复

简短报告：

- 生成的脚本路径与图片路径；
- 实际使用的参数（配色、框线模式、符号外观、连线模式、标签语言、面板编号）；
- 如使用了默认值，明确说明；
- 如有数据文件、字体或 `gap` 限制，说明限制或假设，不要静默改变用户选择。

## 默认配置速查

| 项目 | 默认值 |
|---|---|
| 配色 | `classic`（Origin 经典 10 色） |
| 框线 | 封闭框：上/右只画框线、无刻度；左/下真轴，刻度朝内 |
| 符号 | `solid` 彩色实心，`ms=7.5`，`mew=0.8` |
| 连线 | 连续连线；需要断线时 `Gap to Symbol`（默认 20%） |
| 字体 | 英文 Times 系 + STIX；中文调用 `use_chinese()` |
| 组图 | 无子图题、`compact_layout(fig)`、左上角 `nature` 粗体小写面板编号 |
| 留白 | `axes.xmargin=0`、`axes.ymargin=0`，显式 `xlim/ylim` |
| 导出 | PNG 300dpi + PDF（TrueType 嵌入），`bbox_inches="tight"` |
| 输出 | 脚本 `examples/generated/`；图片 `figures/generated/`；前缀 `origin_plot` |
| 边距调整 | 默认无额外 margin；需要 5% 时用 `ax.margins(..., tight=False)` 再按主刻度圆整 |

## 修改已有图 / 后续调整

如果用户要求修改已有脚本或图片，先读取相关脚本，调用一次针对性的 `ask` 表单，把当前
值作为预选项、把建议值标注为“默认”，只改用户确认的部分。常见调整：

- 配色：`classic` / `colorblind` / `tableau` / `tab10` → `apply_origin_style(palette=...)`
  或 `use_palette(...)`。
- 框线：封闭框 / 开放框 / 四边刻度 → `origin_axes(..., box=..., opposite_ticks=...)`。
- 符号：六种 `symbol_style`；密集数据可改用 `halo` 或空心。
- 断线：`line_with_symbol_gap()`；修改坐标范围或 figsize 后要重新调用。
- 留白：数据区默认 `xlim/ylim` 取整；要加余量用 `ax.margins(x=..., y=..., tight=False)`。
- 组合图：`compact_layout()`、`label_panels()`、`inner_label()`；子图题式编号是可选旧方案，
  仅在用户明确要求时使用 `label_panels(..., loc="title")` 或 `ax.set_title(...)`。
- 术语与说法对照：`prompts/glossary.md`。

修改后重新运行脚本并检查图片，报告改动和验证结果。
