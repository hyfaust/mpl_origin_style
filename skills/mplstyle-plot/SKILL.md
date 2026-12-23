---
name: mplstyle-plot
description: 交互式 Origin 风格 Matplotlib 绘图。通过宿主提供的提问/表单能力收集团数据来源、图型、配色、框线、符号、语言、面板编号与导出参数（每项提供选项并标注默认值），使用随 skill 打包的 origin_style.py / origin.mplstyle 生成、运行并检查独立绘图脚本。Works in any Agent Skills-compatible tool; no need to move the whole project repository. Use for mplstyle 绘图、Origin 风格画图、交互式绘图, or plot with origin.mplstyle / origin_style.py.
---

# Interactive Origin mplstyle plotting

这是一个可独立迁移的 Agent Skill。**所需运行文件全部打包在当前 skill 目录内**，用户只需要
把整个 `mplstyle-plot/` 目录复制到目标 agent 的 skills 目录，不需要移动本项目的完整目录。

```text
mplstyle-plot/
├── SKILL.md                       # 本文件
├── origin_style.py                # 随 skill 打包的 Origin 风格辅助函数
├── origin.mplstyle                # 随 skill 打包的基础 rcParams
├── palettes/                      # classic / colorblind / tableau / tab10
├── examples/                      # 各图型的参考实现（只在 skill 内）
├── requirements.txt               # matplotlib>=3.6, numpy>=1.23
└── references/
    ├── parameter-form.md          # 参数定义、默认值、通用提问方式
    ├── recipes.md                 # 数据加载、刻度、符号、图型与输出配方
    └── glossary.md                # 绘图术语与调整用语
```

## 路径约定

- 设 `SKILL_DIR` 为包含本 `SKILL.md` 的目录（由宿主传入的 skill 路径确定）。
- 调用者的工作目录是用户自己的项目；**不要**假设用户目录里有 `origin_style.py`、
  `examples/` 或 `prompts/`，也不要把整个项目复制到用户目录。
- 代码引用一律使用本 skill 内的相对文件：
  - `origin_style.py`
  - `origin.mplstyle`
  - `palettes/`
  - `examples/fig_*.py`
  - `references/recipes.md`、`references/glossary.md`、`references/parameter-form.md`
- 生成脚本时把 `SKILL_DIR` 的绝对路径写入脚本并加入 `sys.path`，以便从用户工作目录
  直接运行。若用户之后移动了 skill 目录，重新生成脚本即可。
- 若运行环境缺少依赖，按 skill 内的 `requirements.txt` 安装：
  `pip install -r "<SKILL_DIR>/requirements.txt"`。

## 工作流

### 1. 交互式收集参数

先读取 `references/parameter-form.md`，使用其中的字段、选项和默认值。

- 如果宿主提供结构化提问/表单工具（例如 `ask`、`AskUserQuestion`、
  `request_user_input` 等），把参数定义映射到该工具；每项提供选项并预选默认值。
- 如果宿主没有结构化提问工具，就在回复中用精简编号列表询问，或让用户直接回复
  一行参数（模板见 `parameter-form.md` 的“文本回退”）。
- 如果当前环境没有交互能力，直接采用默认值或用户已给出的参数，不要阻塞，并在最终回复中
  说明采用了哪些默认值。
- 用户已经在初始消息中给出的参数要预选/预填；其余保持默认，让用户确认或修改。
- 只有必要时才追加简短追问：
  - `data_source=file` 但没有路径：询问文件路径；
  - `data_source=inline`：询问 CSV/TSV 文本或 JSON 数组；
  - `plot_type=composite`：询问布局（默认 2×2）；
  - 文件列含义无法自动判断：询问 x 列和 y 列。

**直接提交默认值应能生成一张可检查的图**。参数默认值见下表；完整选项见
`references/parameter-form.md`。

| 字段 | 默认值 |
|---|---|
| `data_source` | `demo`（内置示例数据） |
| `plot_type` | `line`（折线图 + 符号） |
| `palette` | `classic` |
| `frame_mode` | `closed`（上/右仅框线、无刻度） |
| `symbol_style` | `solid`（彩色实心） |
| `gap_mode` | `continuous`（连续连线） |
| `language` | `en` |
| `panel_labels` | `auto`（单图无编号，组合图 `nature`） |
| `x_label` / `y_label` | 留空按图型自动 |
| `export` | `both`（PNG + PDF） |
| `output_dir` | `mplstyle_output`（相对用户工作目录） |
| `file_stem` | `origin_plot` |

### 2. 生成独立脚本

先读取 `references/recipes.md`，并参考本 skill 内的 `examples/`：

| `plot_type` | 代码参考 |
|---|---|
| `line` | `examples/fig_a_line.py` |
| `scatter`、`bar`、`histogram`、双 Y | `examples/fig_c_multipanel.py` |
| 符号外观 | `examples/fig_e_symbol_styles.py` |
| `gap_mode=gap` | `examples/fig_f_symbol_gap.py` |
| `composite` 3+4 不规则布局 | `examples/fig_g_composite_panels.py` |
| 配色循环 | `examples/fig_h_palettes.py` |
| 中文标签 | `examples/fig_d_chinese.py` |

