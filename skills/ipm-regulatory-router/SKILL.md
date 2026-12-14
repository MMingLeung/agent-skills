---
name: ipm-regulatory-router
description: >-
  Use when working on IntelligentProcurementManagement / 监管网智能录入 / IPM
  nine-tab entry, gd-zbtb, dual_announcement GUI, bidding or winning-result
  two-stage flows, or 9222 fill without save. Routes which docs, skills, LIVE
  recipes, and sync to use. Do not use for unrelated repos, pure marketing UI,
  or generic DrissionPage outside 监管网.
---

# IPM 监管网录入路由（总台）

目标：用户只说业务话时，Agent **先走本 Skill**，再跳进领域 Skill / 专题文档 / LIVE 卡，少靠口头补规程。

## 何时用 / 不用

**用**（命中任一）：

- 工作区或路径含 `IntelligentProcurementManagement`、`采购档案智能一体化`、`RegulatoryAutoEntry`
- 业务词：监管网、九 TAB、招标项目录入、投标文件、中标结果、投资项目录入、招标计划、项目合同、项目发布情况、9222 录入、gd-zbtb、`trading-info`

**不用**：其它仓库；与监管网无关的爬虫/GUI；只改 agent-skills 自身且无 IPM 业务。

## 开工固定顺序（每次任务）

```text
1) 读业务仓 docs/dual_announcement/00_index.md
2) 读 docs/dual_announcement/CURRENT_HANDOFF.md
3) 按 00_index 路由读受影响专题（只读相关，勿默认读旧整本 gui_app_logic）
4) 按改动类型叠加领域 Skill（见下表）
5) 收工：dev-review-verify（本机 ipm 配方卡）→ 有交付则 sync → 行为有变则 handoff
```

解释器固定（开发/测试）：

```text
C:\Users\ForWork\.conda\envs\DrissionPageCrawl\python.exe
```

## 硬禁令

- 默认 **不保存、不提交、不发布** 监管网表单（用户明确要求除外）。
- 登录 / 验证码 / 打开空白详情页由 **用户本人** 操作；Agent 不代登、不刷新掉已开 9222 会话（除非任务写明）。
- 收工 **最后一步必须 LIVE**；pytest / sync / 探针 txt **不能**写成实页验收通过。
- 不向用户要「公开仓里没有的」测试数据：有本机 `dev-review-verify/references/projects/ipm` 配方卡就按卡跑。
- 只改本任务授权文件；不回滚无关改动。

## 改动类型 → 领域 Skill

| 改动 | 先读本路由后，再读 |
| --- | --- |
| 口头需求 / 怎么设计 / 验收未清 | `demo-kickoff-card` + [demo 默认分叉](../demo-kickoff-card/references/ipm-regulatory-ask-defaults.md)；规则里的 grill-me |
| 页面自动化 / iframe / 9222 / 配对失败 | `drission-crawler`（gd-zbtb）+ [两段式](../drission-crawler/references/sites/gd-zbtb/two-stage-entry.md) |
| GUI 外观、引导、点这里、暂停文案 | `government-service-design` + [IPM 引导](../government-service-design/references/ipm-gui-onboarding.md) |
| 交付 bat / ready / 黑框 | `windows-gui-bat-launcher` |
| 行为/默认值/验收变了 | `dev-process-handoff` + [IPM 清单](../dev-process-handoff/references/ipm-checklist.md) |
| 收工验收 / sync / 配方卡 | `dev-review-verify`（`references/projects/ipm/`） |
| 写操作手册 | `work-doc-writer` + [九 TAB 骨架](../work-doc-writer/reference/ipm-manual-tabs.md) |

## TAB 速查

完整表见 [references/tab-route.md](references/tab-route.md)。常用：

| 用户说法 | workflow / 专题要点 |
| --- | --- |
| 投资项目 | `investment_project` → `08_investment_project.md` |
| 招标计划 | `tender_plan` → `09_tender_plan.md` |
| 招标项目 / 公示公告录入 | `announcement` → 索引「招标项目录入」 |
| 招标公告和招标文件 | `tender_announcement` → `11_tender_announcement.md` |
| 中标候选人 | `candidate` → `10_candidate_announcement.md` |
| 中标结果 | `result` 两段 → `02_bidding_two_stage.md` |
| 投标文件 | `bidding_file` 两段 → `02` + `06_pdf_attachment.md`；pause 进页；输出 `脱敏后投标文件存放` |
| 项目合同 | `project_contract` → `12_project_contract.md` |
| 项目发布情况 | `node_publish` → `13_node_publish_status.md` |

## CONFIG 生成契约

改 `*_config_generator.py` / 填报 JSON 结构时读 [references/config-gen-contract.md](references/config-gen-contract.md)。

## 收工检查

见 [references/closing-checklist.md](references/closing-checklist.md)。
