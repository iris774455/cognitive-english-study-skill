# 视觉引擎、Word 排版与 Anki 打包工程规格

> 上位约束来源: ../../../grounding/cognitive-english-study-domain-visual-pedagogy.md

## 1. 开放白底几何绘图规格（`scripts/schema_primitives.py` & `scripts/schema_templates.py`）
- **画布与色彩**：纯白背景 `#FFFFFF`；禁用灰底大框套小圆角卡片。语义色板由 `PALETTE` 锁死（`navy #1E3A5F`、`blue #1D4ED8`、`teal #0F766E`、`amber #B45309`、`coral #C8553D`、`red #B91C1C`、`purple #6D28D9`、`grey_fill #F8FAFC`）。
- **双尺度画布参数**：
  - Word 端总图：`11.0 × 5.2 in @ 300 dpi`（Mode A 可至 `11.4 × 5.4 in @ 300 dpi`）。
  - Anki 端微图（`anki_mode=True`）：`5.8 × 2.95 in @ 180 dpi`；字号与盒宽须适配小画布，多分支模板（如 `tpl_b03`）在 `anki_mode=True` 时仅保留目标项与 1 条灰底基准对照，避免文字拥挤与裁切。
- **符号与字体安全**：全局启用 `plt.rcParams["text.parse_math"] = False` 与 `axes.unicode_minus = False`，防止金额符号 `$` 触发数学模式；自动设置可写 `MPLCONFIGDIR` 临时缓存目录；字体采用多字体族链表回退（CJK 主字体 `Noto Sans CJK SC` / Windows `Microsoft YaHei` / macOS `PingFang SC` 串联 `Segoe UI Symbol` 与 `DejaVu Sans`），避免单文件字体锁定导致 `✓`/`↔`/IPA 音标缺字。

## 2. 原书 PDF 高清裁剪规格
- 使用 **PyMuPDF (`fitz`)** 或 **`pypdfium2` + `PIL`** 以 `≥3.0×` 缩放比例渲染原书 PDF 局部区域（思维导图、总表、具象实物插图）。
- 裁剪后加细灰边框嵌入文档并附 `〔教材简称·单元/节·板块·P.页码〕` 四段码；单图目测确认无半行文字截断、无模糊。

## 3. Word 排版引擎规格（`scripts/docx_components.py`）
- **页面与自适应版心**：
  - Mode A（纵向 A4 `21.0cm × 29.7cm`）：左右边距 `0.85in`，可用宽度约 `6.55in`。
  - Mode B（横向 A4 `29.7cm × 21.0cm`）：左右边距 `0.65in`，可用宽度约 `10.39in`；`add_banner`、`add_section_bar`、`add_card_box`、`add_figure_with_caption` 未显式传 `width_in` 时须按当前 `doc` 页面方向自动适配版心宽度，避免横向页面出现 `6.55in` 窄盒。
- **字体、表格与文本底线**：自动探测系统可用 CJK 字体（`Noto Sans CJK SC` 不可用时回退至 `Microsoft YaHei` / `PingFang SC`），并显式写入 XML `w:rFonts`（含 `w:eastAsia`）防止 LibreOffice 渲染叠字或丢字；表头启用 `<w:tblHeader/>`，数据行启用 `<w:cantSplit/>`，`add_section_bar` 间隔段绑定 `keep_with_next=True` 防页底孤立；正文/表格字号不低于 `10pt`；`add_rich_runs` 与标题渲染须清洗 `**粗体**`、`` `代码` ``、`*斜体*` 与 `$$` 符号，确保成片零原始标记残留。
- **成片渲染复检**：使用 LibreOffice（Windows 下优先 `soffice.com`，配置独立临时 `-env:UserInstallation` 目录并输出到无冲突临时目录后拷贝）将 `.docx` 转为 PDF 并渲染逐页 PNG 进行目测。

## 4. Anki 打包与实境校验规格（`scripts/build_anki_apkg.py`）
- **11 字段 Schema**：`Term`、`Badges`、`Prompt`、`SchemaImage`、`CognitiveLogic`、`Etymology`、`Derivations`、`Synonyms`、`Collocations`、`Example`、`Source`。
- **夜间模式与移动端样式**：CSS 同时覆盖 `.nightMode`（Desktop/iOS）与 `.night_mode`（AnkiDroid），深色背景 `#1A1D24` + 文本 `#E5E7EB`（WCAG ≥ 4.5:1），微图应用柔和降亮滤镜；`.schema-box` 无边框无底色，`@media (max-width: 480px)` 下移动端满宽可读。
- **`--strict` 校验与前缀清洗**：
  1. 清洗字段内多余的 `【词源】`/`【派生】`/`【近义辨析】`/`【搭配分叉】` 重复前缀；
  2. 11 字段非空校验（其中 `Derivations` 允许显式固定构式占位标记，如 `不适用（固定构式...）`）；
  3. 强制校验 `Source` 符合 `T-09` 四段码格式（`〔...·...·...·P....〕` 或 `〔外补·...〕`）及 `Collocations` 含 `✓` / `×` 正误分叉标记（或显式说明）。
- **实境渲染目测**：解包输出 `.apkg` 内的 `collection.anki2`，按 Desktop（`760px`）与 Mobile（`390px`）× 日间/夜间四象限生成真实渲染截图并逐一查看验收。
