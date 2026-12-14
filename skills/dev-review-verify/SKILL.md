---
name: dev-review-verify
description: >-
  Optional LIVE/review playbook only when the user explicitly asks for 收尾验收 /
  LIVE 验收 / review verify. Do NOT auto-apply after every code edit. The global
  three-line verify gate (单测/实产物/交付物实跑) and hooks/verify_gate.py
  follow-up are disabled (2026-11-18). Triggers only on explicit user request:
  收尾验收, LIVE 验收, review verify. Not for routine coding turns.
disable-model-invocation: true
---

# 开发收尾：REVIEW + LIVE（仅用户点名时用）

> **2026-11-18**：全局验证门禁追问已关闭（`hooks/verify_gate.py` 的 `ENABLED=False`）。
> 本技能不再在每次改代码后自动启用；仅当用户明确要求验收/LIVE 时再读本文件。

✅ 代码、演示、生成的文件、界面或启动脚本改完之后，还要用真实环境打开产物核对，才能说做完。

**写完 / 跑完 DEMO / 只在源码目录测过不等于做完**；未按本技能验证，不得宣称成功或结束任务。

## 收工顺序（硬性）

同一任务内必须按此顺序，**LIVE 永远在最后**：

```text
1) 改代码 / 补单测（可选但推荐）
2) 定向 pytest / 静态核对（若有）
3) sync 交付物（若仓库有交付约定）
4) LIVE 验收（必须；用真实环境出真实产物并复核）
5) 写回复三行 + 更新 handoff（若行为有变）
```

- 步骤 1–3 代替不了步骤 4。exit 0、pytest、sync 只说明进程或同步没报错，不说明产物在真实路径上能用。
- 归类探针 txt、函数断言、`SYNC_OK`、交付物源码里出现新字符串，都还不是 LIVE：这些检查没有打开本次新产物。
- 未做 LIVE 时，结论只能是 **未验收完成**。先写「已完成」再补「LIVE：未做」，会把未验收说成已通过。

## 离线回归：把 LIVE 缩小，不是取消

用户问「能不能不跑真实环境」「流程这么多怎么回归」「别的网站也能用吗」时，按下面两篇回答和落地，不要另起一套说法：

| 问题 | 读 |
| --- | --- |
| 不连真实环境能测到哪、什么时候必须 LIVE | [references/offline-regression-pyramid.md](references/offline-regression-pyramid.md)（契约回归 / 协议回归 / 分级门禁） |
| 多流程、多站点怎么抽象成一套 | [references/workflow-and-site-abstraction.md](references/workflow-and-site-abstraction.md)（四层模型、流程卡、站点包） |
| 登记一条流程 | [templates/workflow-card.md](templates/workflow-card.md)；项目实例放本机 `references/projects/<代号>/workflows-index.md` |
| 录 DOM 切片、写假适配器 | `drission-crawler` 的 `references/offline-fixtures.md` |

硬性：

- 离线回归全绿只能写成「离线回归通过」，不能写成 LIVE / 实页通过；收工顺序不变，**最后仍是 LIVE**。
- 门禁表决定 LIVE 的范围：只改业务规则可只跑该流程的 `live_smoke`；动 locator、等待、iframe 或发版，受影响流程必须各跑一条。
- 每次真实环境暴露的问题，修完要补一条离线复现（含「坏形状」样本），再用原样例 LIVE 收口。

## LIVE 配方卡：有本机卡就直接跑，没有卡再按仓库约定

目的：用户不用每次提醒「跑 LIVE」「测试数据在哪」。配方卡 = 某项目的测试数据路径、LIVE 命令、产物位置、通过标准。

`references/projects/INDEX.md` 是本机索引，**不在公开仓库里**。没有这个文件是正常情况：跳过即可，不要向用户要一份仓库里不存在的索引，也不要为了公开仓库新建空索引。

**每次验收前按这个顺序找跑法（LIVE 本身不能跳）：**

