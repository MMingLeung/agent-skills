"""LIVE：ipm-regulatory-router 技能包结构与联接可用（无命令行参数）。"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = SKILL_ROOT / "output" / "_live_skill_pack_ok"
CURSOR_LINK = Path.home() / ".cursor" / "skills" / "ipm-regulatory-router"

REQUIRED = (
    "SKILL.md",
    "evals/evals.json",
    "references/tab-route.md",
    "references/config-gen-contract.md",
    "references/closing-checklist.md",
)


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    errors: list[str] = []
    for rel in REQUIRED:
        path = SKILL_ROOT / rel
        if not path.is_file():
            errors.append(f"missing {rel}")
    evals_path = SKILL_ROOT / "evals" / "evals.json"
    evals_ok = False
    evals_count = 0
    if evals_path.is_file():
        try:
            data = json.loads(evals_path.read_text(encoding="utf-8"))
            evals = data.get("evals") or []
            evals_count = len(evals)
            if data.get("skill_name") != "ipm-regulatory-router":
                errors.append("skill_name mismatch")
            if evals_count < 5:
                errors.append(f"evals count {evals_count} < 5")
            triggers = [e.get("should_trigger") for e in evals]
            if True not in triggers or False not in triggers:
                errors.append("evals need both should_trigger true and false")
            evals_ok = not any(
                err.startswith("skill_name") or err.startswith("evals") for err in errors
            )
        except json.JSONDecodeError as exc:
            errors.append(f"evals json: {exc}")
    skill_text = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    for needle in (
        "ipm-regulatory-router",
        "不保存、不提交、不发布",
        "closing-checklist",
        "config-gen-contract",
    ):
        if needle not in skill_text and needle.replace("、", "") not in skill_text.replace("、", ""):
            # soft: 禁令句式允许略有差异
            if needle == "不保存、不提交、不发布" and "不保存" in skill_text and "不发布" in skill_text:
                continue
            if needle.startswith("closing") or needle.startswith("config"):
                if f"references/{needle}.md" in skill_text or needle in skill_text:
                    continue
            errors.append(f"SKILL.md missing marker: {needle}")
    link_ok = CURSOR_LINK.exists()
    if not link_ok:
        errors.append(f"cursor link missing: {CURSOR_LINK}")
    else:
        linked_skill = CURSOR_LINK / "SKILL.md"
        if not linked_skill.is_file():
            errors.append("cursor link has no SKILL.md")

    ok = not errors
    payload = {
        "ok": ok,
        "checked_at": datetime.now().isoformat(timespec="seconds"),
        "skill_root": str(SKILL_ROOT),
        "cursor_link": str(CURSOR_LINK),
        "evals_ok": evals_ok,
        "evals_count": evals_count,
        "errors": errors,
    }
    live_path = OUT_DIR / "live_result.json"
    live_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    marker = OUT_DIR / ("LIVE_OK.txt" if ok else "LIVE_FAIL.txt")
    marker.write_text(("LIVE_OK\n" if ok else "LIVE_FAIL\n") + "\n".join(errors), encoding="utf-8")
    print(marker.read_text(encoding="utf-8").strip())
    print(live_path)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
