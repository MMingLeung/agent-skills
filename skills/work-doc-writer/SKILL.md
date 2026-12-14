---
name: work-doc-writer
description: >-
  Use when writing a program operation manual, technical specification,
  delivery/case report or competition 成果申报书 as a Word file (with screenshot
  callouts), rewriting GUI/popup microcopy or a short passage in the same plain
  work-doc tone, or filling an existing unit Word form (验收申请表、成果申报书等)
  while keeping original fonts and line spacing. Triggers: 操作手册, 操作说明,
  使用说明, 说明书, 技术文档, 成果报告, 成果申报书, 竞赛申报, 案例材料,
  截图标注, 弹窗文案, GUI文案, 界面文案, 按钮文案, 提示文案, 改这段, 润色这段,
  验收申请表, 填写申请表, user manual, spec docx. Do not use for 毕业论文 or
  theses (use word-thesis-format), slides, or marketing landing-page copy.
---

# 工作文档编写（操作手册 / 说明书 / 成果报告 / 申报书 / 界面文案）

📄 对照程序源码，写给同事看的 Word：操作手册、程序说明书 / 技术文档，或成果报告。界面上的按钮和提示用原文；提供了截图时，可以加红框和序号再插入文档。

## 文档类型

| 类型 | profile | 何时用 | 骨架 / 产出 |
|---|---|---|---|
| 操作手册 | `manual` | 给业务人员照着操作；默认类型 | [templates/manual.md](templates/manual.md) → Word |
| 程序说明书 / 技术文档 | `spec` | 交付验收、存档，需要技术栈和流程图 | [templates/spec.md](templates/spec.md) → Word |
| 成果报告 / 案例材料 | `report` | 整本案例式评奖/汇报（摘要→做法→成效→附件） | [templates/report.md](templates/report.md) → Word |
| 成果申报书 | `declaration` | 竞赛/单位固定栏申报书（概述/方案/痛点/提效/适配/创新/推广） | 优先填用户 Word 表；字段稿 [templates/declaration.md](templates/declaration.md)；写法 [reference/writing-style.md](reference/writing-style.md) §7.2 |
| 界面文案 / 短文改写 | `copy` | 弹窗、按钮、状态提示、标签等 GUI 文案；或用户直接给一段文字要按本技能口吻精简改写。改 GUI 确认框时**同时**读 `government-service-design`（信息分层） | [templates/copy.md](templates/copy.md)；细则 [reference/writing-style.md](reference/writing-style.md) §9；**默认只出聊天文本**，用户点名要 Word 再生成 |

用户没说类型时，按"给谁看 / 要什么"判断：业务人员整本手册 → manual；验收存档 → spec；整本案例报告 → report；成果申报书/竞赛附录表 → declaration；只要弹窗/按钮/提示句或「把这段改短」→ copy。拿不准就问。

## 开工前确认（缺哪项问哪项，一次只问一项）

**`copy`（界面文案 / 短文改写）** 只确认必要项，不问整本手册那套：

1. 用途：弹窗 / 按钮 / 状态提示 / 改写用户给的段落（用户已贴原文可跳过）。
2. 有源码或截图时用来核对界面现用字；没有就按用户原文与口吻改，拿不准写「待确认」。
3. 产出：默认聊天里直接给定稿；只有用户要 Word 时才问输出目录。

**`declaration`（成果申报书）**：

1. 单位申报书 Word 路径（有则填表；无则先出七栏字段稿）。
2. 成果正式名称、单位、应用起止时间、负责人。
3. 源码或现成能力清单（写方案模块用；没有就按用户口述，缺处标【 】/待确认）。
4. 提效与规模数字口径（没有就保留【 】，不编造）。

**`manual` / `spec` / `report`**：

1. 文档类型和标题（工具全称）。
2. 程序源码目录（manual / spec 必需）。
3. 截图文件夹（可选）。
4. 日期和版本号（默认今天、V1.0；改版时在版本表追加一行）。
5. 输出目录（默认放在源码目录的 `docs/` 下，没有源码目录就问）。
6. 是否同时要 PDF（默认只出 Word）。

## 流程

### `copy` 短流程

1. 读清场景（哪张弹窗、哪个按钮、哪段要改）和约束（字数、是否必须与现界面一字不差）。
2. 有源码/截图则核对现用文案；改按钮名时列出「旧 → 新」对照。
3. 按 [reference/writing-style.md](reference/writing-style.md) **第 9 节**写出定稿，**默认贴在回复里**，不强制 `.md` / docx / 截图标注。
4. 用户要 Word 时：写入 `templates/copy.md` 骨架 → `check_doc.py` → `build_docx.py`（无封面、无目录）。