这些 examples 是**代码模板**，不要直接运行它们；按用户参数改写后保存到输出目录。

生成规则：

- 脚本路径：`<cwd>/<output_dir>/<file_stem>.py`（默认 `mplstyle_output/origin_plot.py`）。
- 图片路径：同目录下 `<file_stem>.png` / `<file_stem>.pdf`。
- 自动创建输出目录；输出目录使用用户工作目录，不要写入 skill 目录。
- 脚本头部：
  ```python
  import sys
  from pathlib import Path

  SKILL_DIR = Path(r"<absolute path to SKILL_DIR>")
  if str(SKILL_DIR) not in sys.path:
      sys.path.insert(0, str(SKILL_DIR))
  ```
  随后从 `origin_style` 导入所需函数；脚本必须能单独运行。
- 首行配置 `matplotlib.use("Agg")`，再导入 `matplotlib.pyplot`。
- 先调用 `apply_origin_style(palette=palette)`（默认 `classic`）。中文模式在其后调用
  `use_chinese(single_font=(language == "zh_single"))`。不要用其他 `plt.style.use(...)`
  覆盖整套样式；切换配色只用 `apply_origin_style(palette=...)` 或 `use_palette(...)`。
- 框线：`closed` → `origin_axes(ax, box=True, opposite_ticks=False)`；
  `open` → `origin_axes(ax, box=False)`；`all_axes` → `origin_axes(ax, box=True, opposite_ticks=True)`。
- 符号：使用 `symbol_style(kind, color, ms=..., mew=...)`；默认 `solid`、`ms=7.5`、
  `mew=0.8`；三角/菱形 `ms` 加 1–1.5pt。需要颜色时从
  `mpl.rcParams["axes.prop_cycle"].by_key()["color"]` 取当前配色，不要硬编码 tab10。
- 连线：`continuous` 用普通 `ax.plot`；`gap` 用 `line_with_symbol_gap()`，必须在最终
  `xlim`/`ylim` 与布局确定后调用（当前 helper 固定画实心符号）；`none` 用
  `linestyle="none"` 只画符号。
- 轴：用 `MultipleLocator` 显式设置主刻度（≤8 个），显式 `set_xlim`/`set_ylim` 取整。
  数据区默认无额外留白（`axes.xmargin = axes.ymargin = 0`）。要 5% 余量时用
  `ax.margins(x=0.05, y=0.05, tight=False)` 并放在刻度设置之后；不要和显式
  `set_xlim`/`set_ylim` 混用。
- 柱状图和类别轴调用 `origin_category_axis(ax)`；直方图不使用类别轴；双 Y 轴用
  `origin_twinx(ax, color=..., log=...)`。
- 组图默认**不写子图题**；设置布局后调用 `compact_layout(fig)`；组合图用
  `label_panels(fig, axes, style=..., loc="outer")`，默认 `nature`。不要把 colorbar、
  inset 或 twin Axes 传给 `label_panels`。子图题式编号仅在用户明确要求时使用。
- 导出：PNG `dpi=300, bbox_inches="tight"`；PDF 使用 `pdf.fonttype=42`（样式已设）；
  最后 `plt.close(fig)`；脚本打印生成的图片路径。

### 3. 运行与检查

1. 在用户工作目录运行 `python <output_dir>/<file_stem>.py`（设置合理超时），检查退出码与
   报错。
2. 用可用的图像查看/读取能力打开生成的 PNG 检查：
   - 上/右只有框线，无刻度、无标签；
   - 左/下有朝内主刻度 6pt、次刻度 3pt；
   - 无网格；符号外观与 `symbol_style` 一致；
   - 图例、轴标签、面板字母不裁切；中文无缺字方框、负号正常；
   - 数据区范围取整、无多余留白。
3. 有问题就修改脚本并重跑，直到通过。若缺少中文字体，提示已使用回退字体或建议
   `single_font=True` / 安装宋体。

### 4. 最终回复

简短报告：

- 脚本路径与图片路径；
- 使用的参数（数据来源、图型、配色、框线、符号、连线、语言、面板编号、导出）；
- 使用了哪些默认值；
- 数据文件、字体或 `gap` 等限制/假设。不要静默改变用户选择。

## 修改已有图 / 后续调整

如果用户要求修改已有脚本或图片，先读取目标脚本，按 `references/parameter-form.md`
的风格只询问需要改动的项（当前值预选，建议值标注为“默认”），再修改并重跑。

常用映射：

- 配色：`apply_origin_style(palette=...)` / `use_palette(...)`
- 框线：`origin_axes(..., box=..., opposite_ticks=...)`
- 符号：`symbol_style(...)` 六种外观；密集点可改 `halo` 或空心
- 断线：`line_with_symbol_gap()`；改坐标范围或 figsize 后重新调用
- 留白：`ax.margins(x=..., y=..., tight=False)`，或显式 `set_xlim`/`set_ylim`
- 组合图：`compact_layout()`、`label_panels()`、`inner_label()`；默认无子图题
- 术语与中文说法：`references/glossary.md`

修改后重新运行脚本并检查图片，报告改动与验证结果。
