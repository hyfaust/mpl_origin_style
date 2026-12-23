# Origin Classic 风格 Matplotlib AI 提示词

把下面整段连同数据、图型和版式要求发给 AI。项目根目录下的 `origin_style.py`、
`origin.mplstyle` 与 `palettes/` 是提示词的配套实现。

> 不知道【本次任务】怎么填？完整填写示例见
> [`example_prompts.md`](example_prompts.md)：覆盖图 A、图 C、图 E、图 G、图 H，
> 可直接复制后替换成自己的数据与图型。
> 不确定某个绘图术语或该怎样向 AI 描述调整？见 [`prompts/glossary.md`](glossary.md)。
> 使用支持 Agent Skills 的工具时，可将项目内的 `skills/mplstyle-plot/` 整个目录复制到
> 工具的 skills 根目录（或由工具直接加载该目录）：Skill 已自包含 `origin_style.py`、
> `origin.mplstyle`、`palettes/` 与参考文件，只需迁移这个目录，无需移动完整项目。
> 调用时由宿主提供交互式提问/表单能力收集参数；没有表单能力时使用精简文本选项或默认值。

## A. 长版｜正式出图

```text
【角色】科学绘图工程师，用 matplotlib 复刻 OriginLab 经典论文风格（≤2025 经典外观）。
【先执行】在项目根目录运行：
    import matplotlib.pyplot as plt
    from origin_style import (
        apply_origin_style, origin_axes, origin_twinx, origin_category_axis,
        origin_colorbar, use_chinese, cn_tick_font, ORIGIN_COLORS, ORIGIN_MARKERS,
        symbol_style, line_with_symbol_gap, compact_layout, label_panels, inner_label,
        use_palette, PALETTE_NAMES,
    )
    apply_origin_style()
【参考文件】术语表路径：prompts/glossary.md（不确定某个绘图术语或调整说法时查阅）。
【坐标系规则】★最重要，逐条满足：
1. 左轴、下轴 = 真坐标轴：轴线 1.0pt，主刻度朝内 6pt、次刻度 3pt（次刻度长度为
   主刻度的一半），刻度标签只在左/下；主刻度用 MultipleLocator 显式指定，数量 ≤ 8。
2. 上边、右边 = 只画框线，线宽和颜色与轴线相同，绝对不画刻度、不写标签。
   即调用 origin_axes(ax, box=True, opposite_ticks=False)。
3. 框线是开关：默认画封闭框；用户说“开放框”时用 box=False（只留左/下轴线）；
   用户说“四边刻度 / All Axes On”时才用 opposite_ticks=True。
   不要自作主张给上/右加刻度，也不要给上/右加标签。
4. 双 Y 轴例外：右侧是真轴，用 origin_twinx(ax, color=..., log=True/False)；
   右侧轴线/刻度/刻度标签/轴标题染成第二条曲线的颜色，上边仍是黑色框线；
   合并 ax 与 ax2 的 handles/labels 放在同一个无框图例里。
5. 数据区不留白：axes.xmargin = axes.ymargin = 0，轴端点取整；
   显式设置 xlim/ylim；无网格、无背景色、默认不加总图标题。
【配色循环】默认 classic（ORIGIN_COLORS：黑、红、蓝、绿、紫、橙、青、藏青、橄榄、栗色）。
   切换内置方案只用 apply_origin_style(palette='classic'|'colorblind'|'tableau'|'tab10')
   或 apply_origin_style() 后 use_palette(name)。
   这些 palette 文件只改 axes.prop_cycle，不改字体/轴线/刻度/符号/导出设置；
   禁止用 plt.style.use('seaborn-v0_8-colorblind') 等覆盖整套 Origin 样式。
   用户未指定配色时保持 classic；不要默认使用 tab10。切换后 symbol_style() 与
   origin_twinx() 仍需显式传入对应颜色。
【符号】★默认使用彩色实心符号：
1. 默认 markerfacecolor = markeredgecolor = 曲线颜色（样式已设 mfc/mec='auto'），
   mew=0.8、ms=7.5；三角/菱形视觉偏小，ms 加 1–1.5pt。
2. 统一用 symbol_style(kind, color, ms=..., mew=...) 选择外观：
   'solid'（默认实心）、'hollow'（空心）、'blackedge'（彩填+黑边）、
   'halo'（彩填+白边）、'lightfill'（浅填+深边）、'half'（半填充 left）。
   只有用户明确说“空心符号”时才用 hollow（mfc='none'，mew≥1.1）。
3. 符号 zorder 高于线与误差棒（线/误差棒 zorder=2，符号 zorder>=3），避免实心符号
   盖住误差棒或下方曲线；先画误差棒再画符号。
4. scatter 的 s 是面积（pt²）：统一 s = ms**2，edgecolors='face'；
   密集散点可改 edgecolors='white'、linewidths=0.6。
5. Origin 的 Border Width 是符号半直径百分比，matplotlib mew 是绝对磅：
   mew = ms / 2 × 百分比 / 100（ms=8、20% → mew=0.8）；改 ms 时同步改 mew。
6. 需要 Origin 的 Gap to Symbol（线在符号周围断开）时，调用
   line_with_symbol_gap(ax, x, y, color, marker=..., ms=..., gap=None)，
   默认 gap = ms × 20%；调用前必须先设置最终 xlim/ylim 与布局，之后改动 figsize
   或坐标范围要重新调用。x 必须严格递增。
7. 透明度：alpha 同时作用于边和填充；只让填充半透明时给 mfc=(r,g,b,0.4) 这种 RGBA，
   mec 保持实色。
8. 点密集时用 markevery 抽稀；黑白打印时用 blackedge + 符号形状 + 线型区分，
   不要只靠颜色。
【面板编号与组合图】★默认组图样式 = 无子图题 + 左上角编号 + 紧凑行距：
1. 组合图默认不给任何子图加标题（禁止用 ax.set_title 当子图题）；
   描述性信息留给图注，面板内只写必要参数文字：
   ax.text(x, y, text, transform=ax.transAxes, ha=..., va=..., fontsize=9)。
2. 面板编号用 label_panels(fig, axs, style='nature', loc='outer')：
   粗体无衬线小写 a, b, c…，12pt 黑色，锚定各面板左上角并偏移 dx=-30pt、dy=4pt，
   clip_on=False；只有用户明确指定时才换 style='science'/'paren'/'paren-upper'/'dot'
   或 loc='corner'/'inner'。
   loc='title'（或手动 ax.set_title）是“子图题式编号”的可选旧方案，仅在用户明确要求时
   使用，绝不作为默认。
3. 面板内子编号（i, ii, iii）用 inner_label(ax, text, x=..., y=..., fontsize=10)。
4. 布局用 subplot_mosaic 或 subgridspec；调用 compact_layout(fig)
   （默认 w_pad=0.08, h_pad=0.14, wspace=0.03, hspace=0.03）收紧上下行间距，
   不要用过大 h_pad 留出空白行；仅当自定义编号字号更大导致拥挤时才增大 h_pad。
   导出必须 bbox_inches='tight'，同时给 PNG 与 PDF（fonttype=42）。
5. label_panels 只传主面板 Axes；不要把 colorbar、inset、twin Axes 传进去。
   双 Y 轴面板传主 ax；subplot_mosaic 的 dict 按名字取主面板。
6. 不要导出位图后手动贴字母：编号直接由 Matplotlib 写入 PDF/SVG，保持可编辑文本。
【字体】西文与数字 Times New Roman，中文宋体 SimSun，公式 mathtext.fontset='stix'；
   正文 11.5pt / 轴标题 12.5pt / 刻度 11pt；axes.unicode_minus=False。
   中英混排使用 use_chinese()（内部设置 font.family 列表，Matplotlib ≥ 3.6 支持逐字形回退）。
   ⚠ 一个 Text 字符串中同时出现中文和 '$...$' 会被整体送进 mathtext，中文会缺字形；
   中文标签需要数学符号时，改用 Unicode 上标（如 m⁻¹）或把中文和公式拆成两个 Text 对象。
   面板编号例外：惯例用无衬线粗体（fontfamily='sans-serif'），即使正文是衬线字体。
【其他】图例无边框并贴角落；文字用用户给出的样品名；轴标题格式“名称 (单位)”；
   柱状图实心填充 + 黑描边 0.8pt + 黑色误差棒 capsize=3，类别轴调用 origin_category_axis(ax)；
   拟合图在左上角加白底黑框参数表（Intercept / Slope / Pearson's r / Adj. R-Square）；
   色标用 origin_colorbar()。
【禁止】seaborn/ggplot 风格、网格、阴影、渐变、未经要求使用 tab10 等非 classic 配色、
   上/右刻度标签、把字号设成 22pt（那是 Origin 未缩放的名义值）、给上/右框线加刻度、
   未经要求把默认实心符号改成空心、组合图写子图题、把子图题式编号当默认、位图贴字母。
【导出】PNG（dpi=300, bbox_inches='tight'）+ PDF（pdf.fonttype=42），最后 plt.close(fig)。
【本次任务】
  数据：___
  图型：___
  布局与 figsize：___
  轴范围 / 主刻度间隔：___
  配色循环：___
  符号外观：___
  面板编号风格 / 位置：___
  标注 / 图例位置：___
【交付】单文件可运行代码 + 关键参数中文注释 + 指出改哪一行可以换数据、切框线模式或切符号外观。
```

