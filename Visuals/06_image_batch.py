#!/usr/bin/env python3
"""
تجهيز دفعة صور بمقاس الفيديو، باستخدام Pillow فقط.

ثلاث طرق للملء:
  pad  : يضيف حدود بلون حول الصورة بدون قص (لا يضيع أي جزء)
  crop : يقص لملء الإطار بالكامل
  blur : يملأ الفراغ بنسخة مموهة من الصورة (الأنسب للريلز والشورتس)

أمثلة:
    python Visuals/06_image_batch.py --input-dir photos --out-dir output --size 1080x1920 --fit blur
    python Visuals/06_image_batch.py --input-dir photos --out-dir output --size 1920x1080 --text "العنوان"
"""

import argparse
import sys
from pathlib import Path

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def parse_size(value: str) -> tuple[int, int]:
    try:
        width, height = value.lower().split("x")
        return int(width), int(height)
    except ValueError:
        raise argparse.ArgumentTypeError("المقاس يجب أن يكون مثل 1080x1920")


def fit_pad(image, size, color):
    from PIL import Image
    canvas = Image.new("RGB", size, color)
    copy = image.copy()
    copy.thumbnail(size, Image.LANCZOS)
    canvas.paste(copy, ((size[0] - copy.width) // 2, (size[1] - copy.height) // 2))
    return canvas


def fit_crop(image, size):
    from PIL import Image
    ratio = max(size[0] / image.width, size[1] / image.height)
    resized = image.resize((max(1, int(image.width * ratio)), max(1, int(image.height * ratio))),
                           Image.LANCZOS)
    left = (resized.width - size[0]) // 2
    top = (resized.height - size[1]) // 2
    return resized.crop((left, top, left + size[0], top + size[1]))


def fit_blur(image, size):
    from PIL import Image, ImageFilter
    background = fit_crop(image, size).filter(ImageFilter.GaussianBlur(radius=28))
    foreground = image.copy()
    foreground.thumbnail(size, Image.LANCZOS)
    background.paste(foreground,
                     ((size[0] - foreground.width) // 2, (size[1] - foreground.height) // 2),
                     foreground if foreground.mode == "RGBA" else None)
    return background


def add_text(image, text, font_size):
    from PIL import ImageDraw, ImageFont
    draw = ImageDraw.Draw(image)
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except OSError:
        font = ImageFont.load_default()
    margin = int(image.height * 0.06)
    draw.text((margin, image.height - margin - font_size), text, fill="white", font=font)
    return image


def main() -> int:
    parser = argparse.ArgumentParser(description="تجهيز الصور لمقاس الفيديو")
    parser.add_argument("--input-dir", required=True, help="مجلد الصور الأصلية")
    parser.add_argument("--out-dir", default="output", help="مجلد الناتج")
    parser.add_argument("--size", type=parse_size, default=(1080, 1920),
                        help="المقاس مثل 1080x1920 أو 1920x1080")
    parser.add_argument("--fit", choices=["pad", "crop", "blur"], default="blur")
    parser.add_argument("--color", default="#000000", help="لون الحدود في وضع pad")
    parser.add_argument("--text", help="نص يكتب أسفل الصورة")
    parser.add_argument("--font-size", type=int, default=48)
    args = parser.parse_args()

    try:
        from PIL import Image
    except ImportError:
        print("Pillow غير مثبت. نفّذ: pip install pillow", file=sys.stderr)
        return 2

    source_dir = Path(args.input_dir)
    if not source_dir.is_dir():
        print(f"المجلد غير موجود: {source_dir}", file=sys.stderr)
        return 2

    files = sorted(p for p in source_dir.iterdir() if p.suffix.lower() in SUPPORTED)
    if not files:
        print("لا توجد صور في المجلد.", file=sys.stderr)
        return 1

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    done = 0
    for path in files:
        try:
            image = Image.open(path).convert("RGB")
        except Exception as exc:  # noqa: BLE001
            print(f"فشل فتح {path.name}: {exc}", file=sys.stderr)
            continue

        if args.fit == "pad":
            result = fit_pad(image, args.size, args.color)
        elif args.fit == "crop":
            result = fit_crop(image, args.size)
        else:
            result = fit_blur(image, args.size)

        if args.text:
            result = add_text(result, args.text, args.font_size)

        target = out_dir / f"{path.stem}_{args.size[0]}x{args.size[1]}.png"
        result.save(target)
        done += 1
        print(f"  {path.name} -> {target.name}")

    print(f"\nتم. {done} صورة بمقاس {args.size[0]}x{args.size[1]} في {out_dir}")
    return 0 if done else 1


if __name__ == "__main__":
    raise SystemExit(main())
