# IPM CONFIG 生成契约（短）

改 `scripts/*_config_generator.py`、GUI 拼装的填报 JSON、或 `engine` 对新 action 的读取时遵守：

## 必守

1. **参数写进步骤字典**，运行时从 CONFIG/变量读；独立工具脚本才用文件顶配置（见业务仓 `AGENTS.md`）。  
2. **不要手改历史** `*.generated.json` 当长期方案；改生成器后重新生成。  
3. 关键变量名保持稳定（例：`bidding_candidate_summary`、`bidding_attachment_manifest`）；改名须同步 engine、GUI、专题与测试。  
4. `optional` / `on_error` / `retry` 与产品口径一致：可恢复失败用 `prompt_retry_skip` 或约定 continue；缺清单变量导致的后续步失败应修根因，而非无限 skip。  
5. 默认步骤 **不** 自动保存/提交/发布；pause 文案短、`prompt` 置空。  
6. 投标文件填报：保留「生成投标文件附件清单」后的 pause；`output_dir` 指向 `脱敏后投标文件存放`。

## 验收

- 定向单测覆盖生成步骤名/变量。  
- LIVE：能跑对应 `_tmp_live_*` 或配方卡；有交付则 sync 后再验。
