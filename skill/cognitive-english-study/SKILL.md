---
name: cognitive-english-study
description: "Cognitive-linguistics-driven English textbook reconstruction and study material generator. Use whenever the user provides an English grammar textbook, collocation book, or vocabulary book (PDF/DOCX/text/chapters/units) and wants cognitive-linguistics handouts, corpus accumulation lists, embodied geometric schemas, etymology/derivation/synonym breakdowns, or 1-to-1 illustrated Anki decks (.apkg + .csv). Routes grammar books to Mode A and collocation/vocabulary books to Mode B. Do NOT use for plain translation/polishing, essay grading/scoring, isolated single-word dictionary lookups, or general English chat."
---

# Cognitive English Study（v5 · 运行态规范版）

面向具备基础英语认读能力的中文母语者，基于输入教材完成认知重构、双尺度纯白开放图式绘制、图文 Word 讲义与一词一图 Anki 牌组生成。**文字只管认知决策与路由，所有图式、Word 排版与 Anki 打包统一调用 `scripts/` 固化模板**。

> **运行时上下文边界**：日常处理教材任务只需读取本文件、`references/` 中对应的模式手册与工程规格；开发态 `grounding/` 目录仅在修订/迭代本 Skill 自身时使用，执行教材任务时严禁读取。

## 1. 教材体裁路由与按需读取（严禁双模式混排）

| 教材类型 / 任务场景 | 路由模式 | 必读运行态手册（1 份） | 工程参数查表 | 核心交付物 |
| :--- | :--- | :--- | :--- | :--- |
| 语法体系书（长章：句法/从句/时态/情态/介词） | **Mode A** | `references/mode-a-grammar.md` | `references/visual-engine-spec.md` | 纵向 A4 图文 `.docx`（原书截图 + 开放白底三图式 + C3 三阶闭卷与附录锚点） |
| 固定搭配 / 词汇书（2 页短单元，合并 2–5 单元） | **Mode B-Colloc / Vocab** | `references/mode-b-corpus.md` | `references/visual-engine-spec.md` | 横向 A4 六栏图文 `.docx` + 一词一图 `.apkg`（`.zip`）+ `.csv` |

## 2. 七条不可违背交付红线

1. **反过度脑补（`INV-01`）**：缺乏共时空间理据的惯例置于虚线环外，从①历史文化场景 / ②日常例行脚本 / ③轻动词构式族类比 / ④语音韵律粘性四维择一给出合法锚点，严禁编造伪空间逻辑。
2. **具象实物免绘（`INV-02`）**：建筑、衣物、动植物、自然实景名词禁画抽象几何图，优先裁剪原书 PDF 高清插图（若原书为歪斜模糊扫描件，先提示用户）。
3. **双模式严格隔离（`INV-03`）**：Mode B 禁混入从句凹槽；Mode A 禁混入六栏语料表、词源派生栏或 Anki 词卡。
4. **单源溯源与分类双段零漏（`INV-04`）**：全量挂载 `〔教材简称·单元/节·板块·P.页码〕`（外补显式标 `〔外补·来源〕`）；Mode B 逐条必含【词源】与【近义辨析】【搭配分叉】（`✓/×`），其中**单体词**必含高频词性【派生】，**多词构式/话语标记**允许在【派生】标注显式占位（如 `不适用（固定构式，见构式族）`），严禁硬凑低频伪派生词。
5. **开放白底反退化（`INV-05`）**：自绘示意图严禁退化为灰底大框套小卡片看板或通用方框流程图，统一调用 `scripts/schema_templates.py`（或合规组合 `scripts/schema_primitives.py`）。
6. **Anki 实境可用（`INV-06`）**：通过 `build_anki_apkg.py --strict` 校验，满足一词一图二元最小对比、夜间模式高对比度、无重复段首前缀与移动端满宽可读。
7. **Mode A 完整闭环（`INV-07`）**：PDF 输入必含原书高清局部截图；C 部分必含独立 C1 合成总图与带附录判分锚点的 C3 三阶闭卷实战协议。

## 3. 确定性代码工具链（详见 `references/visual-engine-spec.md`）

- **整图绘制模板（15 套开箱即用）**：将 `scripts/` 加入 `sys.path` 后导入 `schema_templates as st`（`tpl_a01..a03` + `tpl_b01..b12`）。
- **Word 标杆排版组件**：导入 `docx_components as dc`（深海蓝横幅、色块卡片、`✓/✗/↔` 微标行、横向六栏表）。
- **Anki 牌组打包（v2.1 夜间模式版）**：
  ```bash
  python scripts/build_anki_apkg.py \
    --input <cards.json> --images-dir <card_images_dir> \
    --deck-name "教材简称::主题名(一词一图)" \
    --out-zip <output_anki.zip> --out-csv <output_anki.csv> --strict
  ```

## 4. 交付前独立验收闭环

1. **视觉复检**：单图 PNG 及成片 `.docx` 转 PDF 渲染页须经真实图片目测，确认无半行裁切、无文字重叠或豆腐块缺字、无原始 `**` / `` ` `` / `$$` 残留，Mode B 横向页面盒体须撑满可用版心宽度。
2. **Anki 实境复检**：解包真实 `collection.anki2` 渲染桌面/移动端 × 日间/夜间模式截图目测，确认无刺眼白块、无重复 `【…】` 前缀与双层图片边框后交付。
