#!/usr/bin/env bash
# تشغيل المشروع كاملاً بأمر واحد.
#
# الاستخدام:
#   bash Workflows/pipeline.sh "موضوع الفيديو" 5 input/images
#
# المعاملات: الموضوع، طول الفيديو بالدقائق، مجلد الصور (اختياري)
# كل ملفات العمل تُحفظ في مجلد output، ولا يمس أي شيء آخر في جهازك.

set -euo pipefail

TOPIC="${1:-}"
MINUTES="${2:-5}"
IMAGES="${3:-input/images}"

if [[ -z "$TOPIC" ]]; then
  echo "الاستخدام: bash Workflows/pipeline.sh \"موضوع الفيديو\" [الدقائق] [مجلد الصور]" >&2
  exit 2
fi

command -v python >/dev/null 2>&1 || { echo "بايثون غير مثبت. انظر SETUP_AR.md" >&2; exit 2; }
command -v ffmpeg >/dev/null 2>&1 || { echo "FFmpeg غير مثبت. انظر SETUP_AR.md" >&2; exit 2; }

mkdir -p output input

echo "== 1/6 كتابة السكريبت"
python Scripts/01_ideas_and_script.py --topic "$TOPIC" --minutes "$MINUTES" --out output/script.md

echo "== 2/6 توليد التعليق الصوتي"
python Audio/03_tts.py --text-file output/script.md --out output/voice_raw.wav

echo "== 3/6 تنظيف الصوت"
python Audio/04_clean_audio.py --input output/voice_raw.wav --out output/voice.wav --trim-silence

echo "== 4/6 توليد الترجمة"
python Audio/02_transcribe.py --input output/voice.wav --language ar --out-dir output

echo "== 5/6 تجهيز الصور"
if [[ -d "$IMAGES" ]] && [[ -n "$(ls -A "$IMAGES" 2>/dev/null || true)" ]]; then
  python Visuals/06_image_batch.py --input-dir "$IMAGES" --out-dir output/frames --size 1080x1920 --fit blur
else
  echo "مجلد الصور فاضي أو غير موجود، أضع صورة واحدة بلون هادئ مؤقتة."
  mkdir -p output/frames
  python - <<'PY'
from PIL import Image, ImageDraw
img = Image.new("RGB", (1080, 1920), "#101820")
draw = ImageDraw.Draw(img)
draw.rectangle((120, 760, 960, 1160), fill="#1d2b3a")
draw.rectangle((160, 800, 920, 1120), fill="#26405c")
img.save("output/frames/placeholder.png")
print("صورة مؤقتة: output/frames/placeholder.png")
PY
fi

echo "== 6/6 تجميع الفيديو"
python Video_Automation/08_make_video.py \
  --images output/frames \
  --audio output/voice.wav \
  --subs output/voice.srt \
  --out output/final.mp4 \
  --size 1080x1920

echo
echo "تم. الفيديو: output/final.mp4"
echo "السكريبت: output/script.md"
echo "الصوت: output/voice.wav"
echo "الترجمة: output/voice.srt"
