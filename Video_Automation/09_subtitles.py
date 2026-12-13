#!/usr/bin/env python3
"""
تعديل ملفات الترجمة وحرقها في الفيديو.

يستخدم pysubs2 (MIT) للتعديل، و FFmpeg للحرق.

أمثلة:
    python Video_Automation/09_subtitles.py --input voice.srt --out voice_fixed.srt --max-chars 38
    python Video_Automation/09_subtitles.py --input voice.srt --video final.mp4 --out final_subbed.mp4
    python Video_Automation/09_subtitles.py --input voice.srt --out shifted.srt --shift 0.5
"""

import argparse
import math
import shutil
import subprocess
import sys
from pathlib import Path


def wrap_text(text: str, max_chars: int) -> str:
    """تقسيم السطر الطويل إلى أسطر متوازنة (سطرين عادة) مع الحفاظ على ترتيب الكلمات."""
    text = text.replace("\n", " ").strip()
    if len(text) <= max_chars:
        return text

    line_count = min(3, max(2, round(len(text) / max_chars)))
    target = len(text) / line_count
    words = text.split()
    lines, current = [], ""
    for index, word in enumerate(words):
        candidate = f"{current} {word}".strip()
        remaining_words = len(words) - index
        remaining_lines = line_count - len(lines) - 1
        # نقسم عند أقرب مسافة لطول السطر المستهدف، مع ترك كلمات كافية للأسطر الباقية
        if current and (len(candidate) > max_chars or
                        (remaining_lines > 0 and len(current) >= target and
                         remaining_words > remaining_lines)):
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return "\n".join(lines)


def probe_size(video_path: Path) -> tuple[int, int]:
    """قراءة مقاس الفيديو من ffprobe، وافتراض عمودي لو فشل."""
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height", "-of", "csv=p=0:s=x",
             str(video_path)],
            capture_output=True, text=True, check=True,
        )
        width, height = result.stdout.strip().split("x")[:2]
        return int(width), int(height)
    except Exception:  # noqa: BLE001
        return 1080, 1920


def escape_for_filter(path: Path) -> str:
    text = str(path.resolve()).replace("\\", "/")
    return text.replace(":", "\\:").replace("'", "\\'")


def main() -> int:
    parser = argparse.ArgumentParser(description="تعديل الترجمة وحرقها")
    parser.add_argument("--input", required=True, help="ملف الترجمة الأصلي")
    parser.add_argument("--out", help="ملف الترجمة الناتج")
    parser.add_argument("--video", help="فيديو لحرق الترجمة داخله")
    parser.add_argument("--max-chars", type=int, default=42, help="أقصى طول سطر")
    parser.add_argument("--shift", type=float, default=0.0,
                        help="تقديم أو تأخير التوقيت بالثواني (سالب = تقديم)")
    parser.add_argument("--min-duration", type=float, default=0.8,
                        help="أقل مدة للمقطع بالثواني")
    parser.add_argument("--sub-font-size", type=int, default=10,
                        help="حجم خط الترجمة عند الحرق، 10 مناسب للمقاسات العادية")
    args = parser.parse_args()

    source = Path(args.input)
    if not source.exists():
        print(f"ملف الترجمة غير موجود: {source}", file=sys.stderr)
        return 2

    if not args.out and not args.video:
        parser.error("مرّر --out أو --video")

    try:
        import pysubs2
    except ImportError:
        print("pysubs2 غير مثبت. نفّذ: pip install pysubs2", file=sys.stderr)
        return 2

    subs = pysubs2.load(str(source))
    if args.shift:
        subs.shift(s=args.shift)

    changed = 0
    for line in subs:
        original = line.text
        line.text = wrap_text(original, args.max_chars)
        if line.text != original:
            changed += 1
        if line.duration < args.min_duration * 1000:
            line.end = line.start + int(args.min_duration * 1000)

    srt_path = Path(args.out) if args.out else source.with_name(source.stem + "_fixed.srt")
    srt_path.parent.mkdir(parents=True, exist_ok=True)
    subs.save(str(srt_path), format_="srt")
    print(f"تم حفظ الترجمة: {srt_path} ({len(subs)} مقطع، {changed} سطر أعيد تقسيمه)")

    if not args.video:
        return 0

    if not shutil.which("ffmpeg"):
        print("FFmpeg غير مثبت، لا يمكن حرق الترجمة.", file=sys.stderr)
        return 2

    video_path = Path(args.video)
    if not video_path.exists():
        print(f"الفيديو غير موجود: {video_path}", file=sys.stderr)
        return 2

    out_video = video_path.with_name(video_path.stem + "_subbed.mp4")
    style = f"FontSize={args.sub_font_size},Outline=1.5,Shadow=0,MarginV=22"
    subtitle_filter = f"subtitles='{escape_for_filter(srt_path)}':force_style='{style}'"
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(video_path),
        "-vf", subtitle_filter,
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-c:a", "copy", "-movflags", "+faststart",
        str(out_video),
    ]
    print("حرق الترجمة في الفيديو ...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr.strip()[-1200:], file=sys.stderr)
        return result.returncode

    print(f"تم: {out_video}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
