# مجلد الصور والمرئيات

توليد صور، إزالة خلفية، وتجهيز الصور بمقاس الفيديو.

## الأدوات

| الأداة | وظيفتها هنا | الترخيص |
|---|---|---|
| [rembg](https://github.com/danielgatis/rembg) | إزالة الخلفية | MIT |
| [ComfyUI](https://github.com/comfyanonymous/ComfyUI) | توليد صور بسير عمل مرئي | GPL-3.0 |
| [diffusers](https://github.com/huggingface/diffusers) | توليد صور من كود بايثون | Apache-2.0 |
| [Pillow](https://github.com/python-pillow/Pillow) | قص، تحجيم، تحويل، كتابة نص | MIT-CMU |
| [OpenCV](https://github.com/opencv/opencv) | معالجة صور وفيديو | Apache-2.0 |
| [kornia](https://github.com/kornia/kornia) | معالجة دفعات على كارت الشاشة | Apache-2.0 |
| [ImageMagick](https://github.com/ImageMagick/ImageMagick) | أوامر جماعية للصور | رخصة ImageMagick |
| [Upscayl](https://github.com/upscayl/upscayl) | تكبير الصور بواجهة سهلة | AGPL-3.0 |
| [chaiNNer](https://github.com/chaiNNer-org/chaiNNer) | ربط خطوات المعالجة بصرياً | GPL-3.0 |
| [Tesseract](https://github.com/tesseract-ocr/tesseract) | استخراج النص من الصور | Apache-2.0 |

## الملفات الجاهزة

### `05_remove_background.py` إزالة الخلفية
```bash
python Visuals/05_remove_background.py --input photo.jpg --out-dir output
python Visuals/05_remove_background.py --input-dir photos --out-dir output --model isnet-general-use
```
الناتج: PNG شفاف بنفس الاسم.

- `--model u2net`: سريع ومناسب للأشخاص.
- `--model isnet-general-use`: أدق للأشياء والمنتجات.
- `--model u2net_human_seg`: مخصص للبشر.

### `06_image_batch.py` تجهيز الصور لمقاس الفيديو
```bash
python Visuals/06_image_batch.py --input-dir photos --out-dir output --size 1080x1920
python Visuals/06_image_batch.py --input-dir photos --out-dir output --size 1920x1080 --fit blur
```
- `--fit pad`: يضيف خلفية بلون حول الصورة بدون قص (آمن).
- `--fit crop`: يقص لملء الإطار (يملأ الشاشة).
- `--fit blur`: يملأ الفراغ بنسخة مموهة من الصورة نفسها (الأنسب للريلز).
- `--text`: يكتب نصاً على الصورة.

### `07_image_generate.py` توليد صورة من وصف
```bash
python Visuals/07_image_generate.py --prompt "مكتب نظيف بإضاءة ناعمة" --out output/img.png
```
يحتاج تثبيت `requirements-visual.txt` وكارت شاشة للأداء المعقول، ويعمل على المعالج ببطء.
**مهم:** ترخيص الموديل يختلف من موديل لآخر. راجع ترخيص الموديل قبل أي استخدام تجاري.

## ملاحظة عن ComfyUI
ComfyUI برنامج مستقل (ليس مكتبة بايثون). الأفضل تثبيته منفصلاً من صفحته الرسمية، واستخدامه لتوليد الصور، ثم وضع الناتج في مجلد `input` لهذا المستودع.
