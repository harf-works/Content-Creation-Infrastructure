# مجلد الفيديو والترجمة

هنا يتم تجميع كل شيء: صور + تعليق صوتي + ترجمة = فيديو نهائي.

## الأدوات

| الأداة | وظيفتها هنا | الترخيص |
|---|---|---|
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | كل عمليات الدمج والقص والضغط | LGPL-2.1+ |
| [MoviePy](https://github.com/Zulko/moviepy) | مونتاج ببايثون للاستخدام المتقدم | MIT |
| [auto-editor](https://github.com/WyattBlue/auto-editor) | حذف الصمت والأجزاء الميتة تلقائياً | Unlicense |
| [pysubs2](https://github.com/tkarabela/pysubs2) | تعديل ملفات الترجمة | MIT |
| [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | حفظ قرارات المونتاج بصيغة موحدة | Apache-2.0 |
| [Shotcut](https://github.com/mltframework/shotcut) | تعديل يدوي بعد المونتاج الآلي | GPL-3.0 |

## الملفات الجاهزة

### `08_make_video.py` تجميع فيديو من صور وصوت
```bash
python Video_Automation/08_make_video.py --images output/frames --audio output/voice.wav --out output/final.mp4
python Video_Automation/08_make_video.py --images output/frames --audio voice.wav --out final.mp4 --subs output/voice.srt --size 1080x1920
```
- يوزّع الصور بالتساوي على طول الصوت تلقائياً.
- `--subs` يحرق الترجمة داخل الصورة.
- `--zoom` يضيف حركة تقريب بطيئة (يحتاج FFmpeg حديث).
- `--fps 30` و `--crf 20` للتحكم في الحجم والجودة.

### `09_subtitles.py` إصلاح الترجمة وحرقها
```bash
python Video_Automation/09_subtitles.py --input output/voice.srt --out output/voice_fixed.srt --max-chars 38
python Video_Automation/09_subtitles.py --input voice.srt --video final.mp4 --out final_subbed.mp4
```
- يقسم السطور الطويلة تلقائياً.
- `--shift 0.5` يقدّم أو يؤخر التوقيت بالثواني.
- `--video` ينتج فيديو بالترجمة محروقة.

### `10_auto_cut.py` حذف الصمت
```bash
python Video_Automation/10_auto_cut.py --input raw.mp4 --out cut.mp4
python Video_Automation/10_auto_cut.py --input voice.wav --out voice_cut.wav --engine ffmpeg
```
- `--engine auto-editor`: الأفضل للفيديو، يحذف الصمت ويحافظ على التزامن.
- `--engine ffmpeg`: يعمل بدون تثبيت إضافي، مناسب للصوت فقط.

## الترتيب الصحيح للعمليات

```
1. سكريبت      -> Scripts/
2. تعليق صوتي  -> Audio/03_tts.py
3. تنظيف الصوت -> Audio/04_clean_audio.py
4. ترجمة       -> Audio/02_transcribe.py (ينتج SRT)
5. صور         -> Visuals/
6. تجميع       -> Video_Automation/08_make_video.py
7. ضبط الترجمة -> Video_Automation/09_subtitles.py
```