### `declaration` 短流程

1. 确认是申报书固定栏，不是案例式 `report`；读 [reference/writing-style.md](reference/writing-style.md) **§7.2** 与 [templates/declaration.md](templates/declaration.md)。
2. 有单位 Word：按 [reference/layout.md](reference/layout.md) §4.1 采样字体行距后，只改「成果内容概述」等正文单元格；不重排封面、意见栏、人员表空行。
3. 有源码/截图：用事实填「解决方案」模块名与界面/表名；提效数字对不上就留【 】。
4. 无单位表时：先按七栏字段稿贴聊天或写 `.md`；用户要落 Word 再建/套表。
5. 需要插图时再走截图对照与标注；仅改文字则跳过 annotate。

### `manual` / `spec` / `report` 主流程

1. **读源码拿事实**：入口文件、GUI 文案（按钮、TAB、输入框标题、下拉选项、弹窗提示）、默认值、输入文件要求（文件名关键字、表头、目录结构）、输出文件和位置、需要人工介入的地方（登录、点"继续"）。整理成"功能清单 + 界面文案表"。源码里找不到的内容写"待确认"，不要编。
2. **截图对照（有截图时）**：按 [reference/screenshots.md](reference/screenshots.md) 逐张看图，写 `shots.json`，用 `annotate.py table` 输出对照表发给用户。**用户确认前不标注、不生成文档。**
3. **写源稿**：复制对应模板到输出目录，按 [reference/writing-style.md](reference/writing-style.md) 写成 `<文档名>.md`。源稿语法见 [reference/layout.md](reference/layout.md)。
4. **标注截图**：按 [reference/screenshots.md](reference/screenshots.md) **第 6 节**原图像素测框后 `annotate.py apply`；**必须**再跑 `verify_annotation.py`（exit 0）——禁止凭 Read/缩略图口述估或改 `box`；脚本与 Read 冲突时以像素为准。大桌面图量到行内最右控件（含「浏览」）；弹窗优先控件 grab 并断言按钮区有像素（§6.5–6.7）。
5. **检查源稿**：`check_doc.py`，ERROR 必须清零；WARN 逐条看，待确认项汇总给用户。
6. **生成并预览**：`build_docx.py --preview`，用 Read 打开预览页图检查（见"收尾验证"）。用户已改 Word、只要换图时：**禁止**整本重生成，只用 `replace_docx_image.py` 换 `word/media`（§6.8）。
7. **按需导出 PDF**：用户要时加 `--pdf`。

## 写作硬规则（详见 writing-style.md）

- **`copy`**：弹窗标题短、正文一句一事；按钮 2–6 字、动词开头；不用「您」「温馨提示」「恭喜」；默认聊天交付。详见第 9 节。
- **`declaration`**：七栏字段、主语「本成果/本工具/本应用」、痛点四大、创新三大、缺数【 】；有单位表就填表。详见 §7.2。
- 每个功能固定三段：准备数据 / 操作步骤 / 结果说明。网页录入、提交类程序用"资料准备：/ 生成配置：/ 开始录入：/ 人工核对："四标签变体。
- 步骤动词开头：准备、双击、选择、点击、填写、粘贴或拖拽、确认、核对、查看。一步一个动作。
- 按钮、TAB、输入框、文件名、文件夹名一律用中文引号，**名称和界面一字不差**。
- 功能描述"本工具用于……"；结果说明"系统会……"；可选项"如果选择……；不填写时系统会自动生成"；补充写进"（注：……）"。
- 涉及网页提交时写清边界：程序不自动提交或发布；完成录入不等于已保存或已提交。
- 不写百科式堆栈介绍；不用"您""温馨提示""恭喜"。`manual`/`copy` 不解释实现原理；`declaration`/`report`/`spec` 的方案或技术节可写架构、模块与依赖的**一句用途**，仍禁止百科展开。
- 截图放在对应步骤之后，图题在图下方"图1-2 ××展示图"，图号按功能编号。
- **直接填已有 Word**（验收表、申请表等）：字体、字号、段落样式、行距必须与原文件一致；先采样未改动格再写字，细则见 [reference/layout.md](reference/layout.md) §4.1。

