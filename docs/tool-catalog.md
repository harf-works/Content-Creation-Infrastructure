# كتالوج الأدوات الكامل

كل أداة هنا: مجانية، مفتوحة المصدر، ونشطة (آخر تحديث خلال 2026 إلا لو مكتوب غير ذلك).
العمود الأخير يقول أين نستخدمها في مشاريعنا.

---

## 1. المرحلة الأولى: الأفكار والبحث وكتابة السكريبت

| الأداة | الرابط | الترخيص | ماذا تفعل | استخدامنا |
|---|---|---|---|---|
| Ollama | https://github.com/ollama/ollama | MIT | يشغّل نماذج ذكاء اصطناعي مفتوحة على جهازك بأمر واحد، بلا إنترنت وبلا حساب | توليد 10 أفكار، اختيار الأفضل، كتابة السكريبت كاملاً |
| llama.cpp | https://github.com/ggml-org/llama.cpp | MIT | المحرك الخفيف الذي يعمل على المعالج العادي بدون كارت شاشة | تشغيل النماذج على أجهزة ضعيفة |
| trafilatura | https://github.com/adbar/trafilatura | Apache-2.0 | يستخرج النص النظيف من صفحة ويب ويحذف القوائم والإعلانات | جمع بحث من مقالات ومصادر |
| yt-dlp | https://github.com/yt-dlp/yt-dlp | Unlicense | ينزّل الفيديو أو الصوت أو النص المكتوب من معظم المنصات | أخذ نص فيديو مرجعي للبحث |
| MarkItDown | https://github.com/microsoft/markitdown | MIT | يحوّل PDF و Word و PowerPoint إلى نص قابل للقراءة | قراءة تقارير ومراجع |
| YouTube agent skill | https://github.com/Jakeschincariol/youtube-agent-skill | MIT | حزمة مهارات Claude لصياغة السكريبت والعناوين والصور المصغرة وShorts وSEO؛ لا تحتاج مفاتيح API وليست محرر فيديو | تجهيز المحتوى قبل إدخاله إلى مسار الإنتاج |

**التثبيت:**
```bash
pip install trafilatura yt-dlp markitdown
# Ollama برنامج مستقل: نزّله من https://ollama.com ثم شغّل:
ollama pull qwen2.5:7b
```

---

## 2. المرحلة الثانية: الصوت

### تحويل الصوت إلى نص (Transcription)

| الأداة | الرابط | الترخيص | ماذا تفعل | استخدامنا |
|---|---|---|---|---|
| faster-whisper | https://github.com/SYSTRAN/faster-whisper | MIT | نسخة سريعة من Whisper، أسرع 4 مرات وأخف على الذاكرة | التفريغ اليومي وتوليد الترجمة |
| openai/whisper | https://github.com/openai/whisper | MIT | النموذج الأصلي، مرجع الدقة | مقارنة الدقة عند الحاجة |
| whisper.cpp | https://github.com/ggml-org/whisper.cpp | MIT | نسخة C++ تعمل على المعالج بدون كارت شاشة | تفريغ على أي جهاز |
| whisperX | https://github.com/m-bain/whisperX | BSD-2-Clause | توقيت دقيق لكل كلمة وفصل المتحدثين | ترجمة محترقة في الفيديو بدقة عالية |

**التثبيت:**
```bash
pip install faster-whisper
```

### التعليق الصوتي (TTS)

| الأداة | الرابط | الترخيص | ماذا تفعل | استخدامنا |
|---|---|---|---|---|
| Piper | https://github.com/OHF-Voice/piper1-gpl | GPL-3.0 | تعليق صوتي فوري على الجهاز، سريع جداً وخفيف | التعليق الصوتي الافتراضي لكل فيديو |
| Coqui TTS | https://github.com/idiap/coqui-ai-TTS | MPL-2.0 | تعليق صوتي متقدم مع إمكانية نسخ صوت | أصوات مخصصة عند الحاجة |
| F5-TTS | https://github.com/SWivid/F5-TTS | MIT | تعليق صوتي حديث بجودة عالية من عينة صوت قصيرة | أصوات طبيعية أكثر |
| espeak-ng | https://github.com/espeak-ng/espeak-ng | GPL-3.0 | أضعف وأسرع بديل، يعمل على أي جهاز فوراً | تجربة سريعة قبل تحميل موديل |

