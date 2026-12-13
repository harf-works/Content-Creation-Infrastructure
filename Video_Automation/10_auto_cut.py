#!/usr/bin/env python3
"""
حذف الصمت والأجزاء الميتة تلقائياً.

محركان:
  auto-editor : الأفضل للفيديو، يحافظ على التزامن (Unlicense)
  ffmpeg      : بدون تثبيت إضافي، مناسب للصوت فقط (LGPL)

أمثلة:
    python Video_Automation/10_auto_cut.py --input raw.mp4 --out cut.mp4
    python Video_Automation/10_auto_cut.py --input voice.wav --out voice_cut.wav --engine ffmpeg
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def run_auto_editor(source: Path, target: Path, threshold: float) -> int:
    cmd = [sys.executable, "-m", "auto_editor", str(source),
           "--output", str(target), "--silent-threshold", f"{threshold}%"]
    print("تشغيل auto-editor ...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("تعذر تشغيل auto-editor. ثبّته بـ: pip install auto-editor", file=sys.stderr)
        print(result.stderr.strip()[-800:], file=sys.stderr)
    return result.returncode


def run_ffmpeg(source: Path, target: Path, threshold_db: int) -> int:
    if not shutil.which("ffmpeg"):
        print("FFmpeg غير مثبت. انظر SETUP_AR.md", file=sys.stderr)
        return 2
    filt = (
        f"silenceremove=start_periods=1:start_threshold={threshold_db}dB:start_silence=0.15,"
        "areverse,"
        f"silenceremove=start_periods=1:start_threshold={threshold_db}dB:start_silence=0.15,"
        "areverse,"
        f"silenceremove=stop_periods=-1:stop_duration=0.6:stop_threshold={threshold_db}dB"
    )
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
           "-i", str(source), "-af", filt, str(target)]
    print("تشغيل FFmpeg ...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr.strip()[-1200:], file=sys.stderr)
    return result.returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="حذف الصمت من صوت أو فيديو")
    parser.add_argument("--input", required=True, help="ملف الصوت أو الفيديو")
    parser.add_argument("--out", required=True, help="ملف الناتج")
    parser.add_argument("--engine", choices=["auto-editor", "ffmpeg"], default="auto-editor")
    parser.add_argument("--threshold", type=float, default=4.0,
                        help="حد الصمت لـ auto-editor (نسبة، افتراضي 4)")
    parser.add_argument("--threshold-db", type=int, default=-40,
                        help="حد الصمت لـ ffmpeg بالديسيبل")
    args = parser.parse_args()

    source = Path(args.input)
    if not source.exists():
        print(f"الملف غير موجود: {source}", file=sys.stderr)
        return 2

    target = Path(args.out)
    target.parent.mkdir(parents=True, exist_ok=True)

    if args.engine == "ffmpeg":
        code = run_ffmpeg(source, target, args.threshold_db)
    else:
        code = run_auto_editor(source, target, args.threshold)

    if code != 0:
        return code
    if not target.exists():
        print("لم يُنتج ملف. راجع الرسائل أعلاه.", file=sys.stderr)
        return 1

    before = source.stat().st_size / 1024
    after = target.stat().st_size / 1024
    print(f"تم: {target} ({before:.0f} كيلوبايت -> {after:.0f} كيلوبايت)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
