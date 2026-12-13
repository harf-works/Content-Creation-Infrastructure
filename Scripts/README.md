# مجلد السكريبتات (الأفكار، البحث، الكتابة)

هذا المجلد مسؤول عن أول مرحلة: من لا شيء إلى سكريبت جاهز للتصوير أو للتعليق الصوتي.

## الأدوات

| الأداة | وظيفتها هنا | الترخيص |
|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | نموذج ذكاء اصطناعي محلي يولّد الأفكار ويكتب السكريبت | MIT |
| [trafilatura](https://github.com/adbar/trafilatura) | استخراج نص نظيف من أي رابط بحث | Apache-2.0 |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | سحب النص المكتوب من فيديو مرجعي | Unlicense |
| [MarkItDown](https://github.com/microsoft/markitdown) | تحويل PDF و Word إلى نص | MIT |

## الملفات الجاهزة

### `01_ideas_and_script.py`
يعطيك 5 أفكار مع تقييم، ثم يكتب السكريبت الكامل بالهيكل الصحيح (خطاف، مقدمة، متن، خاتمة، دعوة للتفاعل).

```bash
python Scripts/01_ideas_and_script.py --topic "الذكاء الاصطناعي للمبتدئين" --out output/script.md
```

خيارات مفيدة:
- `--count 10` عدد الأفكار
- `--model qwen2.5:3b` نموذج أخف
- `--minutes 8` طول الفيديو المستهدف بالدقائق
- `--audience "مبتدئ تماماً"` وصف الجمهور

### `02_research_collect.py`
يجمع بحثاً حقيقياً من روابط تختارها ويحفظه كنص نظيف، ثم يجهّز ملخصاً يدخل في السكريبت.

```bash
python Scripts/02_research_collect.py --url "https://example.com/article" --out-dir research
python Scripts/02_research_collect.py --url-file links.txt --out-dir research
python Scripts/02_research_collect.py --video "https://www.youtube.com/watch?v=XXXX" --out-dir research
```

## القاعدة
النص النهائي يخرج كملف Markdown، لأن Markdown يقرأه الإنسان وأي أداة أخرى، ويحفظ التنسيق بدون برامج.