**التثبيت:**
```bash
pip install piper-tts          # يضيف أمر piper
# espeak-ng: عبر مدير الحزم في نظامك (apt / brew / winget)
```

### تنظيف وتحسين الصوت

| الأداة | الرابط | الترخيص | ماذا تفعل | استخدامنا |
|---|---|---|---|---|
| FFmpeg (فلاتر الصوت) | https://github.com/FFmpeg/FFmpeg | LGPL-2.1+ | ضبط مستوى الصوت، حذف الضوضاء، قطع الصمت | خطوة التنظيف في كل تعليق صوتي |
| pedalboard | https://github.com/spotify/pedalboard | GPL-3.0 | مؤثرات صوتية ببايثون (كمبروسر، إيكولايزر) | تحسين جودة التعليق |
| librosa | https://github.com/librosa/librosa | ISC | تحليل الصوت: النغمة، السرعة، الطاقة | قياس جودة التسجيل قبل النشر |
| Demucs | https://github.com/adefossez/demucs | MIT | يفصل الغناء والموسيقى عن بعضهما | تنظيف موسيقى خلفية أو استخراج صوت |
| python-audio-separator | https://github.com/nomadkaraoke/python-audio-separator | MIT | واجهة موحدة لموديلات فصل الصوت | بديل أسهل من Demucs |
| DeepFilterNet | https://github.com/Rikorose/DeepFilterNet | راجع LICENSE في المستودع | حذف ضوضاء الخلفية من التسجيل | تنظيف تسجيل مسجل في مكان مزدحم |

**التثبيت:**
```bash
pip install pedalboard librosa
pip install -U "audio-separator[cpu]"    # للفصل
```

---

## 3. المرحلة الثالثة: الصور والمرئيات

| الأداة | الرابط | الترخيص | ماذا تفعل | استخدامنا |
|---|---|---|---|---|
| rembg | https://github.com/danielgatis/rembg | MIT | يزيل خلفية الصورة ويترك الشخصية فقط | صور نظيفة فوق أي خلفية |
| ComfyUI | https://github.com/comfyanonymous/ComfyUI | GPL-3.0 | توليد صور بسير عمل مرئي، أقوى وأسرع من الويب | توليد كل صور الفيديو |
| Stable Diffusion WebUI | https://github.com/AUTOMATIC1111/stable-diffusion-webui | AGPL-3.0 | واجهة ويب كاملة لتوليد الصور | تجارب سريعة |
| diffusers | https://github.com/huggingface/diffusers | Apache-2.0 | توليد الصور من كود بايثون مباشرة | توليد دفعات صور آلياً |
| Pillow | https://github.com/python-pillow/Pillow | MIT-CMU | قص، تحجيم، تحويل صيغة، كتابة نص على الصورة | تجهيز الصور بمقاس الفيديو |
| OpenCV | https://github.com/opencv/opencv | Apache-2.0 | معالجة صور وفيديو برمجياً | قص ذكي وثبات الصورة |
| kornia | https://github.com/kornia/kornia | Apache-2.0 | معالجة صور بالجملة على كارت الشاشة | تسريع المعالجة الكبيرة |
| ImageMagick | https://github.com/ImageMagick/ImageMagick | رخصة ImageMagick (متوافقة مع Apache-2.0) | أوامر سطر واحد لعشرات الصور مرة واحدة | تحويل دفعات الصور |
| chaiNNer | https://github.com/chaiNNer-org/chaiNNer | GPL-3.0 | ربط خطوات معالجة الصور بصرياً | تكبير وتحسين الصور |
| Upscayl | https://github.com/upscayl/upscayl | AGPL-3.0 | تكبير الصور بجودة عالية بواجهة سهلة | رفع دقة صورة قديمة |
| Real-ESRGAN | https://github.com/xinntao/Real-ESRGAN | BSD-3-Clause | تكبير الصور بالذكاء الاصطناعي (مستقر، آخر تحديث 2024) | تكبير خلفيات وصور |
| Tesseract | https://github.com/tesseract-ocr/tesseract | Apache-2.0 | استخراج النص من الصور | قراءة نص من لقطة شاشة |

