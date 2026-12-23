# 示例绘图提示词

本文件是 [`origin_plot_prompt.md`](origin_plot_prompt.md) 的实战配套：为项目中的几个示例图
提供可直接复制给 AI 的完整提示词。每个提示词都按长版模板填写了【本次任务】，展示如何把
数据、图型、布局、轴范围、配色、符号、面板编号和输出文件名说清楚。

使用方式：

1. 复制对应代码块发给 AI；
2. 把其中的数据、图型、坐标范围、输出文件名替换成自己的任务；
3. 通用规则以 [`origin_plot_prompt.md`](origin_plot_prompt.md) 为准，同时把
   `origin_style.py`、`origin.mplstyle` 与 `palettes/` 提供给 AI；
   术语和调整说法可查 [`glossary.md`](glossary.md)。

| 示例 | 展示重点 | 对应脚本 | 输出文件 |
|---|---|---|---|
| 图 A | 单轴折线图、标记抽稀、公式标注 | `examples/fig_a_line.py` | `figures/fig_a_line.{png,pdf}` |
| 图 C | 2×2 多面板、拟合参数表、柱状图、直方图、双 Y 轴 | `examples/fig_c_multipanel.py` | `figures/fig_c_multipanel.{png,pdf}` |
| 图 E | `symbol_style()` 六种符号外观 | `examples/fig_e_symbol_styles.py` | `figures/fig_e_symbol_styles.{png,pdf}` |
| 图 G | 3+4 不规则组合图、插图、图像面板、i–iv 小编号 | `examples/fig_g_composite_panels.py` | `figures/fig_g_composite_panels.{png,pdf}` |
| 图 H | 四种内置配色循环对比、色块柱与十六进制标签 | `examples/fig_h_palettes.py` | `figures/fig_h_palette_{name}.{png,pdf}` |

---

## 图 A｜单轴折线图

展示重点：最小可用单图、三组曲线、`markevery` 抽稀、`λ_max` 公式标注。

```text
【角色】科学绘图工程师，用 matplotlib 复刻 OriginLab 经典论文风格。
【先执行】在项目根目录导入并加载样式（默认 classic 配色）：
    import matplotlib.pyplot as plt
    from origin_style import apply_origin_style, origin_axes, ORIGIN_COLORS
    apply_origin_style()
【通用规则】
- 左/下是真坐标轴：1.0pt 轴线、朝内主刻度 6pt / 次刻度 3pt、标签只在左/下；
  上/右只画同宽同色框线，不画刻度、不写标签；调用 origin_axes(ax, box=True)。
- 数据区不留白：显式设置 xlim/ylim；主刻度用 MultipleLocator 指定且 ≤ 8 个；
  无网格、无背景色、无总标题、无子图题。
- 默认彩色实心符号：symbol_style('solid', color)，符号 zorder 高于线。
- 字体 Times New Roman + 宋体，公式 mathtext.fontset='stix'；轴标题格式“名称 (单位)”；
  图例无边框并贴角落。
- 导出 PNG(dpi=300) 与 PDF(pdf.fonttype=42)，bbox_inches='tight'；最后 plt.close(fig)。
【本次任务】
  数据：生成波长 x = np.linspace(300, 700, 81)，单位为 nm。三条吸光度曲线：
    y_a = 0.85*exp(-0.5*((x-420)/55)**2) + 0.22*exp(-0.5*((x-610)/35)**2)
    y_b = 0.65*exp(-0.5*((x-445)/50)**2) + 0.16
          + 0.10*exp(-0.5*((x-620)/45)**2)
    y_c = 0.50*exp(-0.5*((x-470)/65)**2) + 0.12
          + 0.08*exp(-0.5*((x-590)/40)**2)
  图型：单轴折线图，三条曲线分别使用 ORIGIN_COLORS[0] / [1] / [2]，
    标记 o / s / ^，markevery=8，线宽 1.2，符号为实心；图例 Sample A / B / C。
  布局与 figsize：figsize=(5.2, 3.9)，单 Axes；fig.tight_layout(pad=0.4)。
  轴范围 / 刻度：xlim=(300, 700)，ylim=(0.0, 1.0)；
    x 主刻度间距 100，y 主刻度间距 0.2；xlabel 为 "Wavelength (nm)"，
    ylabel 为 "Absorbance (a.u.)"。
  标注 / 图例：在 y_a 峰值处添加箭头注释：
    文本 r"$\lambda_{\mathrm{max}} = 420\ \mathrm{nm}$"，
    xy=(峰值 x, 峰值 y)，xytext=(310, 0.95)，ha='left'，va='top'，箭头 arrowstyle='->'；
    图例 loc='upper right'。
  输出：figures/fig_a_line.png 与 figures/fig_a_line.pdf。
【交付】单文件可运行代码 + 关键参数中文注释；注明更换数据数组的位置。
```

