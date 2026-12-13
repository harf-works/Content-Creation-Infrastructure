# البنية التحتية لصناعة المحتوى

مستودع واحد يجمع كل الأدوات المجانية ومفتوحة المصدر التي نحتاجها لصناعة أي محتوى: فيديو، صوت، صورة، أو نص.
الهدف أن أي مشروع جديد يبدأ من هنا فوراً، بدون بحث جديد وبدون بناء من الصفر.

**كل الأدوات هنا مجانية ومفتوحة المصدر. لا اشتراكات. لا مفاتيح مدفوعة. لا بيانات خاصة داخل المستودع.**

---

## 1. لمن هذا المستودع؟

لأي شخص يريد صناعة محتوى بجودة عالية بتكلفة صفر. لا تحتاج خبرة برمجية لتشغيله، فقط اتبع ملف [SETUP_AR.md](SETUP_AR.md) مرة واحدة، وبعدها كل شيء جاهز.

---

## 2. كيف تعمل المنظومة (أربع مراحل)

| المرحلة | ماذا يحدث | المجلد | الأدوات الأساسية |
|---|---|---|---|
| 1. الفكرة والنص | توليد أفكار، بحث، كتابة سكريبت | `Scripts/` | Ollama, trafilatura, yt-dlp |
| 2. الصوت | تعليق صوتي، تنظيف الصوت، تحويل الصوت إلى نص | `Audio/` | Piper, Coqui TTS, faster-whisper |
| 3. الصورة | توليد صور، إزالة خلفية، معالجة | `Visuals/` | ComfyUI, rembg, Pillow, OpenCV |
| 4. الفيديو | مونتاج آلي، ترجمة، إنتاج نهائي | `Video_Automation/` | FFmpeg, MoviePy, auto-editor |

المسار الكامل: فكرة → سكريبت → تعليق صوتي → صور → فيديو بترجمة، وهذا كله موجود كخطوات جاهزة في `Workflows/`.

---

## 3. المجلدات

```
Scripts/             توليد الأفكار، البحث، كتابة السكريبت
Audio/               TTS، تنظيف الصوت، تفريغ الصوت إلى نص
Visuals/             توليد الصور، إزالة الخلفية، المعالجة
Video_Automation/    المونتاج البرمجي، الترجمة، إنتاج الفيديو
Workflows/           قوالب تشغيل جاهزة تنفذ المشروع كاملاً
docs/                كتالوج الأدوات بالتفصيل
SETUP_AR.md          التثبيت خطوة بخطوة للمبتدئين
```

---

## 4. أهم الأدوات في المستودع

الكتالوج الكامل مع الروابط والتراخيص وطريقة الاستخدام في [docs/tool-catalog.md](docs/tool-catalog.md).

| الأداة | وظيفتها | الترخيص |
|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | تشغيل نماذج ذكاء اصطناعي مجانية على جهازك لتوليد الأفكار وكتابة السكريبت | MIT |
| [trafilatura](https://github.com/adbar/trafilatura) | استخراج نص نظيف من صفحات الويب للبحث | Apache-2.0 |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | تنزيل صوت أو فيديو أو نص مكتوب من المنصات | Unlicense |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | تحويل الصوت إلى نص بسرعة ودقة (Whisper) | MIT |
| [whisperX](https://github.com/m-bain/whisperX) | تفريغ مع توقيت لكل كلمة، يصلح للترجمة | BSD-2-Clause |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | تعليق صوتي سريع على الجهاز | GPL-3.0 |
| [Coqui TTS](https://github.com/idiap/coqui-ai-TTS) | تعليق صوتي متقدم مع نسخ صوت | MPL-2.0 |
| [F5-TTS](https://github.com/SWivid/F5-TTS) | تعليق صوتي حديث بجودة عالية | MIT |
| [Demucs](https://github.com/adefossez/demucs) | فصل الصوت عن الموسيقى | MIT |
| [pedalboard](https://github.com/spotify/pedalboard) | تنظيف وتحسين جودة الصوت | GPL-3.0 |
| [rembg](https://github.com/danielgatis/rembg) | إزالة خلفية الصور | MIT |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | توليد الصور بسير عمل مرئي | GPL-3.0 |
| [diffusers](https://github.com/huggingface/diffusers) | توليد الصور من كود بايثون | Apache-2.0 |
| [Pillow](https://github.com/python-pillow/Pillow) | قص وتحجيم وتحويل الصور | MIT-CMU |
| [OpenCV](https://github.com/opencv/opencv) | معالجة الصور والفيديو | Apache-2.0 |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | المحرك الأساسي لكل عمليات الفيديو والصوت | LGPL-2.1+ |
| [MoviePy](https://github.com/Zulko/moviepy) | مونتاج برمجي ببايثون | MIT |
| [auto-editor](https://github.com/WyattBlue/auto-editor) | قطع الصمت والأجزاء الميتة تلقائياً | Unlicense |
| [YouTube agent skill](docs/tool-catalog.md) | مهارات Claude للسكريبت والعناوين والصور المصغرة وShorts وSEO، لا تعدّل الفيديو | MIT |
| [pysubs2](https://github.com/tkarabela/pysubs2) | تعديل ملفات الترجمة | MIT |

---

## 5. القواعد الثابتة

1. **مجاني فقط.** لا أداة مدفوعة، ولا اشتراك، ولا خدمة تحتاج كارت.
2. **مفتوح المصدر فقط.** التراخيص المقبولة: MIT, Apache-2.0, GPL, BSD, ISC, MPL-2.0, Unlicense.
3. **صفر مفاتيح.** لا توضع أي كلمة مرور أو مفتاح API في أي ملف. الملفات هنا لا تحتاج أي مفتاح، كل شيء يعمل محلياً.
4. **اقتصاد في الموارد.** نستخدم أصغر نموذج يكفي المهمة، ونشغّل الدفعات مرة واحدة لا مرة لكل ملف.
5. **لا أوامر عشوائية.** كل أمر هنا مكتوب ومراجع، ولا يوجد أي أمر يطلب صلاحيات مدير أو يعدل ملفات النظام.
6. **الترخيص يهم.** لو استخدمت موديل جاهز (مثل موديل صور)، راجع ترخيص الموديل نفسه قبل الاستخدام التجاري.

---

## 6. ابدأ من هنا

1. افتح [SETUP_AR.md](SETUP_AR.md) وثبّت بايثون و FFmpeg (مرة واحدة فقط).
2. نفّذ `pip install -r requirements.txt` من داخل المجلد.
3. جرّب أول قالب: [Workflows/W1_idea_to_script.md](Workflows/W1_idea_to_script.md).
4. بعد ذلك أي مشروع جديد: اختر القالب المناسب من `Workflows/` ونفّذه.

---

## 7. الاستخدام في المشاريع القادمة

أي طلب محتوى جديد (فيديو، صوت، صورة، نص) يبدأ من هنا:

- هل نحتاج نص؟ `Scripts/`
- هل نحتاج صوت؟ `Audio/`
- هل نحتاج صوراً؟ `Visuals/`
- هل نحتاج تجميعاً نهائياً؟ `Video_Automation/`
- هل المشروع كامل؟ `Workflows/`

القاعدة: **لا نبحث عن أداة جديدة إلا لو الأداة الموجودة هنا لا تصلح، ولو أضفنا أداة جديدة نضيفها هنا أولاً حتى لا نكرر البحث.**

---

## 8. الترخيص

كود هذا المستودع مرخص بـ MIT، انظر [LICENSE](LICENSE). كل أداة خارجية تحتفظ بترخيصها الخاص المذكور في [docs/tool-catalog.md](docs/tool-catalog.md).
