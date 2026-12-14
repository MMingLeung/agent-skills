# 版本留底约定

## 结论

**优先用本 skill 目录的 Git**；重大改版再额外落一份 `_archive/<日期>-<标签>/` 快照，方便不翻命令行也能对照。

不要只靠「整夹复制一份」当长期方案：难 diff、易散落、容易和现行文件搞混。

## 何时用什么

| 方式 | 何时 |
|---|---|
| **Git（本目录）** | 日常改 `SKILL.md` / 模板 / 脚本；要 diff、回滚、提交说明 |
| **`_archive/<date>-tag/`** | 体裁或路由大变（如新增 `declaration`）；只拷改过的决策文件 + 短 README |
| **整夹复制** | 不推荐作常规；仅临时外带备份 |

## 全局建议（`~/.cursor/skills`）

- 常改的 skill（如本 skill）各自建 Git，粒度清晰。
- 很少动的 skill 不必强行建库。
- 暂不建议把整个 `skills` 目录打成一个大仓：技能互不相关，历史会缠在一起。

## 本 skill 已有留底

- [`_archive/2026-12-04-pre-declaration/`](_archive/2026-12-04-pre-declaration/)：加入竞赛成果申报书（`declaration`）之前的关键文稿。
