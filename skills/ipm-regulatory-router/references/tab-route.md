# IPM 九 TAB 路由表

业务仓文档根：`docs/dual_announcement/`。源码 GUI：`drissionpage_crawl/dual_announcement_gui*.py`。

| TAB 显示名 | workflow key | 主专题 | 典型生成器 / 批次 | LIVE 线索（本机 ipm 配方卡） |
| --- | --- | --- | --- | --- |
| 投资项目录入 | `investment_project` | `08_investment_project.md` | `investment_project_config_generator` / investment batch | 投资+招标全流程；GUI onboarding |
| 招标计划录入 | `tender_plan` | `09_tender_plan.md` | `tender_plan_config_generator` / tender_plan_batch | 招标计划生成；9222 填完不保存 |
| 招标项目录入 | `announcement` | 索引 + 公告生成相关 | `generate_announcement_form_config` 等 | 投资项目弹窗 >200 取消；onboarding |
| 招标公告和招标文件 | `tender_announcement` | `11_tender_announcement.md` | tender announcement generator | onboarding / 文件夹指引 |
| 中标候选人公示 | `candidate` | `10_candidate_announcement.md` | candidate config generator | 候选人相关卡 |
| 中标结果公示 | `result` | `02_bidding_two_stage.md` | winning_result_* | 中标结果配对 / try_steps；核对弹窗文案 |
| 投标文件 | `bidding_file` | `02_bidding_two_stage.md`、`06_pdf_attachment.md`、`03_bidding_upload.md` | `bidding_document_config_generator`、`bidding_attachment_manifest` | 联合体配对；pause 进页；脱敏目录 |
| 项目合同 | `project_contract` | `12_project_contract.md` | project_contract generator | 合同 9222 / try_steps |
| 项目发布情况 | `node_publish` | `13_node_publish_status.md` | node_publish_* | 列表/详情采集 |

跨 TAB 弹窗 / iframe / 登录：`04_dialog_iframe.md`。OCR 边界：`05_ocr_and_tabs.md`。改前检查：`07_change_checklist.md`。

## 投标文件 / 中标结果两段式提醒

1. 段一采集 → 汇总弹窗（选防 OCR 或勾选行）→ 段二本地处理。  
2. **附件/OCR 处理完后**再 pause 进详情页（投标文件不得删「进入招标文件页面后继续」）。  
3. 输出目录：`…/4.投标文件/脱敏后投标文件存放/`。  
4. 细则：`drission-crawler` → `sites/gd-zbtb/two-stage-entry.md`。