---

## 图 C｜2×2 多面板综合图

展示重点：`compact_layout()`、`label_panels()`、拟合参数表、分组柱、直方图与双 Y 轴。

```text
【角色】科学绘图工程师，用 matplotlib 复刻 OriginLab 经典论文风格。
【先执行】
    import matplotlib.pyplot as plt
    from origin_style import (
        apply_origin_style, origin_axes, origin_category_axis, origin_twinx,
        compact_layout, label_panels, ORIGIN_COLORS,
    )
    apply_origin_style()
【通用规则】
- 左/下是真坐标轴（1.0pt，刻度朝内，主 6pt / 次 3pt，标签只在左/下）；
  上/右只画同宽同色框线，无刻度无标签；无网格、无背景色。
- 默认彩色实心符号；scatter 使用 s=ms**2、edgecolors='face'；
  柱状图实心填充 + 黑描边 0.8pt + 黑色误差棒 capsize=3。
- 组合图默认不写子图题，使用 compact_layout(fig) 收紧行距，
  用 label_panels(fig, axes, style='nature', loc='outer') 在左上角外侧标注 a–d。
- 字体 Times New Roman + 宋体，公式 STIX；轴标题格式“名称 (单位)”；图例无边框贴角落。
- 导出 PNG(dpi=300) + PDF(pdf.fonttype=42)，bbox_inches='tight'；最后 plt.close(fig)。
【本次任务】
  数据：使用 np.random.default_rng(7) 生成随机数。
  图型：2x2 多面板；figsize=(10.4, 7.8)，用 plt.subplots(2, 2) 创建 axes，
    紧接 compact_layout(fig)。四个面板如下：
  (a) 散点 + 线性拟合 + 参数表：
    x = np.linspace(2, 20, 24)；y = 3.5 + 2.4*x + normal(0, 2.2)；
    用 np.polyfit 求斜率和截距并画拟合线；散点为实心圆，颜色 ORIGIN_COLORS[0]，
    标为 "Experimental"；拟合线颜色 ORIGIN_COLORS[1]，标 "Linear fit"。
    xlim=(0, 22)，ylim=(0, 60)，主刻度间距 x=5、y=10；图例 loc='lower right'。
    左上角放白底黑框参数表（boxstyle='square,pad=0.35'，facecolor='white'，
    edgecolor='black'，linewidth=0.8，fontsize=9.8，linespacing=1.35），内容为
    Linear fit / Intercept / Slope / Pearson's r / Adj. R-Square。
  (b) 分组柱状图 + 误差棒：
    类别 A/B/C/D；Series 1 均值 [42, 52, 47.5, 58]、误差 [3.5, 4.0, 3.0, 4.5]；
    Series 2 均值 [36, 44.5, 53, 49]、误差 [2.8, 3.6, 4.2, 3.1]；
    柱宽 0.32，颜色 ORIGIN_COLORS[1] / [2]，黑边 0.8pt，黑色误差棒 capsize=3；
    xlim=(-0.6, 3.6)，ylim=(0, 70)，y 主刻度 10；调用 origin_axes(ax_b) 后再
    origin_category_axis(ax_b)；图例 loc='upper left'，ncol=2。
  (c) 直方图 + 正态曲线 + 统计文字：
    data = normal(0, 1, 1000)，18 个 bin，density=True，白色填充 + 黑边 0.8pt；
    用样本均值与标准差画正态 PDF（颜色 ORIGIN_COLORS[1]，lw=1.4，标 "Normal fit"）；
    xlim=(-4.5, 4.5)，ylim=(0, 0.46)，x 主刻度 1，y 主刻度 0.1；
    图例 loc='upper left'；右上角 ax.text 写 N / Mean / SD（fontsize=10，linespacing=1.35）。
  (d) 双 Y 轴：
    temperature = np.linspace(300, 500, 11)；
    conversion = 100 / (1 + exp(-(T-380)/28))；
    rate_constant = 1e-4 * exp((T-300)/50)。
    左轴画 conversion（黑色，实心圆，标 "Conversion"），xlim=(300, 500)，
    ylim=(0, 100)，x 主刻度 50、y 主刻度 20；
    调用 origin_twinx(ax_d, color="#FF0000", log=True) 创建右轴；
    右轴画 rate_constant（红色，实心方块，标 "Rate constant"），ylabel 为
    r"Rate constant (s$^{-1}$)"；合并左右轴图例，loc='lower right'。
  面板编号：label_panels(fig, axes, style='nature', loc='outer')。
  输出：figures/fig_c_multipanel.png 与 figures/fig_c_multipanel.pdf。
【交付】单文件可运行代码 + 关键参数中文注释；注明每个面板对应的数据段。
```

