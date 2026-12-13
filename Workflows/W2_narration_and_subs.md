# القالب 2: من سكريبت إلى صوت نظيف وترجمة

## المدخلات
- `output/script.md` من القالب 1

## الخطوات

```bash
# 1. ولّد التعليق الصوتي
python Audio/03_tts.py --text-file output/script.md --out output/voice_raw.wav

# 2. نظّف الصوت (لا تتخطَّ هذه الخطوة أبداً)
python Audio/04_clean_audio.py --input output/voice_raw.wav --out output/voice.wav --denoise medium --trim-silence

# 3. ولّد الترجمة بدقة عالية
python Audio/02_transcribe.py --input output/voice.wav --model small --language ar --words --out-dir output

# 4. اضبط الترجمة للقراءة
python Video_Automation/09_subtitles.py --input output/voice.srt --out output/voice_fixed.srt --max-chars 38
```

## المخرجات
- `output/voice.wav`: التعليق الصوتي النهائي
- `output/voice_fixed.srt`: الترجمة المضبوطة

## المعايير قبل الانتقال للقالب 3
1. اسمع أول 10 ثوان وآخر 10 ثوان: هل الصوت واضح بلا طنين؟
2. افتح ملف SRT: هل كل سطر يُقرأ في لمحة واحدة؟
3. التوقيت: لا يسبق الصوت ولا يتأخر عنه.

## لو الصوت غير مقنع
- جرّب صوتاً آخر في Piper من صفحة الأصوات، ثم `--voice models/piper/اسم_الصوت.onnx`.
- جرّب Coqui TTS لو عندك كارت شاشة.
- اسجل بصوتك أنت، ثم شغّل نفس خطوات التنظيف والترجمة. النتيجة أفضل من أي TTS.
