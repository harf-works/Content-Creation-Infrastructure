#!/usr/bin/env python3
"""
تنظيف وتحسين الصوت باستخدام FFmpeg فقط (لا مكتبات إضافية).

ما يفعله:
  1. حذف الترددات المنخفضة (هدير وضوضاء الميكروفون)
  2. تخفيض الضوضاء الخلفية
  3. ضبط مستوى الصوت إلى المعيار (loudnorm)
  4. قطع الصمت في البداية والنهاية، واختيارياً في المنتصف

أمثلة:
    python Audio/04_clean_audio.py --input raw.wav --out clean.wav
    python Audio/04_clean_audio.py --input raw.wav --out clean.wav --denoise strong --trim-silence
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

DENOISE_LEVELS = {
    "off": None,
    "light": "afftdn=nf=-25",
    "medium": "afftdn=nf=-20",
    "strong": "afftdn=nf=-15:tn=1",
}


def build_filter(args: argparse.Namespace) -> str:
    parts = ["highpass=f=80"]
    noise = DENOISE_LEVELS[args.denoise]
    if noise:
        parts.append(noise)
    if args.trim_silence:
        parts.append("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.2")
        parts.append("areverse")
        parts.append("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.2")
        parts.append("areverse")
    parts.append(f"loudnorm=I={args.loudness}:TP=-1.5:LRA=11")
    return ",".join(parts)


def main() -> int:
    parser = argparse.ArgumentParser(description="تنظيف وتحسين جودة الصوت")
    parser.add_argument("--input", required=True, help="ملف الصوت الأصلي")
    parser.add_argument("--out", default="output/clean.wav", help="ملف الناتج")
    parser.add_argument("--denoise", choices=list(DENOISE_LEVELS), default="medium")
    parser.add_argument("--loudness", type=float, default=-16.0,
                        help="مستوى الصوت المستهدف، -16 مناسب لليوتيوب")
    parser.add_argument("--trim-silence", action="store_true", help="قطع الصمت الزائد")
    parser.add_argument("--sample-rate", type=int, default=48000, help="معدل العينات")
    parser.add_argument("--mono", action="store_true", help="تحويل إلى قناة واحدة")
    parser.add_argument("--stereo", dest="mono", action="store_false", help="إبقاء ستيريو (افتراضي)")
    parser.set_defaults(mono=False)
    args = parser.parse_args()

    if not shutil.which("ffmpeg"):
        print("FFmpeg غير مثبت أو غير موجود في PATH. انظر SETUP_AR.md", file=sys.stderr)
        return 2

    source = Path(args.input)
    if not source.exists():
        print(f"الملف غير موجود: {source}", file=sys.stderr)
        return 2

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(source),
        "-af", build_filter(args),
        "-ar", str(args.sample_rate),
        "-ac", "1" if args.mono else "2",
        str(out_path),
    ]
    print("تشغيل FFmpeg ...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("فشل FFmpeg:", file=sys.stderr)
        print(result.stderr.strip()[-1200:], file=sys.stderr)
        return result.returncode

    print(f"تم: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