---

## 图 E｜六种符号外观对比

展示重点：`symbol_style()` 六种 `kind`、同一数据下比较符号填充/描边差异。

```text
【角色】科学绘图工程师，用 matplotlib 复刻 OriginLab 经典论文风格。
【先执行】
    import matplotlib.pyplot as plt
    from origin_style import (
        apply_origin_style, origin_axes, compact_layout, label_panels, symbol_style,
        ORIGIN_COLORS,
    )
    apply_origin_style()
【通用规则】
- 左/下是真坐标轴（1.0pt，朝内主 6pt / 次 3pt）；上/右只画框线无刻度；
  无网格、无背景色。
- 本图只用一个强调色 ORIGIN_COLORS[2]（蓝色），对比不同 symbol_style() 外观；
  symbol_style(kind, color, ms=8) 返回 plot 关键字参数，直接 ** 解包。
- 组合图默认无子图题，使用 compact_layout(fig)，用 label_panels 标注 a–f；
  每个面板内部左上角用 ax.text 写外观名称。
- 字体 Times New Roman + 宋体；图例/轴标题风格遵循项目样式。
- 导出 PNG(dpi=300) + PDF(pdf.fonttype=42)，bbox_inches='tight'；最后 plt.close(fig)。
【本次任务】
  数据：rng = np.random.default_rng(5)；x = np.arange(0, 10.1, 1.0)；
    y = 62*(1 - exp(-0.35*x)) + rng.normal(0, 1.5, x.size)。
  图型：2x3 面板；figsize=(9.8, 5.4)，plt.subplots(2, 3)，紧接 compact_layout(fig)。
    每个面板画同一组 x/y 折线，marker='o'，ms=8，color=ORIGIN_COLORS[2]，lw=1.2，
    但分别使用以下 symbol_style kind，面板内文字写对应名称：
      hollow (classic) / solid (default) / colour fill + black edge /
      colour fill + white halo / half fill / light fill + dark edge
    对应 kind 顺序：hollow, solid, blackedge, halo, half, lightfill。
    符号 zorder=3，**symbol_style(kind, color, ms=8)。
  轴范围 / 刻度：每个面板 xlim=(0, 10)，ylim=(0, 70)；
    x 主刻度间距 2，y 主刻度间距 10；xlabel 为 "Time (min)"，
    ylabel 为 "Conversion (%)"；调用 origin_axes(ax)。
  面板标注：每个面板左上角 ax.text(0.04, 0.95, 名称, transform=ax.transAxes,
    ha='left', va='top', fontsize=10)；最后 label_panels(fig, axes)。
  输出：figures/fig_e_symbol_styles.png 与 figures/fig_e_symbol_styles.pdf。
【交付】单文件可运行代码；注明切换 kind 的位置。
```

---

## 图 G｜3+4 不规则组合图

展示重点：`subgridspec` 复杂布局、无子图题、面板编号、插图、图像面板与 i–iv 小编号。

