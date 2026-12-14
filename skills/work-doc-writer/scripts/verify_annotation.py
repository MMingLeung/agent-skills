#!/usr/bin/env python3
"""apply 后硬复核标注图：竖红线对齐 box 左右；可选 inside_roi 必须在框内。

用法：
  python verify_annotation.py <shots.json> [--id 1-1] [--json-out path]

退出码：0 全部通过；1 有失败。Read/缩略图口述与本脚本冲突时以本脚本（像素）为准。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

# 与 annotate.py 一致
RED = (230, 27, 27)


def _load_shots(path: Path) -> dict:
    text = path.read_text(encoding="utf-8-sig")
    return json.loads(text)


def _is_red(px: np.ndarray, tol: int = 40) -> bool:
    return bool(
        int(px[0]) >= RED[0] - tol
        and int(px[1]) <= RED[1] + tol
        and int(px[2]) <= RED[2] + tol
        and int(px[0]) > int(px[1]) + 80
        and int(px[0]) > int(px[2]) + 80
    )


def _edge_red_count(
    arr: np.ndarray, x: int, y0: int, y1: int, *, half_w: int = 3
) -> int:
    h, w = arr.shape[:2]
    x0 = max(0, x - half_w)
    x1 = min(w, x + half_w + 1)
    y0 = max(0, y0)
    y1 = min(h, y1)
    if x1 <= x0 or y1 <= y0:
        return 0
    band = arr[y0:y1, x0:x1]
    count = 0
    for row in band:
        for px in row:
            if _is_red(px):
                count += 1
    return count


def _box_ok(arr: np.ndarray, box: list[int], line_w: int) -> tuple[bool, str]:
    x0, y0, x1, y1 = (int(v) for v in box)
    h, w = arr.shape[:2]
    if x0 < 0 or y0 < 0 or x1 > w or y1 > h or x1 <= x0 or y1 <= y0:
        return False, f"box 越界或无效 {box} 相对图 {w}x{h}"
    min_need = max(8, (y1 - y0) // 8)
    half = max(2, line_w)
    left = _edge_red_count(arr, x0, y0, y1, half_w=half)
    right = _edge_red_count(arr, x1, y0, y1, half_w=half)
    if left < min_need:
        return False, f"左边无足够红线 x={x0} count={left} need>={min_need}"
    if right < min_need:
        return False, f"右边无足够红线 x={x1} count={right} need>={min_need}"
    return True, f"L={left} R={right}"


def _roi_inside(box: list[int], roi: list[int]) -> tuple[bool, str]:
    bx0, by0, bx1, by1 = (int(v) for v in box)
    rx0, ry0, rx1, ry1 = (int(v) for v in roi)
    if rx0 < bx0 or ry0 < by0 or rx1 > bx1 or ry1 > by1:
        return False, f"inside_roi {roi} 不在 box {box} 内"
    return True, "roi⊆box"


def verify_shot(
    root: Path, shot: dict, *, spec_line_w: int | None
) -> list[dict]:
    results: list[dict] = []
    marks = shot.get("marks") or []
    if not marks:
        return [
            {
                "id": shot.get("id"),
                "ok": True,
                "detail": "无 marks，跳过",
            }
        ]
    out_dir = root / (shot.get("output_dir") or "annotated")
    # output_dir may be on spec root
    ann_path = out_dir / f"{shot['id']}.png"
    if not ann_path.is_file():
        # shots.json output_dir is relative to shots.json parent
        return [
            {
                "id": shot.get("id"),
                "ok": False,
                "detail": f"标注图不存在: {ann_path}",
            }
        ]
    arr = np.asarray(Image.open(ann_path).convert("RGB"))
    line_w = int(shot.get("line_width") or spec_line_w or max(3, round(arr.shape[1] / 340)))
    for i, mark in enumerate(marks):
        box = mark.get("box")
        if not box:
            results.append(
                {
                    "id": shot.get("id"),
                    "mark": i,
                    "ok": True,
                    "detail": "无 box",
                }
            )
            continue
        ok, detail = _box_ok(arr, box, line_w)
        item = {
            "id": shot.get("id"),
            "mark": i,
            "label": (mark.get("label") or "")[:24],
            "box": box,
            "ok": ok,
            "detail": detail,
        }
        roi = mark.get("inside_roi") or mark.get("verify", {}).get("inside_roi")
        if ok and roi:
            ok2, d2 = _roi_inside(box, roi)
            item["ok"] = ok2
            item["detail"] = f"{detail}; {d2}"
            if not ok2:
                item["detail"] = d2
        results.append(item)
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description="硬复核 annotate.py apply 产物")
    ap.add_argument("shots_json", type=Path)
    ap.add_argument("--id", action="append", dest="ids", help="只复核指定 id，可多次")
    ap.add_argument("--json-out", type=Path, default=None)
    args = ap.parse_args()
    path = args.shots_json.resolve()
    if not path.is_file():
        print(f"FAIL 找不到 {path}", file=sys.stderr)
        return 1
    spec = _load_shots(path)
    root = path.parent
    # honor top-level output_dir by rewriting per-shot if missing
    default_out = spec.get("output_dir") or "annotated"
    shots = spec.get("shots") or []
    if args.ids:
        want = set(args.ids)
        shots = [s for s in shots if s.get("id") in want]
        missing = want - {s.get("id") for s in shots}
        if missing:
            print(f"FAIL 无此 id: {sorted(missing)}", file=sys.stderr)
            return 1
    all_rows: list[dict] = []
    for shot in shots:
        if "output_dir" not in shot:
            shot = {**shot, "output_dir": default_out}
        # resolve output relative to shots.json dir
        shot_run = dict(shot)
        out_rel = Path(shot_run["output_dir"])
        if not out_rel.is_absolute():
            # verify_shot joins root / output_dir
            pass
        rows = verify_shot(root, shot_run, spec_line_w=spec.get("line_width"))
        all_rows.extend(rows)

    failed = [r for r in all_rows if not r.get("ok")]
    for r in all_rows:
        flag = "OK" if r.get("ok") else "FAIL"
        print(
            f"{flag}\tid={r.get('id')}\tmark={r.get('mark')}\t"
            f"{r.get('label', '')}\t{r.get('detail')}"
        )
    summary = {
        "shots_json": str(path),
        "checked": len(all_rows),
        "failed": len(failed),
        "rows": all_rows,
        "pixel_over_read": True,
        "note": "Read/缩略图与本结果冲突时以像素（本脚本）为准",
    }
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(
            json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"JSON {args.json_out}")
    if failed:
        print(f"RESULT failed={len(failed)} checked={len(all_rows)}")
        return 1
    print(f"RESULT failed=0 checked={len(all_rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