1. **若**本技能目录里存在 [references/projects/INDEX.md](references/projects/INDEX.md)，按「触发线索」（工作区路径、仓库名、交付目录名）匹配当前任务。命中 → 读该项目包的 `live-recipes.md`，按改动范围找卡直接跑；不向用户要测试数据、不问「要不要跑 LIVE」。项目包里写的额外必做项（如固定样例视觉回归）同样必做。文件不存在 → 跳过本步。
2. 未命中或没有 `INDEX.md` → 看当前仓库 `AGENTS.md`、`docs/**/CURRENT_HANDOFF.md` 的 LIVE 行、`scripts/*live*`。
3. 都没有 → 用本次对话里用户给过的样例跑；跑通后按 [templates/live-recipe-card.md](templates/live-recipe-card.md) 把卡写进**本机**项目包（没有包就按 [references/projects/README.md](references/projects/README.md) 新建）。只有本机已经在维护 `INDEX.md` 时才往索引追加一行，不要把索引提交进公开仓库。
4. 仍无样例才问用户，且只问一次：「LIVE 用哪份数据？」并说明拿到后会记入配方卡。
5. 一次性 LIVE 逻辑写成顶部配置的 `scripts/_tmp_live_*.py`（放在项目仓库），别只在终端内联跑完就丢；配方卡里登记这个脚本，下次一行复跑。

## 何时必须执行（同一任务内）

下列任一发生后，**收工前必须完成本技能（含最后 LIVE）**，不得跳过：

- 新增/修改业务代码、独立脚本、DEMO
- 生成或转换文件（PDF / Excel / Word / 图片 / 截图）
- 改 GUI 外观或交互、改交付 bat / sync
- 改爬虫 / 公告截图 / 归档路由 / 归类 / 文件名等**运行时行为**
- 用户反馈「看起来不对」「挤在一起」「版式坏了」「交付物里没有 / 没转换」「为什么没 LIVE」

## 这些不算验收

下面几项只能说明「没报错」或「源码里有字」，不能写成「已验证 / 可用 / 交付物已可用」：

- 进程 `exit 0`、文件非空、`get_text` 有字、pytest 绿、**sync 脚本成功**、探针 JSON/TXT
- 没打开产物就说「转换成功」「一页搞定」「版式正常」（挤版、裁切只有看页才看得见）
- GUI 只断言「按钮数量 / tip 非空 / grab 存盘成功」，**没有 Read 主表单裁图**就说「布局正常」（叠字只有看图才看得见）
- 把静态检查或单元测试写成 LIVE / 实文件验收成功（断言不走真实运行路径）
- 只在仓库源码目录验证后宣称「交付物已更新可用」（用户常从交付物或总包启动）
- 「单测绿 + sync 完」就收工。**缺 LIVE = 任务未完成**

验证没做时：handoff 和回复写明「未视觉复核」或「未 LIVE」或「未在交付物实跑」，不要把任务标成已完成或已通过。

## LIVE 是什么（按改动类型）

「LIVE」= 在真实运行路径上执行，产出**本次新文件**，并做肉眼/结构化复核。按类型最低标准：

| 改动类型 | LIVE 最低标准 |
|----------|----------------|
| 浏览器 / 爬虫 / 公告截图 / 9222 | 真开浏览器（或约定调试口），跑样例项目或样例 URL，产出截图/目录；**Read 关键 PNG**；遵循 `drission-crawler` |
| GUI / 交付 bat | 在**交付物根**双击或 `cmd /c` 跑 bat；确认窗口/`ready`；遵循 `windows-gui-bat-launcher`。**凡改控件/布局/QSS，另加下方「GUI 控件门槛」** |
| PDF / Excel / Word 转换 | 实转样例 → 渲染页图 → **Read 图片**看版式 |
| 纯库函数且无 IO 副作用 | 仍须用**真实样例输入**跑到输出文件或回读结果。只跑 assert 文案没有经过真实输入输出，不能冒充 LIVE |
| 有交付包 | LIVE 优先在**交付物路径**（或 sync 后总包）执行，不用「只测仓库源码」代替 |

### GUI 控件门槛（改布局 / 新增控件 / QSS 时硬性）