```text
【角色】科学绘图工程师，用 matplotlib 复刻 OriginLab 经典论文风格。
【先执行】
    import matplotlib.pyplot as plt
    from origin_style import (
        apply_origin_style, origin_axes, origin_category_axis, origin_twinx,
        compact_layout, label_panels, inner_label, ORIGIN_COLORS,
    )
    apply_origin_style()
【通用规则】
- 左/下是真坐标轴（1.0pt，朝内主 6pt / 次 3pt，标签只在左/下）；
  上/右只画框线无刻度；无网格、无背景色。
- 默认彩色实心符号；散点用 s=7.5**2、edgecolors='face'；
  柱状图黑边 0.8pt + 黑色误差棒 capsize=3。
- 组合图默认不写子图题；使用 compact_layout(fig) 与
  label_panels(fig, axs, style='nature', loc='outer', fontsize=12)。
- 字体 Times New Roman + 宋体；公式 STIX；轴标题格式“名称 (单位)”；图例无边框贴角落。
- 导出 PNG(dpi=300) + PDF(pdf.fonttype=42)，bbox_inches='tight'；最后 plt.close(fig)。
【本次任务】
  布局与 figsize：figsize=(11.8, 6.4)，fig = plt.figure(figsize=...) 后立即
    compact_layout(fig)；用 add_gridspec(2, 1, height_ratios=[1.0, 1.15])，
    顶部 subgridspec(1, 3, width_ratios=[1.0, 1.15, 1.20])，
    底部 subgridspec(1, 4, width_ratios=[1.25, 1.0, 1.0, 1.0])；
    创建 3+4 共 7 个 Axes，按顺序编号 a–g。
  数据与图型（rng = np.random.default_rng(12)）：
  (a) 三条充放电曲线：x_cap = linspace(0, 14, 8)，电流 [10, 100, 200] μA，
      voltage = 1.8 - 0.04*x_cap - (0.0005*current)*sqrt(x_cap)；
      颜色 ORIGIN_COLORS[0..2]，marker='o'，标签 f"{current} μA"；
      xlim=(0,14)，ylim=(0.6,2.0)，主刻度 2 / 0.5；
      xlabel "Capacity (μAh)"，ylabel "Voltage (V)"；图例 upper right，fontsize=8.5。
  (b) 对数纵轴：T = linspace(300, 400, 9)，
      rate = 2e-4*exp((T-300)/35)；颜色 ORIGIN_COLORS[1]，marker='^'，ms=8.5；
      设置 yscale('log')；xlim=(300,400)，ylim=(1e-4,5e-3)，x 主刻度 25；
      xlabel "Temperature (K)"，ylabel r"Rate constant (s$^{-1}$)"。
  (c) 长循环：cycles = arange(0, 401, 25)，
      retention = 100*exp(-cycles/2500) + rng.normal(0, 0.25, cycles.size)；
      单条黑色实心圆曲线；xlim=(0,400)，ylim=(60,105)，主刻度 100/10；
      ax.text(0.50, 0.92, "Current: 100 μA", transform=ax.transAxes,
      ha='center', va='top', fontsize=9)。
      在该面板内嵌 inset_axes([0.52, 0.21, 0.42, 0.30])：x_in = linspace(0, 10, 6)，
      画 1.8-0.06*x_in（蓝）与 1.7-0.06*x_in（红），marker='s'，ms=4；
      插图 xlim=(0,10)，ylim=(1.0,1.9)，xticks [0,5,10]，yticks [1.2,1.5,1.8]，
      xlabel "Capacity (μAh)"，fontsize=7；调用 origin_axes(ax_in) 并把刻度字号缩小。
  (d) 图像面板：关闭坐标轴（set_axis_off），生成 200x200 灰阶合成图像并
      imshow(..., cmap='gray', vmin=0, vmax=1, aspect='auto')；
      用 inner_label(ax_d, t, x=..., y=..., fontsize=10) 标注 i/ii/iii/iv，
      位置分别为 (0.04,0.96)、(0.54,0.96)、(0.04,0.46)、(0.54,0.46)。
  (e) 双 Y 轴：T = linspace(300, 500, 9)，
      conversion = 100/(1+exp(-(T-390)/28))，rate = 2e-4*exp((T-300)/45)；
      左轴画 conversion（黑色实心圆）；xlim=(300,500)，ylim=(0,100)，
      主刻度 50/25；调用 origin_twinx(ax_e, color="#FF0000", log=True)，
      右轴画 rate（红色实心方块），ylabel r"Rate (s$^{-1}$)"；
      合并图例 lower right，fontsize=8。
  (f) 分组柱：类别 A–D；Series 1 均值 [42,52,48,58]、误差 [3.5,4.0,3.0,4.5]；
      Series 2 均值 [36,45,53,49]、误差 [2.8,3.6,4.2,3.1]；
      柱宽 0.34，颜色 ORIGIN_COLORS[1]/[2]，黑边 0.8pt，黑色误差棒 capsize=3；
      xlim=(-0.6,3.6)，ylim=(0,85)，y 主刻度 20；origin_axes 后调用
      origin_category_axis；图例 upper left，fontsize=8。
  (g) 散点 + 拟合：x = linspace(2,20,24)，
      y = 3.5 + 2.4*x + rng.normal(0,2.2,x.size)；scatter 用 s=7.5**2、
      c=ORIGIN_COLORS[2]、edgecolors='face'、linewidths=0.8、zorder=3、label="Data"；
      拟合线颜色 ORIGIN_COLORS[1]、lw=1.2、label="Linear fit"；
      xlim=(0,22)，ylim=(0,60)，主刻度 10/20；图例 lower right，fontsize=8。
  面板编号：label_panels(fig, axs, style='nature', loc='outer', fontsize=12)。
  输出：figures/fig_g_composite_panels.png 与 figures/fig_g_composite_panels.pdf。
【交付】单文件可运行代码 + 关键参数中文注释；注明面板布局与数据段。
```

