#!/usr/bin/env python3
"""
توليد تعليق صوتي من نص، محلياً وبلا أي مفتاح.

المحركان:
  piper   : جودة عالية، سريع، يحتاج تنزيل ملف صوت مرة واحدة (GPL-3.0)
  espeak  : يعمل فوراً بجودة أقل للتجربة (GPL-3.0)

أمثلة:
    python Audio/03_tts.py --text "مرحباً بكم" --out output/voice.wav
    python Audio/03_tts.py --text-file output/script.md --out output/voice.wav
    python Audio/03_tts.py --text-file script.md --out voice.wav --engine espeak

تنزيل صوت Piper عربي (مرة واحدة):
    python -m piper.download_voices ar_JO-kareem-medium --data-dir models/piper
"""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def read_text(args: argparse.Namespace) -> str:
    if args.text:
        return args.text
    raw = Path(args.text_file).read_text(encoding="utf-8")
    cleaned = []
    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", "```", "---", "|")):
            continue
        cleaned.append(stripped)
    return "\n".join(cleaned)


def find_voice(data_dir: Path) -> Path | None:
    if not data_dir.exists():
        return None
    voices = sorted(data_dir.glob("*.onnx"))
    return voices[0] if voices else None


def synth_piper(text: str, out_path: Path, data_dir: Path, voice: Path | None) -> int:
    piper_cmd = shutil.which("piper")
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as handle:
        handle.write(text)
        text_file = Path(handle.name)

    try:
        if piper_cmd:
            cmd = [piper_cmd, "--output_file", str(out_path)]
            if voice:
                cmd += ["--model", str(voice)]
            if data_dir.exists():
                cmd += ["--data-dir", str(data_dir)]
            cmd += ["--input_file", str(text_file)]
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode != 0:
                print(result.stderr.strip()[-800:], file=sys.stderr)
                return result.returncode
            return 0

        # بعض الإصدارات توفر piper كوحدة بايثون فقط
        cmd = [sys.executable, "-m", "piper", "--output_file", str(out_path),
               "--input_file", str(text_file)]
        if voice:
            cmd += ["--model", str(voice)]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print("تعذر تشغيل Piper. ثبّته بـ: pip install piper-tts", file=sys.stderr)
            print(result.stderr.strip()[-800:], file=sys.stderr)
            return result.returncode
        return 0
    finally:
        text_file.unlink(missing_ok=True)


def synth_espeak(text: str, out_path: Path, language: str) -> int:
    espeak_cmd = shutil.which("espeak-ng") or shutil.which("espeak")
    if not espeak_cmd:
        print("espeak-ng غير مثبت. ثبّته من مدير الحزم في نظامك.", file=sys.stderr)
        return 2
    cmd = [espeak_cmd, "-v", language, "-s", "150", "-w", str(out_path), text]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr.strip()[-800:], file=sys.stderr)
    return result.returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="توليد تعليق صوتي محلي")
    parser.add_argument("--text", help="النص المباشر")
    parser.add_argument("--text-file", help="ملف نصي (Markdown مقبول)")
    parser.add_argument("--out", default="output/voice.wav", help="ملف الصوت الناتج")
    parser.add_argument("--engine", choices=["piper", "espeak"], default="piper")
    parser.add_argument("--data-dir", default="models/piper", help="مجلد ملفات أصوات Piper")
    parser.add_argument("--voice", help="مسار ملف .onnx لو أردت تحديد الصوت يدوياً")
    parser.add_argument("--language", default="ar", help="لغة espeak، مثل ar أو en")
    args = parser.parse_args()

    if not args.text and not args.text_file:
        parser.error("مرّر --text أو --text-file")

    text = read_text(args)
    if not text.strip():
        print("النص فارغ بعد التنظيف.", file=sys.stderr)
        return 2

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"توليد {len(text.split())} كلمة بمحرك {args.engine} ...")
    if args.engine == "espeak":
        code = synth_espeak(text, out_path, args.language)
    else:
        data_dir = Path(args.data_dir)
        voice = Path(args.voice) if args.voice else find_voice(data_dir)
        if not voice:
            print("لم نجد ملف صوت Piper في " + str(data_dir), file=sys.stderr)
            print("نزّل صوتاً مرة واحدة بهذا الأمر ثم أعد المحاولة:", file=sys.stderr)
            print("  python -m piper.download_voices ar_JO-kareem-medium --data-dir models/piper",
                  file=sys.stderr)
            print("أو استخدم --engine espeak للتجربة السريعة.", file=sys.stderr)
            return 2
        code = synth_piper(text, out_path, data_dir, voice)

    if code != 0:
        return code
    if not out_path.exists():
        print("لم يُنتج ملف صوت. راجع الرسائل أعلاه.", file=sys.stderr)
        return 1

    print(f"تم: {out_path} ({out_path.stat().st_size / 1024:.0f} كيلوبايت)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
