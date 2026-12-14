# IPM 收工检查（路由层）

```text
- [ ] 单测/定向脚本（若有）已跑
- [ ] 行为有变 → CURRENT_HANDOFF + 受影响专题已更新
- [ ] 本机 ipm 配方卡：按改动范围跑 LIVE（最后一步）
- [ ] 监管网源码有交付约定 → delivery/sync_delivery.py（或 AGENTS 规定的子包 sync）
- [ ] 总包/子包若需刷新 → 对应 _tmp_sync_* ；sync 后资源检查 OK
- [ ] 回复三行：单测 / 实产物（LIVE 路径）/ 交付物实跑（或「不适用/未做+原因」）
- [ ] 未把 pytest、SYNC_OK、探针 txt 写成实页成功
- [ ] 未擅自保存/提交/发布监管网表单
```

配方卡入口：`dev-review-verify/references/projects/INDEX.md` → `ipm/live-recipes.md`、`ipm/delivery.md`。
