#!/usr/bin/env python3
"""
توليد صورة من وصف نصي باستخدام diffusers (Apache-2.0).

ملاحظات مهمة:
  - هذا الملف يحتاج تثبيت requirements-visual.txt.
  - يعمل على المعالج ببطء شديد، وكارت الشاشة يسرّعه كثيراً.
  - ترخيص الموديل يختلف من موديل لآخر. تحقق من ترخيص الموديل قبل الاستخدام التجاري.

أمثلة:
    python Visuals/07_image_generate.py --prompt "مكتب نظيف، إضاءة ناعمة، ألوان دافئة"
    python Visuals/07_image_generate.py --prompt "..." --model segmind/tiny-sd --steps 20
"""

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="توليد صورة من وصف نصي")
    parser.add_argument("--prompt", required=True, help="وصف الصورة")
    parser.add_argument("--negative", default="blurry, low quality, watermark, text",
                        help="ما لا نريده في الصورة")
    parser.add_argument("--out", default="output/image.png", help="ملف الناتج")
    parser.add_argument("--model", default="segmind/tiny-sd",
                        help="اسم الموديل على Hugging Face (افتراضي: موديل صغير مفتوح)")
    parser.add_argument("--steps", type=int, default=25, help="عدد خطوات التوليد")
    parser.add_argument("--size", type=int, default=512, help="طول الضلع بالبكسل")
    parser.add_argument("--seed", type=int, default=None, help="بذرة ثابتة لتكرار نفس الصورة")
    args = parser.parse_args()

    try:
        import torch
        from diffusers import AutoPipelineForText2Image
    except ImportError:
        print("المكتبات غير مثبتة. نفّذ: pip install -r requirements-visual.txt", file=sys.stderr)
        return 2

    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    print(f"تحميل الموديل {args.model} على {device} (أول مرة ينزّله) ...")

    pipe = AutoPipelineForText2Image.from_pretrained(args.model, torch_dtype=dtype)
    pipe = pipe.to(device)
    if device == "cuda":
        pipe.enable_attention_slicing()

    generator = None
    if args.seed is not None:
        generator = torch.Generator(device=device).manual_seed(args.seed)

    print(f"توليد {args.steps} خطوة ...")
    image = pipe(
        prompt=args.prompt,
        negative_prompt=args.negative,
        num_inference_steps=args.steps,
        height=args.size,
        width=args.size,
        generator=generator,
    ).images[0]

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(out_path)
    print(f"تم: {out_path}")
    print("تذكير: راجع ترخيص الموديل قبل الاستخدام التجاري.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
