#!/usr/bin/env python3
"""
إزالة خلفية الصور باستخدام rembg (MIT، محلي بالكامل).

يعمل على ملف واحد أو على مجلد كامل، وينتج PNG شفافاً.

أمثلة:
    python Visuals/05_remove_background.py --input photo.jpg --out-dir output
    python Visuals/05_remove_background.py --input-dir photos --out-dir output --model isnet-general-use
"""

import argparse
import sys
from pathlib import Path

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def main() -> int:
    parser = argparse.ArgumentParser(description="إزالة خلفية الصور")
    parser.add_argument("--input", help="ملف صورة واحد")
    parser.add_argument("--input-dir", help="مجلد صور")
    parser.add_argument("--out-dir", default="output", help="مجلد الناتج")
    parser.add_argument("--model", default="u2net",
                        help="u2net أو isnet-general-use أو u2net_human_seg")
    parser.add_argument("--alpha-matting", action="store_true",
                        help="حواف أدق للشعر (أبطأ)")
    args = parser.parse_args()

    if not args.input and not args.input_dir:
        parser.error("مرّر --input أو --input-dir")

    try:
        from rembg import new_session, remove
    except ImportError:
        print("rembg غير مثبت. نفّذ: pip install rembg", file=sys.stderr)
        return 2

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.input:
        files = [Path(args.input)]
    else:
        folder = Path(args.input_dir)
        if not folder.is_dir():
            print(f"المجلد غير موجود: {folder}", file=sys.stderr)
            return 2
        files = sorted(p for p in folder.iterdir() if p.suffix.lower() in SUPPORTED)

    if not files:
        print("لا توجد صور للعمل عليها.", file=sys.stderr)
        return 1

    print(f"تحميل الموديل {args.model} (أول مرة ينزّله) ...")
    session = new_session(args.model)

    done = 0
    for source in files:
        if not source.exists():
            print(f"تخطي (غير موجود): {source}", file=sys.stderr)
            continue
        try:
            result = remove(source.read_bytes(), session=session, alpha_matting=args.alpha_matting)
        except Exception as exc:  # noqa: BLE001
            print(f"فشل {source.name}: {exc}", file=sys.stderr)
            continue
        target = out_dir / f"{source.stem}.png"
        target.write_bytes(result)
        done += 1
        print(f"  {source.name} -> {target.name}")

    print(f"\nتم. {done} صورة في {out_dir}")
    return 0 if done else 1


if __name__ == "__main__":
    raise SystemExit(main())
