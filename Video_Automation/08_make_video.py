#!/usr/bin/env python3
"""
تجميع فيديو كامل من صور + تعليق صوتي، مع إمكانية حرق الترجمة.

يعتمد على FFmpeg فقط. يوزّع الصور بالتساوي على طول الصوت، ويضبط المقاس
والمعدل ليكون الملف مقبولاً على يوتيوب وتيك توك وريلز.

أمثلة:
    python Video_Automation/08_make_video.py --images output/frames --audio output/voice.wav --out output/final.mp4
    python Video_Automation/08_make_video.py --images frames --audio voice.wav --out final.mp4 --subs voice.srt --size 1080x1920
"""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("فشل الأمر:", " ".join(cmd[:6]), "...", file=sys.stderr)
        print(result.stderr.strip()[-1500:], file=sys.stderr)
        raise SystemExit(result.returncode)
    return result


def audio_duration(path: Path) -> float:
    result = run([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "json", str(path),
    ])
    return float(json.loads(result.stdout)["format"]["duration"])


def escape_for_filter(path: Path) -> str:
    """تهريب مسار ملف لاستخدامه داخل فلتر ffmpeg."""
    text = str(path.resolve()).replace("\\", "/")
    return text.replace(":", "\\:").replace("'", "\\'")


def main() -> int:
    parser = argparse.ArgumentParser(description="تجميع فيديو من صور وصوت")
    parser.add_argument("--images", required=True, help="مجلد الصور أو ملف صورة واحدة")
    parser.add_argument("--audio", required=True, help="ملف التعليق الصوتي")
    parser.add_argument("--out", default="output/final.mp4", help="ملف الفيديو الناتج")
    parser.add_argument("--subs", help="ملف ترجمة SRT لحرقها داخل الفيديو")
    parser.add_argument("--size", default="1080x1920", help="المقاس، افتراضي عمودي")
    parser.add_argument("--fps", type=int, default=30, help="عدد الإطارات في الثانية")
    parser.add_argument("--crf", type=int, default=20, help="الجودة، أقل = أفضل وأكبر")
    parser.add_argument("--transition", type=float, default=0.0,
                        help="مدة الانتقال بالثواني بين الصور (0 بدون)")
    parser.add_argument("--sub-font-size", type=int, default=10,
                        help="حجم خط الترجمة، 10 مناسب للمقاسات العادية")
    args = parser.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("FFmpeg أو ffprobe غير مثبت. انظر SETUP_AR.md", file=sys.stderr)
        return 2

    audio_path = Path(args.audio)
    if not audio_path.exists():
        print(f"ملف الصوت غير موجود: {audio_path}", file=sys.stderr)
        return 2

    image_source = Path(args.images)
    if image_source.is_dir():
        images = sorted(p for p in image_source.iterdir() if p.suffix.lower() in SUPPORTED)
    elif image_source.exists():
        images = [image_source]
    else:
        print(f"لم نجد الصور: {image_source}", file=sys.stderr)
        return 2

    if not images:
        print("لا توجد صور في المجلد.", file=sys.stderr)
        return 1

    width, height = (int(part) for part in args.size.lower().split("x"))
    duration = audio_duration(audio_path)
    per_image = duration / len(images)
    print(f"{len(images)} صورة، مدة الصوت {duration:.1f} ثانية، {per_image:.1f} ثانية للصورة")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        list_file = Path(tmp) / "images.txt"
        lines = []
        for image in images:
            safe = str(image.resolve()).replace("'", "'\\''")
            lines.append(f"file '{safe}'")
            lines.append(f"duration {per_image:.3f}")
        # آخر صورة تحتاج تكراراً بدون مدة حتى لا يقص ffmpeg آخر إطار
        safe_last = str(images[-1].resolve()).replace("'", "'\\''")
        lines.append(f"file '{safe_last}'")
        list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")

        filters = [
            f"scale={width}:{height}:force_original_aspect_ratio=decrease",
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=black",
            "format=yuv420p",
        ]
        if args.subs:
            subs_path = Path(args.subs)
            if not subs_path.exists():
                print(f"ملف الترجمة غير موجود: {subs_path}", file=sys.stderr)
                return 2
            style = f"FontSize={args.sub_font_size},Outline=1.5,Shadow=0,MarginV=22"
            filters.insert(
                2,
                f"subtitles='{escape_for_filter(subs_path)}':force_style='{style}'",
            )

        cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-f", "concat", "-safe", "0", "-i", str(list_file),
            "-i", str(audio_path),
            "-vf", ",".join(filters),
            "-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf),
            "-r", str(args.fps), "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k",
            "-shortest", "-movflags", "+faststart",
            str(out_path),
        ]
        print("تجميع الفيديو ...")
        run(cmd)

    size_mb = out_path.stat().st_size / (1024 * 1024)
    print(f"\nتم: {out_path} ({size_mb:.1f} ميجابايت)")
    print(f"المدة: {duration / 60:.1f} دقيقة، المقاس: {width}x{height}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