## 脚本

解释器：环境变量 `WORK_DOC_PYTHON` 有值时用它，否则用 PATH 上的 `python`。需要的包：python-docx、Pillow、PyMuPDF、PyYAML。本机可以先 `conda activate CreateReport`，或把该环境的解释器路径设进 `WORK_DOC_PYTHON`。下面 `<skill>` 指本 skill 目录。

```powershell
$PY = if ($env:WORK_DOC_PYTHON) { $env:WORK_DOC_PYTHON } else { "python" }
& $PY <skill>/scripts/annotate.py grid  <截图文件夹>          # 生成坐标网格副本，读框坐标用
& $PY <skill>/scripts/annotate.py table <shots.json>         # 输出对照表给用户确认
& $PY <skill>/scripts/annotate.py apply <shots.json>         # 画红框和序号
& $PY <skill>/scripts/verify_annotation.py <shots.json> [--id 1-1]   # 硬复核；非 0 禁止交稿
& $PY <skill>/scripts/replace_docx_image.py <手册.docx> --from-shots <shots.json> --id 1-1  # 只换图
& $PY <skill>/scripts/check_doc.py <源稿.md> --code-dir <源码目录>
& $PY <skill>/scripts/build_docx.py <源稿.md> --preview <输出目录>/_preview [--pdf]
```

- `build_docx.py` 不加参数只生成 docx，目录是空域；加 `--finalize` / `--pdf` / `--preview` 时调用本机 Word（没有就用 WPS）刷新目录。
- `check_doc.py --code-dir` 会检查正文里加引号的界面名称是否在源码里出现，找不到的列为 WARN。
- `verify_annotation.py`：左右竖红线对齐 `box`；可选 `inside_roi` ⊆ box。与 Read 冲突时以像素为准。
- `replace_docx_image.py`：用户已改 Word 时只替换 `word/media/imageN.png`，加 `--dry-run` 可预览。
- 改了脚本先跑回归：`& $PY -m pytest <skill>/tests -q`。

## 收尾验证（按 dev-review-verify）

不能只看脚本退出码。必须：

1. 有截图标注时：`verify_annotation.py` 对本次改动的 id **exit 0**（门禁）；Read 仅抽查观感，不得凭口述改已通过的 `box`。
2. 用 Read 打开 `_preview/page-*.png`（若本次生成了预览）：封面、目录有页码、标题编号连续、图片没被裁成一条、图题在图下方、表格没错位。
3. 回复用户时列出：docx（和 PDF）路径、硬复核结果、预览看到的问题、待确认项清单、未做的验证。只换图时说明未跑整本 `build_docx`。

## 不要做

- 不编造源码里没有的按钮、默认值、文件名。
- 不在用户确认对照表之前生成文档。
- 不擅自改用户给的单位模板；有模板时以模板为准（见 layout.md 第 4 节）。
- 填写已有 Word 时，不把填入文字改成与原表不同的字体、字号或行距（见 layout.md §4.1）。
- 不把截图里的账号、密码、身份证号原样放进文档，先提醒用户。
- 不在用户已改 Word 后用 `build_docx` 整本覆盖；不在 `verify_annotation.py` 失败时宣称标注完成。

## 按需读取

| 文件 | 内容 |
|---|---|
| [reference/writing-style.md](reference/writing-style.md) | 固定句式、步骤动词、引号规则、安全边界、成果报告/申报书写法、错别字表、正反例 |
| [reference/layout.md](reference/layout.md) | 公文体版式参数、源稿语法、目录更新、已有模板与**直接填表保字体行距**（§4 / §4.1） |
| [reference/screenshots.md](reference/screenshots.md) | 截图对照、shots.json、**红框像素校准 §6（含大桌面/弹窗 grab/硬复核/只换图 §6.5–6.8）** |
| [reference/ipm-manual-tabs.md](reference/ipm-manual-tabs.md) | 监管网九 TAB 操作手册章节骨架（人工步 / 禁提交） |
| [templates/](templates/) | 五类文档的源稿骨架（含 `copy.md`、`declaration.md`） |
| [VERSIONING.md](VERSIONING.md) | Git + `_archive` 留底约定；改版前先留底 |

## 改版留底

大改前：把将改动的决策文件拷到 `_archive/<YYYY-MM-DD>-<标签>/`，再改现行文件；日常用本目录 Git。细则见 [VERSIONING.md](VERSIONING.md)。