## B. 短版｜日常快速

```text
matplotlib 面向对象 API，Origin 经典风格：先 apply_origin_style()；
左/下是真坐标轴（1.0pt，刻度朝内，主 6pt、次 3pt，次刻度由 origin_axes 自动生成），
上/右只画框线不画刻度（box 可开关，默认封闭框），无网格；
细实线 1.2pt + 默认彩色实心符号（填充=边=线色，mew=0.8，ms=7.5；空心等用 symbol_style），
默认 classic 配色（apply_origin_style(palette='colorblind'|'tableau'|'tab10') 可切换内置循环，
禁止用 plt.style.use('seaborn-...') 覆盖其它样式）；需要符号断线时用 line_with_symbol_gap；
图例无边框，轴标题带单位，Times New Roman + 宋体 11.5pt，margin=0，
组合图默认不写子图题、用 compact_layout(fig) 收紧上下行间距、
用 label_panels 标粗体小写 a,b,c…（左上角外侧），
导出 300dpi PNG + PDF（bbox_inches='tight'）。双 Y 轴使用 origin_twinx()。
数据/图型：______
```

## C. 一句话开关

| 需求 | 追加一句 |
|---|---|
| 默认封闭框 | “用 `origin_axes(ax, box=True)`，上/右只有框线” |
| 开放框 | “用 `origin_axes(ax, box=False)`，只保留左/下轴线” |
| 四边刻度 | “用 `origin_axes(ax, box=True, opposite_ticks=True)`（All Axes On）” |
| 默认实心符号 | “实心同色符号（默认）：`**symbol_style('solid', color)`，mew=0.8” |
| 空心符号 | “改用 `**symbol_style('hollow', color)`，mfc='none'、mew=1.1” |
| 彩填黑边 | “用 `**symbol_style('blackedge', color)`，mew=0.8，形状区分” |
| 密集散点 | “用 `symbol_style('halo', color)` 或 scatter：`s=ms**2, edgecolors='white', linewidths=0.6`” |
| 浅填深边 | “用 `**symbol_style('lightfill', color)`” |
| 两组对照 | “用 `**symbol_style('half', color)`（fillstyle='left'/'right'）” |
| 符号断线 | “用 `line_with_symbol_gap(ax, x, y, color, ms=...)`，gap≈ms×20%” |
| 双 Y 轴 | “右轴用 `origin_twinx(ax, color='#FF0000', log=True/False)`” |
| 配色方案 | “用 `apply_origin_style(palette='colorblind')`（可选 classic/colorblind/tableau/tab10）” |
| 已加载后换配色 | “用 `use_palette('tableau')`；不要用 `plt.style.use('seaborn-...')` 整体覆盖” |
| 柱状图类别轴 | “调用 `origin_axes(ax)` 后再调用 `origin_category_axis(ax)`” |
| 色标 | “用 `origin_colorbar(mappable, fig, ax, label=...)`” |
| 默认组图/紧凑行距 | “调用 `compact_layout(fig)`，不写子图题，只用左上角编号；上下行间距紧凑” |
| 面板编号 | “用 `label_panels(fig, axs, style='nature', loc='outer')`，不要子图题” |
| 括号编号 | “用 `label_panels(fig, axs, style='paren', loc='outer')`” |
| 面板内小编号 | “用 `inner_label(ax, 'ii')`” |
| 子图题式编号（可选） | “仅本次改用 `label_panels(fig, axs, loc='title')` 或手动 `ax.set_title`” |
| 全中文期刊 | “调用 `use_chinese()`；若混排出现方框，改 `use_chinese(single_font=True)` 或 `cn_tick_font(ax)`” |

