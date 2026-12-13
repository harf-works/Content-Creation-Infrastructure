# ملاحظات تثبيت الأدوات التي ليست مكتبات بايثون

## ComfyUI (توليد الصور)

برنامج مستقل، ليس مكتبة. خطواته:

```bash
git clone https://github.com/comfyanonymous/ComfyUI
cd ComfyUI
python -m venv .venv
# ويندوز: .venv\Scripts\activate
# ماك ولينكس: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

يفتح على `http://127.0.0.1:8188`. الموديلات تُحفظ في `ComfyUI/models/checkpoints`.
استخدم موديلات مفتوحة الترخيص، وتأكد من الترخيص قبل الاستخدام التجاري.

## Ollama (النماذج النصية)

```bash
# ويندوز: نزّل المثبت من https://ollama.com/download
# ماك: brew install ollama
# لينكس: curl -fsSL https://ollama.com/install.sh | sh
```

ثم:
```bash
ollama pull qwen2.5:7b     # نموذج متوازن، حوالي 5 جيجا
ollama pull qwen2.5:3b     # أخف للأجهزة الضعيفة
ollama list                # ما هو مثبت عندك
```

## أصوات Piper

```bash
python -m piper.download_voices ar_JO-kareem-medium --data-dir models/piper
python -m piper.download_voices en_US-lessac-medium --data-dir models/piper
```

قائمة الأصوات الكاملة على صفحة Piper. الصوت العربي المتاح محدود، ولو احتجت جودة أعلى استخدم Coqui TTS أو F5-TTS.

## FFmpeg بترميز إضافي

بعض الميزات (مثل libx264 و libass للترجمة) تحتاج نسخة FFmpeg كاملة. نسخة الموقع الرسمي أو `winget install Gyan.FFmpeg` و`brew install ffmpeg` تحتوي عليها. لو ظهر خطأ `Unknown encoder`, فالنسخة عندك ناقصة، استبدلها بالكاملة.

## Shotcut (مونتاج يدوي)

برنامج رسومي كامل، مجاني ومفتوح المصدر. نستخدمه فقط للتعديلات اليدوية بعد المونتاج الآلي. نزّله من https://shotcut.org

## تحقق سريع من التثبيت

```bash
python --version          # 3.12 أو أحدث
ffmpeg -version           # يظهر رقم إصدار
python -c "import faster_whisper, pysubs2, PIL; print('ok')"
ollama list               # يظهر النماذج المثبتة
```
