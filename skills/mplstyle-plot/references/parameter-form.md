# 绘图参数表单定义

本文件定义 `mplstyle-plot` 需要收集的参数。**每个字段都列出选项与默认值**；宿主有结构化
提问/表单工具时按字段映射，没有时使用“文本回退”，不要要求用户写长提示词。

## 字段定义

| 字段 | 问题 | 选项（默认加粗） | 默认值 |
|---|---|---|---|
| `data_source` | 数据来源 | demo（**内置示例数据**）、file（CSV/TSV/JSON）、inline（粘贴数据） | `demo` |
| `data_file` | 文件路径（仅 file） | 自由文本 | 空 |
| `plot_type` | 图型 | line（**折线图+符号**）、scatter（散点拟合）、bar（柱状图）、histogram（直方图+正态）、composite（多面板组合） | `line` |
| `palette` | 配色循环 | classic（**默认**）、colorblind、tableau、tab10 | `classic` |
| `frame_mode` | 框线与刻度 | closed（**封闭框：上/右无刻度**）、open（开放框）、all_axes（四边刻度） | `closed` |
| `symbol_style` | 符号外观 | solid（**彩色实心**）、hollow（空心）、blackedge（彩填黑边）、halo（彩填白边）、lightfill（浅填深边）、half（半填充） | `solid` |
| `gap_mode` | 连线与符号间隙 | continuous（**连续连线**）、gap（Origin Gap to Symbol）、none（只画符号） | `continuous` |
| `language` | 标签语言与字体 | en（**英文 Times**）、zh（中文混排）、zh_single（单字体 SimSun） | `en` |
| `panel_labels` | 面板编号 | auto（**单图无编号，组合图 nature**）、none、nature、science、paren | `auto` |
| `x_label` | X 轴标题 | 留空按图型自动 | 自动 |
| `y_label` | Y 轴标题 | 留空按图型自动 | 自动 |
| `legend_labels` | 图例 / 数据列名 | 逗号分隔；留空自动 | 自动 |
| `title` | 图标题 | 留空不显示 | 不显示 |
| `export` | 导出格式 | both（**PNG + PDF**）、png、pdf | `both` |
| `output_dir` | 输出目录（相对用户工作目录） | 自由文本 | `mplstyle_output` |
| `file_stem` | 文件名前缀 | 自由文本 | `origin_plot` |

### 条件追问

- `data_source=file` 且 `data_file` 为空：询问文件路径（必填）。
- `data_source=inline`：询问 CSV/TSV 文本或 JSON 数组。
- `plot_type=composite`：

  | 字段 | 选项（默认加粗） | 默认值 |
  |---|---|---|
  | `composite_layout` | 2x2（**2×2 四面板**）、1x2（横向双面板）、2x1（纵向双面板）、3+4（不规则七面板） | `2x2` |
  | `composite_panels` | 逗号分隔的面板内容；留空按布局默认 | 空 |

- 文件无法判断 x/y 列：询问列名或列索引。

## 文本回退（无结构化表单工具时）

在回复中给出一个精简列表，或让用户直接复制一行模板修改：

```text
数据来源=demo（示例数据）| file | inline
图型=line（默认）| scatter | bar | histogram | composite
配色=classic（默认）| colorblind | tableau | tab10
框线=closed（默认）| open | all_axes
符号=solid（默认）| hollow | blackedge | halo | lightfill | half
连线=continuous（默认）| gap | none
语言=en（默认）| zh | zh_single
面板编号=auto（默认）| none | nature | science | paren
X轴标题=留空自动；Y轴标题=留空自动；图例=留空自动；标题=留空不显示
导出=both（默认）| png | pdf；输出目录=mplstyle_output；文件名=origin_plot
```

也可以只回复改动项，例如：`配色=colorblind，符号=hollow，文件名=test`；未回复项使用默认值。
如果用户直接说“默认/直接生成”，不要继续追问，使用全部默认值。

## 可选 HTML 表单（支持 HTML form 的宿主，例如 OMP `ask`）

仅当宿主提供可接收 HTML `<form>` 的提问工具时使用；其它工具改用上面的字段定义。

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
<label>输出目录（默认 mplstyle_output）
<input type="text" name="output_dir" value="mplstyle_output"></label>
<label>文件名前缀（默认 origin_plot）
<input type="text" name="file_stem" value="origin_plot"></label>
</fieldset>
</form>
```

## 组合图布局追问（支持 HTML form 时）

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