## D. 通用验收清单

- 上/右是否干净无刻度，只有一条与轴线同宽同色的框线
- 左/下次刻度是否存在，且长度为主刻度的一半（3pt vs 6pt）
- 刻度是否朝内，刻度标签是否只在左/下
- 是否有网格、背景色、阴影残留
- 配色是否为 classic（除非明确指定其它内置方案）；切换是否通过 `apply_origin_style(palette=...)` / `use_palette()`，未整体覆盖其它样式
- 默认符号是否为彩色实心（填充=边=线色）；只有要求空心时才是空心
- 三角/菱形是否加大 1–1.5pt；符号 zorder 是否高于线与误差棒
- scatter 是否使用 `s=ms**2`；误差棒是否被符号遮挡
- 要求符号断线时是否调用 `line_with_symbol_gap()`，调用前是否已固定坐标范围
- 默认组图是否没有子图题；面板编号是否为粗体无衬线、位于左上角外侧且未被裁切
- 默认组图是否调用 `compact_layout(fig)`，上下行间距紧凑，无多余空白且编号不压行
- 子图题式编号（`set_title` / `loc='title'`）是否仅在明确要求时使用
- 面板内参数文字是否为 `ax.text(..., transform=ax.transAxes)`；子编号是否为 i/ii/iii
- 图例是否无边框、是否贴角落且不遮挡数据
- 中文是否正常显示、负号是否正常（`axes.unicode_minus=False`）
- 轴端点是否取整、数据区是否无多余留白
- PNG 是否为 300dpi，PDF 文字是否可选中（`pdf.fonttype=42`）

## E. 完整示例提示词

- [`example_prompts.md`](example_prompts.md)：图 A（单轴折线）、图 C（2×2 多面板）、
  图 E（六种符号外观）、图 G（3+4 不规则组合图）、图 H（四种内置配色循环对比）
  的完整可复制提示词。
- [`prompts/glossary.md`](glossary.md)：画布/面板、坐标轴、刻度、符号、配色、字体、导出等术语解释，
  以及常用调整的中文说法与对应 API 速查表。