---

## 图 H｜四种内置配色循环对比

展示重点：使用 `PALETTE_NAMES` / `use_palette()` 循环渲染，禁止整体覆盖样式；每张图用
两块面板同时展示线色和完整调色板。

```text
【角色】科学绘图工程师，用 matplotlib 复刻 OriginLab 经典论文风格。
【先执行】
    import matplotlib as mpl
    import matplotlib.pyplot as plt
    from origin_style import (
        apply_origin_style, use_palette, PALETTE_NAMES,
        origin_axes, origin_category_axis, symbol_style,
        compact_layout, label_panels, ORIGIN_MARKERS,
    )
    apply_origin_style()
【通用规则】
- 默认 classic；本任务需要依次展示四个内置配色方案：
  classic / colorblind / tableau / tab10。每个方案只调用 use_palette(name)，
  不要用 plt.style.use('seaborn-...') 整体覆盖 Origin 样式。
- 从 mpl.rcParams['axes.prop_cycle'].by_key()['color'] 读取当前循环颜色；
  符号默认实心，用 symbol_style('solid', color, ms=6.0, mew=0.7)。
- 布局为 1x2 面板：每个配色单独一张图；无子图题，用
  compact_layout(fig, w_pad=0.12, h_pad=0.14, wspace=0.03, hspace=0.03)
  与 label_panels(fig, [ax_lines, ax_bars], style='nature', loc='outer')。
- 左/下真轴、上/右纯框线、无网格；导出 PNG(dpi=300) + PDF(pdf.fonttype=42)，
  bbox_inches='tight'；最后 plt.close(fig)。
【本次任务】
  数据：x = linspace(0, 10, 9)；对 i = 0..5 生成
    y = 5.0 + 8.5*i + 1.8*sin(0.7*x + 0.6*i) + 0.8*x。
  每张图布局：figsize=(10.2, 4.0)，plt.subplots(1, 2)，紧接上述 compact_layout。
  (a) 折线面板：
    画 6 条实心符号折线，颜色取当前配色前 6 色，marker 按
    ORIGIN_MARKERS[i % len(ORIGIN_MARKERS)] 轮换，markevery=2，lw=1.2，
    label=f"Series {i+1}"；**symbol_style('solid', color, ms=6.0, mew=0.7)。
    xlim=(0,10)，ylim=(0,100)，x 主刻度 2、y 主刻度 20；
    xlabel "Time (min)"，ylabel "Response (a.u.)"；图例 upper left、ncol=2、
    fontsize=8.0、handlelength=1.6、columnspacing=1.0；
    面板右上角 ax.text(0.97, 0.96, 方案说明, transform=ax.transAxes, ha='right',
    va='top', fontsize=9)，说明中写清配色名和色数：
    classic (Origin, 10 colours) / colorblind (seaborn, 6 colours) /
    tableau (colorblind10, 10 colours) / tab10 (Matplotlib, 10 colours)。
  (b) 调色板柱状面板：
    令 count = len(colors)；取高度表 [42, 58, 51, 67, 74, 63, 70, 55, 61, 49]
    的前 count 项；
    bar 使用当前配色的全部颜色，edgecolor='black'、linewidth=0.8；
    每根柱内靠近底部写旋转 90° 的十六进制色值（fontsize=6.5），
    根据颜色亮度选择白色或黑色文字以保证可读；
    xlim=(-0.6, count-0.4)，ylim=(0, 85)，y 主刻度 20；
    xticks 标为 1..count；xlabel "Palette index"，ylabel "Example value (a.u.)"；
    origin_axes(ax_bars) 后调用 origin_category_axis(ax_bars)。
  循环与输出：for name in PALETTE_NAMES:
      use_palette(name)，创建上述图，保存为
      figures/fig_h_palette_{name}.png 与 figures/fig_h_palette_{name}.pdf；
    结束后调用 use_palette('classic') 恢复默认。
【交付】单文件可运行代码 + 关键参数中文注释；注明增加新配色时应修改的映射。
```
