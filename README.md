# Cognitive English Study (`v5`)

认知语言学驱动的英语教材重构与学习资料生成 Skill：将任意英语教材章节（PDF / DOCX / 文本）重构为纯白开放画布具身图式、标杆排版 Word 讲义与一词一图夜间模式 Anki 牌组。

## 目录结构（开发态与运行态隔离）

```text
.
├── grounding/                                  # 开发态领域基座（L0 地图 + L1 子文档，迭代 Skill 时挂载）
│   ├── cognitive-english-study-map.md
│   ├── cognitive-english-study-domain-cognitive-linguistics.md
│   └── cognitive-english-study-domain-visual-pedagogy.md
└── skill/
    └── cognitive-english-study/                # 纯运行态 Skill（导入宿主环境时使用此目录）
        ├── SKILL.md
        ├── references/
        │   ├── mode-a-grammar.md               # 语法体系长章讲义规范
        │   ├── mode-b-corpus.md                # 搭配/词汇语料清单与 Anki 规范
        │   └── visual-engine-spec.md           # 绘图、PDF 裁剪、Word 排版与 Anki 工程规格
        └── scripts/
            ├── schema_primitives.py            # 纯白开放画布几何原语引擎
            ├── schema_templates.py             # 15 套参数化图式模板（tpl_a01..03 / tpl_b01..12）
            ├── docx_components.py              # 双模式自适应 Word 组件库
            └── build_anki_apkg.py              # 零第三方依赖原生 .apkg/.csv 打包器（含 --strict 校验）
```

## 核心能力

- **双模式自动路由**：
  - **Mode A（语法体系长章）**：纵向 A4 图文 `.docx` 讲义（原书高清局部截图 + 开放白底全景/机制/C1 合成三图式 + C3 三阶闭卷实战协议与附录判分锚点）。
  - **Mode B（搭配 / 词汇短单元，合并 2–5 单元）**：横向 A4 六栏认知语料清单 `.docx` + 一词一图二元最小对比 Anki 牌组（`.apkg` + `.csv`），支持词源/派生（多词构式显式占位）/近义辨析/正误搭配分叉与 `T-09` 四段溯源码。
- **反过度脑补与具象实物免绘**：缺乏共时空间理据的惯例置于虚线环外，按历史文化、日常脚本、构式族或韵律四维合法锚定；具象实物优先裁剪原书插图。
- **Anki v2.1 夜间模式与严格校验**：`build_anki_apkg.py --strict` 校验 11 字段非空、`T-09` 四段码与 `✓/×` 搭配分叉，自动清洗重复段首标签并适配桌面/移动端日夜间高对比度样式。

## 依赖与快速打包

- Python 3.10+：`matplotlib`、`python-docx`、`pypdfium2`（或 `PyMuPDF`）、`Pillow`
- 成片转换与目测：LibreOffice（`soffice` / `soffice.com`）

```bash
python skill/cognitive-english-study/scripts/build_anki_apkg.py \
  --input cards.json --images-dir card_images \
  --deck-name "教材简称::主题名(一词一图)" \
  --out-zip output_anki.zip --out-csv output_anki.csv --strict
```
