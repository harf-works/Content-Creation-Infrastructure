# مجلد الصوت

ثلاث مهام: تحويل الصوت إلى نص، توليد تعليق صوتي، وتنظيف الصوت.

## الأدوات

| الأداة | وظيفتها هنا | الترخيص |
|---|---|---|
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | تفريغ الصوت إلى نص بسرعة | MIT |
| [whisperX](https://github.com/m-bain/whisperX) | توقيت لكل كلمة، للترجمة الدقيقة | BSD-2-Clause |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | تعليق صوتي سريع على الجهاز | GPL-3.0 |
| [Coqui TTS](https://github.com/idiap/coqui-ai-TTS) | تعليق صوتي متقدم | MPL-2.0 |
| [espeak-ng](https://github.com/espeak-ng/espeak-ng) | بديل فوري بسيط | GPL-3.0 |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | تنظيف وضبط الصوت | LGPL-2.1+ |
| [Demucs](https://github.com/adefossez/demucs) | فصل الصوت عن الموسيقى | MIT |
| [pedalboard](https://github.com/spotify/pedalboard) | مؤثرات تحسين الجودة | GPL-3.0 |

## الملفات الجاهزة

### `02_transcribe.py` تحويل الصوت أو الفيديو إلى نص
```bash
python Audio/02_transcribe.py --input video.mp4 --out-dir output
python Audio/02_transcribe.py --input voice.wav --model medium --language ar
```
الناتج: `*.txt` نص عادي، `*.srt` ترجمة جاهزة، `*.json` بيانات كاملة.

- `--model`: tiny, base, small, medium, large-v3. ابدأ بـ small، وارفعه لو الدقة ضعيفة.
- `--language ar`: يحدد اللغة، ويجعل التفريغ أسرع وأدق. اتركه فارغاً للكشف التلقائي.
- `--words`: يضيف توقيت كل كلمة (مفيد للترجمة الاحترافية).

### `03_tts.py` توليد تعليق صوتي من نص
```bash
python Audio/03_tts.py --text "مرحباً بكم في الفيديو" --out output/voice.wav
python Audio/03_tts.py --text-file output/script.md --out output/voice.wav
python Audio/03_tts.py --text-file script.md --out voice.wav --engine espeak
```
- `--engine piper`: الجودة الأفضل، يحتاج تنزيل ملف صوت مرة واحدة.
- `--engine espeak`: يعمل فوراً بجودة أقل، للتجربة السريعة.

### `04_clean_audio.py` تنظيف وتحسين الصوت
```bash
python Audio/04_clean_audio.py --input raw.wav --out clean.wav
python Audio/04_clean_audio.py --input raw.wav --out clean.wav --trim-silence
python Audio/04_clean_audio.py --input raw.wav --out clean.wav --denoise strong --loudness -14
```
ما يفعله: حذف الترددات المنخفضة، تخفيض الضوضاء، ضبط مستوى الصوت للمعايير، وقطع الصمت الطويل.

## القاعدة
الصوت دائماً يمر على `04_clean_audio.py` قبل الدخول في المونتاج. هذا الفرق بين فيديو هاوٍ وفيديو محترم.
