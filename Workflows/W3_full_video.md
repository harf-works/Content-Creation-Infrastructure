# القالب 3: الفيديو الكامل من الصفر

## المدخلات
- موضوع
- عدد الصور (10 صور لكل 3 دقائق تقريباً)

## الخطوات

```bash
# 1. السكريبت
python Scripts/01_ideas_and_script.py --topic "موضوعك" --minutes 5 --out output/script.md

# 2. الصوت والترجمة
python Audio/03_tts.py --text-file output/script.md --out output/voice_raw.wav
python Audio/04_clean_audio.py --input output/voice_raw.wav --out output/voice.wav --trim-silence
python Audio/02_transcribe.py --input output/voice.wav --language ar --out-dir output

# 3. الصور: ضع صورك في مجلد input/images ثم جهّزها
python Visuals/06_image_batch.py --input-dir input/images --out-dir output/frames --size 1080x1920 --fit blur

# 4. لو عندك صور بخلفية وتريد إزالتها
python Visuals/05_remove_background.py --input-dir input/raw --out-dir output/cutouts

# 5. التجميع النهائي مع الترجمة محروقة
python Video_Automation/08_make_video.py \
  --images output/frames \
  --audio output/voice.wav \
  --subs output/voice.srt \
  --out output/final.mp4 \
  --size 1080x1920
```

## المخرجات
`output/final.mp4` جاهز للرفع.

## قائمة الفحص قبل النشر
- [ ] الصوت مسموع بوضوح على سماعة الهاتف، لا على السماعات الكبيرة فقط.
- [ ] الترجمة لا تغطي وجوه الأشخاص أو العناصر المهمة.
- [ ] أول 3 ثوان فيها صورة قوية، لا شاشة سوداء.
- [ ] المدة النهائية مناسبة للمنصة (ريلز وشورتس: أقل من 60 ثانية، يوتيوب: حسب المحتوى).
- [ ] لا موسيقى محمية بحقوق في الخلفية.
- [ ] لا بيانات خاصة ظاهرة في أي صورة أو لقطة شاشة.

## الحجم والضغط
الفيديو العمودي 1080x1920 بجودة `--crf 20` يعطي حوالي 5 إلى 8 ميجابايت لكل دقيقة. لو الملف كبيراً، ارفع `--crf` إلى 23، ولا تنزل بدقة الفيديو.