完整清单：[references/gui-control-live-gate.md](references/gui-control-live-gate.md)。摘要：

1. 每个相关 Tab/页：**整窗截图 + 主表单区裁图**。
2. **必须用 Read 打开裁图**看像素；只报 `LIVE_OK` / 控件个数非空 ≠ 通过。
3. 清单不过即 FAIL：叠字、控件重叠、裁切、说明穿进按钮、同组高度不一致、主操作被挤出、固定高度面板把子控件压叠。
4. 推荐在 `scripts/_tmp_live_*.py` 里做几何断言（如 tip.top ≥ 步骤按钮.bottom），**断言通过后仍要 Read 裁图**。
5. 未 Read 裁图 → 结论 **未验收完成**；配色遵循 `government-service-design`，叠字/错位按本门槛判。

有交付约定时：先 sync，再在交付物上 LIVE（与「LIVE 在最后」一致：sync 在 LIVE 前）。

GUI/交付 bat 改完且用户需要点看窗口时：sync + LIVE 后按 `delivery-gui-open` **代开交付 bat**，不要让用户自己进资源管理器找 `启动程序.bat`。

## 必做清单（按产物类型）

### A. 文件型产物（PDF / 图 / Excel 导出）

1. **定位真实输出路径**（用户目录或脚本 `OUTPUT_DIR`），确认是本次新生成。
2. **视觉复核（必须）**：
   - PDF / 图：用工具渲染首页（或关键页）为 PNG，**Read 图片**检查；或等价打开文件查看。
   - 检查项：是否挤成一条/格子锁死、大片留白、裁切、重叠、页数是否符合要求、字是否可读。
3. **结构抽查**：页数、纸张尺寸、关键字段是否完整；表格类还要看行列是否错位。
4. **对照需求**：例如「一页」「缩放≥60%」「文字型可复制」——逐条勾过或记失败。
5. 不合格 → **先修再验**，不得带着坏版式收工。

### B. 脚本 / DEMO / 批处理

1. 用约定解释器**实跑**目标路径上的样例（不要只跑玩具路径）。
2. 看 stdout/stderr 与生成物；失败保留证据路径。
3. 再执行上面的 A（若有文件输出）。
4. 若脚本是业务主链路的一部分（截图/归档/转换），本项**不能**代替对应类型的 LIVE 表标准。

### C. GUI / bat

1. 遵循 `windows-gui-bat-launcher` 做 LIVE（交付物根）。
2. 确认窗口/`ready` 起来。「import 成功」看不到窗口是否起来。
3. **改了控件、布局、Tab 内容或 QSS** → 必须再过 [gui-control-live-gate.md](references/gui-control-live-gate.md)：裁主表单区 → **Read 图** → 清单 1–8；不得以脚本 exit 0 或「引导条文案非空」收口。

### D. 浏览器 / 爬虫 LIVE

1. 遵循 `drission-crawler`；回读与后置条件。
2. 验证类型与 handoff 分开写（单测 ≠ live）。
3. 行为变更要带**至少一条**与本次需求直接相关的 LIVE 样例（如用户给出的 URL / 台账行）。只做 classify 单元断言对不上这条运行路径。

### E. 交付物发布 + 在交付物上通过测试（硬性）

仓库若有「源码 → 交付包」同步约定（见该仓 `AGENTS.md` / sync 脚本），**同一任务内**必须：