**التثبيت:**
```bash
pip install rembg pillow opencv-python
# ComfyUI: نسخة مستقلة، انظر docs/install-notes.md
```

---

## 4. المرحلة الرابعة: الفيديو والترجمة

| الأداة | الرابط | الترخيص | ماذا تفعل | استخدامنا |
|---|---|---|---|---|
| FFmpeg | https://github.com/FFmpeg/FFmpeg | LGPL-2.1+ (أو GPL لو النسخة مبنية بـ --enable-gpl) | المحرك الأساسي: قص، دمج، ترجمة، تحويل، ضغط | كل عمليات الفيديو النهائية |
| MoviePy | https://github.com/Zulko/moviepy | MIT | مونتاج ببايثون: تركيب مقاطع، نصوص، انتقالات | تجميع الفيديو من الصور والصوت |
| auto-editor | https://github.com/WyattBlue/auto-editor | Unlicense | يحذف الصمت والأجزاء الميتة تلقائياً | تقصير فيديو طويل بسرعة |
| pysubs2 | https://github.com/tkarabela/pysubs2 | MIT | قراءة وتعديل ملفات الترجمة SRT وASS | إصلاح التوقيت وتقسيم السطور |
| OpenTimelineIO | https://github.com/AcademySoftwareFoundation/OpenTimelineIO | Apache-2.0 | صيغة موحدة لنقل مونتاج بين البرامج | حفظ قرارات المونتاج وإعادة استخدامها |
| Shotcut | https://github.com/mltframework/shotcut | GPL-3.0 | برنامج مونتاج كامل مجاني | تعديل يدوي بعد المونتاج الآلي |
| whisperX / whisper.cpp | (أعلى) | BSD-2-Clause / MIT | إنتاج الترجمة من الصوت بتوقيت دقيق | ملف SRT جاهز للحرق |

**التثبيت:**
```bash
pip install moviepy pysubs2
# FFmpeg: من الموقع الرسمي أو مدير الحزم، انظر SETUP_AR.md
# auto-editor: pip install auto-editor
```

---

## 5. أدوات استبعدناها ولماذا

الشفافية مهمة، فهذه أدوات مشهورة لكنها لا تناسب القواعد:

| الأداة | السبب |
|---|---|
| coqui-ai/TTS (المستودع الأصلي) | مؤرشف، توقف تطويره في 2024. نستخدم النسخة الحية idiap/coqui-ai-TTS |
| rhasspy/piper (الأصلي) | مؤرشف. نستخدم OHF-Voice/piper1-gpl |
| facebookresearch/demucs (الأصلي) | مؤرشف. نستخدم adefossez/demucs |
| jianfch/stable-ts | مؤرشف في 2026. البديل whisperX أو faster-whisper مباشرة |
| Sanster/IOPaint | مؤرشف. البديل rembg + OpenCV |
| TencentARC/GFPGAN | لم يحدث منذ 2024، غيره أفضل الآن |
| Remotion | ترخيص تجاري خاص وليس مفتوح المصدر بالكامل |
| n8n | ترخيص استخدام مقيد وليس OSI |
| أي خدمة API مدفوعة (ElevenLabs, Runway, Midjourney) | مدفوعة، ومخالفة لقاعدة المجاني فقط |

---

## 6. كيف نختار الأداة الصحيحة

1. **هل تحتاج إنترنت؟** لو لا، فهي الأفضل دائماً (أسرع وأرخص وأكثر خصوصية).
2. **هل تحتاج كارت شاشة؟** الأدوات التي تحتاج GPU نستخدمها عند الضرورة فقط.
3. **حجم النموذج:** ابدأ بأصغر نموذج، وكبّره فقط لو الجودة لم تكف.
4. **الترخيص:** MIT و Apache-2.0 و BSD أسهل في الاستخدام التجاري. GPL و AGPL تفرض شروطاً على توزيع البرنامج، وليست مشكلة في الاستخدام الشخصي أو الداخلي.
