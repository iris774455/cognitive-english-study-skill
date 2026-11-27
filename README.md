# Cognitive English Study（英语认知学习助手）

> **一句话介绍**：把枯燥的英语语法书、搭配书和词汇书（PDF / Word / 文本），自动重构为**看得懂空间逻辑的图文 Word 讲义**，以及**导入即用的“一词一图” Anki 记忆卡片**，帮你告别死记硬背。

---

## 它能帮你解决什么问题？（核心使用场景）

学英语教材时最常见的三个痛点：
1. **语法书看得懂中文，一做题或开口就写错**（母语习惯干扰，记住条条框框却不知怎么选）；
2. **词汇/搭配书背完就忘，近义词全混在一起**（比如为什么可以说 `have a job`，却不能说 `a work`？为什么是 `do business` 而不是 `make business`？）；
3. **自己整理笔记、画示意图、做 Anki 闪卡太耗时**。

只要把你手头正在读的教材章节发给挂载了本 Skill 的 AI 助手，它会自动判断书的类型，走下面两条路之一为你直接产出成品：

---

### 场景 1：啃大部头语法书整章 → 生成「图解认知讲义 + 闭卷验收单」（Mode A）

**适用教材**：《英语语法新思维》、各类系统讲时态/从句/情态动词/介词的语法长章。

**你会拿到什么**：一份可直接打印或平板阅读的 **纵向 A4 图文 Word 讲义**，里面包含：
- **原书核心导图/总表高清截图**（保留原书坐标，不脱离教材）；
- **纯白极简空间逻辑图**（用取景框、力动态障壁、连续刻度尺等直观图形讲透原理，拒绝干巴巴的文字堆砌）；
- **中式错句避坑 + 三阶闭卷自测**（合上书看着图口述、30 秒给高危病句排雷、新情景造句，并在附录附上判分标准）。

> **真实测试示例**（输入《英语语法新思维》第 06 章《多情多义的情态动词》PDF）：

![Mode A 情态动词全景认知图式](docs/examples/mode_a_schema_modal.png)
*▲ 全景图式：把 9 个情态动词拆成“内在社交力动态”与“外在确信标尺（0 ≤ X < 100）”，并将无规律的正字法缩略单独放进左下角“虚线环外”，不强行编造伪逻辑。*

![Mode A C1 闭卷合成总图与复述路径](docs/examples/mode_a_handout_c1.png)
*▲ 讲义 C 部分：提供独立的闭卷推演总图与“4 步合拢复述路径”，合上教材指着图就能把整章串讲出来。*

---

### 场景 2：刷固定搭配 / 词汇书短单元 → 生成「横向六栏认知词表」（Mode B · Word 端）

**适用教材**：《English Collocations in Use》《English Vocabulary in Use》等 2 页一个单元的短平快教材（建议一次合并 2–5 个主题相近的单元）。

**你会拿到什么**：一份 **横向 A4 六栏精排 Word 清单**：
- 每组词顶部先给一张**类簇关系总图 + 分步图解**，一眼看懂易混词之间的边界；
- 下方六栏一次整理齐全：**目标词微标｜认知理据｜词源+派生词｜近义辨析+正误搭配（`✓/×`）｜原书地道例句｜精准页码出处**；
- 文末附带 4–6 道语境速测题与答案，针对中式直译错配查漏补缺。

> **真实测试示例**（输入《English Collocations in Use Intermediate》Unit 30–31）：

![Mode B 类簇关系总图与同步分步图解](docs/examples/mode_b_group_schema.png)
*▲ 顶部总图 + 分步解说：用“连续水波 [U] vs 切分硬壳 [C]”直观对比 `work`（不可数劳作流）和 `job`（可数独立岗位）。*

![Mode B 横向六栏认知语料清单](docs/examples/mode_b_six_column_table.png)
*▲ 横向 A4 六栏表：把词源、派生词、近义对比、`✓/×` 正误搭配和原书页码 `〔ECIU·Unit 31·P.66〕` 一张表收齐。*

---

### 场景 3：通勤 / 碎片时间复习 → 生成「一词一图夜间护眼 Anki 牌组」（Mode B · Anki 端）

**你会拿到什么**：一个双击就能导入 Anki 的 **`.apkg` 牌组（打包为 `.zip`）+ `.csv` 备份表**。
- **一词一图二元对比**：每张卡片都配一张专属微图，保留“灰底旧认知/易混项”与“彩底目标词”的对照，一眼记住区别；
- **具体实物不硬画抽象图**：遇到天气、地貌、器物等具象实景词（如 `drought` 干旱），直接从原书高清裁剪实景照片放进卡片；
- **手机/电脑日夜间模式自适应**：卡片内置夜间护眼配色，手机端图片自动满宽，拒绝刺眼大白块和重复标签。

> **真实测试示例**（分别为《EVU-UI》Unit 6/8 逻辑转折词与自然实景词生成的闪卡配图）：

| 抽象逻辑对比卡（`on the other hand` vs `on the contrary`） | 具象实景裁剪卡（`drought` 原书插图直接锚定） |
| :---: | :---: |
| ![Anki 逻辑连接闸门微图](docs/examples/anki_micro_logic_gate.png) | ![EVU-UI 原书实景插图裁剪 drought](docs/examples/evu_concrete_crop_drought.png) |

---

## 快速上手指南

### 1. 安装到你的 AI Agent
把本仓库中的 **`skill/cognitive-english-study/`** 目录复制到你所用 Agent 工具的 Skill 目录中即可使用（不需要把根目录的 `grounding/` 放进运行环境）。

### 2. 日常怎么对 AI 下指令？
把教材 PDF、Word 或章节文字发给 AI，按下面任意一种说法直接开口即可：
- **读语法长章**：> “用 cognitive-english-study 帮我把这章《英语语法新思维》第 6 章做成 Mode A 图文讲义，附闭卷自测。”
- **刷搭配 / 词汇单元**：> “用 cognitive-english-study 合并整理《English Collocations in Use》Unit 30 和 Unit 31，输出 Word 六栏清单和 Anki 一词一图牌组。”

### 3. 本地生成依赖环境
为了让脚本顺利画图、排版和导出预览，请在本地准备好以下环境：
- **Python 3.10+** 及依赖包：
  ```bash
  pip install matplotlib python-docx pypdfium2 pillow
  ```
- **LibreOffice**（用于将生成的 `.docx` 转为 PDF 并抽检排版效果）。
- 如需手动运行 Anki 打包器（已内置严格格式校验 `--strict`）：
  ```bash
  python skill/cognitive-english-study/scripts/build_anki_apkg.py \
    --input cards.json --images-dir card_images \
    --deck-name "教材简称::主题名(一词一图)" \
    --out-zip output_anki.zip --out-csv output_anki.csv --strict
  ```

---

## 仓库目录说明

```text
.
├── README.md
├── docs/examples/                              # README 展示用的实测效果图示例
├── grounding/                                  # 开发态领域基座（仅后续升级/维护本 Skill 时参考，日常运行不加载）
│   ├── cognitive-english-study-map.md
│   ├── cognitive-english-study-domain-cognitive-linguistics.md
│   └── cognitive-english-study-domain-visual-pedagogy.md
└── skill/
    └── cognitive-english-study/                # 运行态 Skill 本体（日常使用只需导入此目录）
        ├── SKILL.md
        ├── references/                         # Mode A / Mode B 执行规范与视觉工程参数表
        └── scripts/                            # 绘图原语、15 套模板、Word 排版组件与 Anki 打包器
```