1. **发布**：按变更范围跑对应 sync（子功能包 + 若用户从总包启动则一并刷新总包）。
2. **核对发布结果**：交付目录里确有新模块/新入口；不要只看 `SYNC_OK`。
3. **资源完整性**：代码运行时要读的非 `.py` 文件（`resources/` 数据库、`models/`、`imgs/`、模板）必须在交付包里。sync 清单只列 `.py` 时最容易漏。用本技能脚本检查：

   ```text
   python <本技能>/scripts/check_delivery_resources.py --source <源码仓库根> --delivery <交付根> [--ignore-referrer 相对路径=原因 ...]
   ```

   退出码 0 且打印 `RESOURCE_CHECK_OK` 才算过；`FAIL` 列出缺的资源和引用它的文件。忽略项必须写原因（只用于「随目录整拷、入口从不调用」的模块）。项目若已把检查接入 sync，跑 sync 即可。
   **RegulatoryAutoEntry**：新增 `scripts/*.py` 且被 GUI/engine `import` 时，必须先写入 `delivery/sync_manifest.yaml` 再 sync；`sync_delivery.py` 会校验交付包内 `scripts/xxx.py` 是否齐全（漏登会 `ModuleNotFoundError`）。见本机 `references/projects/ipm/delivery.md`「scripts 同步清单」。
4. **在交付物路径 LIVE**（至少一项与本次改动相关）——这是验收，不是可选冒烟。
5. **不合格**：先修源码 → 再 sync → 再 LIVE；不得带着「源码已过、交付物未测」收工。

用户说「他机不能用 / 别的电脑某功能不生效」时，**先查交付包缺什么文件**，再查代码。

## LIVE 受阻时怎么写（唯一例外）

仅当客观阻塞（例如：9222 未开且无法拉起、站点登录墙、公服必须人工手势且用户不在、用户明确说跳过 LIVE）时，可以不完成 LIVE，但必须：

1. 回复结论写 **未验收完成**（写成「已完成 / 已通过 / 可用」会掩盖未验收）
2. 三行里「交付物实跑 / LIVE」写清阻塞原因与下一步
3. handoff「未做事项」列出待 LIVE 项
4. **不得**把 pytest/sync 写成已替代 LIVE

## 回复用户时怎么写

收工最少包含：

1. **验证了什么**（路径 + 手段；有交付包须写清**交付物路径**）
2. **看到了什么**（页数、是否挤版、截图目录、窗口是否起来）
3. **结论**（通过 / 未通过 / **未验收完成**）

末尾固定三行（顺序建议与收工一致）：

```text
单测：…（或未做+原因）
实产物：…（本次 LIVE 生成的图/PDF/目录；归类 txt 没有页面，不能冒充实产物）
交付物实跑：…（交付物路径 LIVE；无交付包写不适用；未 LIVE 写未做+阻塞）
```

**第三行或实产物对应 LIVE；缺 LIVE 则整体不得报成功。**

## PDF/Excel/Word 转版特别警告

- 不要只靠 FitToPages：WPS/Ket 上 `Fit 1×1` 常把高表**压成页顶小块**（宽表实测）。应：收紧 PrintArea + 合理列宽 + **计算 Zoom**（可低于 60%，一页优先）+ 左右居中。
- 验证时若见「顶上一小条 + 大片白」或内容宽高明显异常（如 w≈110、h≈180 而页高 792）→ **判定失败**，先修再验。
- Word 多页要一页时：**整页等比缩小拼页**，不要按内容 bbox 裁剪（会丢边框/空白结构）。
- 要求左右居中时：量 bbox 的 `left_gap`/`right_gap`；勿把「表未铺满页宽」误判为未居中。

## 固定样例视觉回归

转版类功能（Office→PDF、截图排版等）应在项目包里登记一组固定样例；改动相关逻辑后**同一任务内必须**按项目包跑这组样例，并 **用 Read 读渲染图**（只看页数或 exit 0 看不见挤版）。

## 交付包路径布局

改交付 bat / sync / 子包工具，或用户抱怨「产物写在子包里 / 交付里找不到入口」时，先读：

[references/delivery-layout.md](references/delivery-layout.md)

（交付根 vs 子包根、产物默认写交付根 `output/`、入口改名与注入、py11 附属 exe）。  
本机绝对路径与各仓 sync 命令仍只写在 `references/projects/<代号>/delivery.md`（不入库）。

## 与 handoff

行为/验收变了要更新 handoff；验证表述遵守 `dev-process-handoff`（不伪造 live）。  
handoff「验证类型」中 **LIVE 必须单独一行**；未做 LIVE 时写在「未做事项」，不得与单测合并写成已验收。
