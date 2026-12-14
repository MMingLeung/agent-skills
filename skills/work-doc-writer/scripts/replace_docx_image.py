#!/usr/bin/env python3
"""只替换 docx 内嵌图片，不重生成正文（用户已改 Word 时用）。

用法：
  python replace_docx_image.py <手册.docx> --from-shots <shots.json> --id 1-1
  python replace_docx_image.py <手册.docx> --media image1.png --image annotated/1-1.png
  python replace_docx_image.py <手册.docx> --from-shots shots.json --id 1-1 --dry-run

--from-shots：按 shots.json 里带 marks 的条目顺序对应 word/media/image1.png, image2.png, …
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import zipfile
from pathlib import Path


def _load_shots(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def _media_map_from_shots(spec: dict) -> dict[str, str]:
    """id -> imageN.png（仅统计有 marks 的 shot，与 build 插入顺序一致的常见情况）。"""
    mapping: dict[str, str] = {}
    n = 0
    for shot in spec.get("shots") or []:
        marks = shot.get("marks")
        # 无 marks 的展示图也会进 Word；与 build 顺序一致：每个 shot 一张
        n += 1
        sid = shot.get("id")
        if sid:
            mapping[sid] = f"image{n}.png"
    return mapping


def replace_media(docx: Path, media_name: str, image: Path, *, dry_run: bool) -> None:
    member = f"word/media/{media_name}"
    if not image.is_file():
        raise FileNotFoundError(f"图片不存在: {image}")
    with zipfile.ZipFile(docx, "r") as zin:
        names = zin.namelist()
        if member not in names:
            raise KeyError(f"docx 内无 {member}；现有: {[n for n in names if n.startswith('word/media/')]}")
        if dry_run:
            old = len(zin.read(member))
            print(f"DRY_RUN would replace {member} ({old} bytes) <- {image} ({image.stat().st_size} bytes)")
            return
    tmp = docx.with_suffix(docx.suffix + ".tmp_replace")
    if tmp.exists():
        tmp.unlink()
    new_bytes = image.read_bytes()
    with zipfile.ZipFile(docx, "r") as zin, zipfile.ZipFile(
        tmp, "w", compression=zipfile.ZIP_DEFLATED
    ) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename == member:
                data = new_bytes
                print(f"replaced {member} -> {len(data)} bytes from {image}")
            zout.writestr(info, data)
    shutil.move(str(tmp), str(docx))
    print(f"OK {docx}")


def main() -> int:
    ap = argparse.ArgumentParser(description="只替换 docx media，不改正文")
    ap.add_argument("docx", type=Path)
    ap.add_argument("--from-shots", type=Path, default=None)
    ap.add_argument("--id", default=None, help="shots.json 中的图 id，如 1-1")
    ap.add_argument("--media", default=None, help="如 image1.png")
    ap.add_argument("--image", type=Path, default=None, help="新 png 路径")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    docx = args.docx.resolve()
    if not docx.is_file():
        print(f"FAIL 找不到 {docx}", file=sys.stderr)
        return 1

    media = args.media
    image = args.image
    if args.from_shots:
        spec = _load_shots(args.from_shots.resolve())
        root = args.from_shots.resolve().parent
        mapping = _media_map_from_shots(spec)
        if not args.id:
            print("FAIL --from-shots 需要 --id", file=sys.stderr)
            return 1
        if args.id not in mapping:
            print(f"FAIL shots 中无 id={args.id}；有 {sorted(mapping)}", file=sys.stderr)
            return 1
        media = mapping[args.id]
        if image is None:
            out_dir = spec.get("output_dir") or "annotated"
            image = root / out_dir / f"{args.id}.png"
        print(f"map id={args.id} -> word/media/{media}")
    if not media or image is None:
        print("FAIL 需要 (--from-shots --id) 或 (--media 与 --image)", file=sys.stderr)
        return 1
    try:
        replace_media(docx, media, Path(image).resolve(), dry_run=args.dry_run)
    except (FileNotFoundError, KeyError) as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
