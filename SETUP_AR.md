# التثبيت خطوة بخطوة

اتبع الخطوات بالترتيب. مرة واحدة فقط، وبعدها كل القوالب تعمل.

---

## الخطوة 1: تثبيت بايثون

نستخدم **Python 3.12** لأن كل الأدوات تدعمها.

**ويندوز:**
1. افتح https://www.python.org/downloads/release/python-3129/
2. انزل **Windows installer (64-bit)** وشغّله.
3. في أول شاشة، علّم على المربع المكتوب عليه **Add python.exe to PATH** قبل أي شيء.
4. اضغط **Install Now** وانتظر حتى تنتهي.

**ماك:**
```bash
brew install python@3.12
```

**لينكس (أوبنتو أو دبيان):**
```bash
sudo apt update && sudo apt install -y python3.12 python3.12-venv
```

**للتأكد أنه ثُبّت:** افتح Terminal (أو PowerShell في ويندوز) واكتب:
```bash
python --version
```
لازم يظهر رقم يبدأ بـ 3.12.

---

## الخطوة 2: تثبيت FFmpeg

FFmpeg هو المحرك الذي يعالج كل الصوت والفيديو. بدونه لا يعمل شيء.

**ويندوز (PowerShell):**
```powershell
winget install Gyan.FFmpeg
```

**ماك:**
```bash
brew install ffmpeg
```

**لينكس:**
```bash
sudo apt install -y ffmpeg
```

**للتأكد:** اكتب `ffmpeg -version`، لازم يظهر سطر فيه رقم إصدار. لو ظهر خطأ، أغلق النافذة وافتحها من جديد.

---

## الخطوة 3: تنزيل المستودع

**بطريقة سهلة بدون أوامر:**
1. افتح صفحة المستودع على GitHub.
2. اضغط الزر الأخضر **Code**.
3. اختر **Download ZIP**.
4. فك الضغط في مكان ثابت، مثلاً `C:\Projects\Content-Creation-Infrastructure`.

**بطريقة Git (لو عندك Git):**
```bash
git clone https://github.com/<USERNAME>/Content-Creation-Infrastructure.git
```

---

## الخطوة 4: تجهيز البيئة وتثبيت المكتبات

افتح Terminal داخل مجلد المستودع (في ويندوز: اضغط Shift + كليك يمين في المجلد ثم **Open PowerShell window here**).

```bash
# 1. إنشاء بيئة معزولة حتى لا تتلخبط مكتبات جهازك
python -m venv .venv

# 2. تشغيلها
# ويندوز:
.venv\Scripts\activate
# ماك ولينكس:
source .venv/bin/activate

# 3. تثبيت المكتبات الأساسية
pip install -r requirements.txt
```

لو ظهرت كلمة `(.venv)` في أول السطر، فالبيئة شغالة صح.

**مكتبات الصور (اختيارية، تحتاج وقت أطول وحجم أكبر):**
```bash
pip install -r requirements-visual.txt
```

---

## الخطوة 5: تجربة سريعة

```bash
# تفريغ صوت إلى نص (أي ملف صوتي عندك)
python Audio/02_transcribe.py --input test.mp3 --out-dir output

# توليد تعليق صوتي من نص
python Audio/03_tts.py --text "مرحباً، هذه تجربة" --out output/test.wav

# تنظيف الصوت
python Audio/04_clean_audio.py --input output/test.wav --out output/test_clean.wav

# إزالة خلفية صورة
python Visuals/05_remove_background.py --input image.jpg --out-dir output
```

لو ظهر ملف في مجلد `output`، فكل شيء سليم.

---

## الخطوة 6: نموذج الذكاء الاصطناعي المحلي (اختياري لكن مفيد)

لتوليد الأفكار وكتابة السكريبت بدون إنترنت وبدون حساب:

1. نزّل Ollama من https://ollama.com/download
2. ثبّته، ثم افتح Terminal:
```bash
ollama pull qwen2.5:7b
```
3. جرّب:
```bash
python Scripts/01_ideas_and_script.py --topic "أفضل 5 عادات للتركيز" --out output/script.md
```

لو جهازك ضعيف، استخدم نموذج أصغر: `ollama pull qwen2.5:3b` ثم مرّر `--model qwen2.5:3b`.

---

## حل المشاكل الشائعة

| المشكلة | الحل |
|---|---|
| `python: command not found` | بايثون لم يضف إلى PATH. أعد التثبيت وعلّم على Add to PATH |
| `ffmpeg: command not found` | أغلق النافذة وافتحها من جديد، أو أعد تثبيت FFmpeg |
| `ModuleNotFoundError` | البيئة غير مفعّلة، شغّل أمر التفعيل من الخطوة 4 |
| التحميل بطيء جداً عند أول تشغيل | طبيعي، المرة الأولى تنزّل النموذج (بين 100 ميجا و3 جيجا) ثم يصبح سريعاً |
| `No space left on device` | النماذج كبيرة، احذف ملفات من مجلد `models/` أو من ذاكرة Ollama |
| الصوت يطلع مشوّشاً | شغّل `04_clean_audio.py` أولاً، ثم أعد التوليد |
