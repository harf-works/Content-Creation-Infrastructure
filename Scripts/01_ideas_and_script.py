#!/usr/bin/env python3
"""
توليد أفكار وكتابة سكريبت كامل باستخدام نموذج محلي عبر Ollama.

لا يحتاج أي مفتاح API ولا اتصالاً بخدمات مدفوعة. يعمل مع Ollama المحلي فقط.

أمثلة:
    python Scripts/01_ideas_and_script.py --topic "أفضل 5 عادات للتركيز" --out output/script.md
    python Scripts/01_ideas_and_script.py --topic "شرح FFmpeg" --model qwen2.5:3b --minutes 6
"""

import argparse
import json
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

OLLAMA_URL = "http://127.0.0.1:11434/api/generate"


def call_ollama(model: str, prompt: str, timeout: int = 600) -> str:
    """إرسال الطلب إلى Ollama المحلي وإرجاع النص."""
    payload = json.dumps({
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.8, "num_predict": 2048},
    }).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = json.loads(response.read().decode("utf-8"))
    return (data.get("response") or "").strip()


def ideas_prompt(topic: str, audience: str, count: int) -> str:
    return f"""أنت خبير صناعة محتوى. الجمهور: {audience}.

الموضوع: {topic}

اكتب {count} أفكار فيديو مختلفة تماماً عن بعضها. لكل فكرة:
- عنوان جذاب في سطر واحد
- لماذا ستنجح (سطر واحد)
- تقييم من 10

اكتب بالعربية الفصحى المبسطة. لا مقدمات ولا اعتذارات، ابدأ مباشرة بالأفكار."""


def script_prompt(topic: str, audience: str, minutes: int, chosen: str) -> str:
    words = minutes * 140
    return f"""أنت كاتب سكريبت محترف. الجمهور: {audience}.

الموضوع: {topic}
الفكرة المختارة: {chosen}
طول الفيديو المستهدف: {minutes} دقيقة، أي حوالي {words} كلمة.

اكتب السكريبت بهذا الهيكل بالضبط، وكل قسم بعنوان واضح:
1. الخطاف: أول 15 ثانية، جملة توقف التمرير.
2. المقدمة: 3 أسطر تشرح ماذا سيستفيد المشاهد.
3. المتن: من 3 إلى 5 نقاط، كل نقطة بشرح وأمثلة عملية.
4. الخاتمة: تلخيص في 3 أسطر.
5. دعوة للتفاعل: سؤال واحد للمشاهد.

اكتب بلغة عربية بسيطة ومنطوقة، جمل قصيرة، بلا كلمات صعبة.
لا تكتب أي ملاحظات إنتاجية أو رموز تنسيق غريبة. السكريبت فقط."""


def main() -> int:
    parser = argparse.ArgumentParser(description="توليد أفكار وكتابة سكريبت عبر Ollama المحلي")
    parser.add_argument("--topic", required=True, help="موضوع المحتوى")
    parser.add_argument("--audience", default="جمهور عام مهتم بالموضوع", help="وصف الجمهور")
    parser.add_argument("--count", type=int, default=5, help="عدد الأفكار (افتراضي 5)")
    parser.add_argument("--minutes", type=int, default=5, help="طول الفيديو بالدقائق")
    parser.add_argument("--model", default="qwen2.5:7b", help="اسم النموذج في Ollama")
    parser.add_argument("--pick", type=int, default=1, help="رقم الفكرة التي نكتبها")
    parser.add_argument("--out", default="output/script.md", help="مسار ملف الناتج")
    args = parser.parse_args()

    print(f"[1/2] توليد {args.count} أفكار باستخدام {args.model} ...")
    try:
        ideas = call_ollama(args.model, ideas_prompt(args.topic, args.audience, args.count))
    except urllib.error.URLError:
        print("تعذر الاتصال بـ Ollama على المنفذ 11434.", file=sys.stderr)
        print("الحل: نزّل Ollama من https://ollama.com وشغّله، ثم نفّذ:", file=sys.stderr)
        print(f"  ollama pull {args.model}", file=sys.stderr)
        return 2

    if not ideas:
        print("النموذج رجع نصاً فارغاً. جرّب نموذجاً آخر بـ --model.", file=sys.stderr)
        return 2

    print("[2/2] كتابة السكريبت ...")
    chosen = f"الفكرة رقم {args.pick} من القائمة أعلاه"
    script = call_ollama(args.model, script_prompt(args.topic, args.audience, args.minutes, chosen))

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    content = (
        f"# {args.topic}\n\n"
        f"- التاريخ: {date.today().isoformat()}\n"
        f"- الجمهور: {args.audience}\n"
        f"- الطول المستهدف: {args.minutes} دقيقة\n"
        f"- النموذج: {args.model}\n\n"
        f"## الأفكار المقترحة\n\n{ideas}\n\n"
        f"## السكريبت\n\n{script}\n"
    )
    out_path.write_text(content, encoding="utf-8")

    print(f"تم. الملف: {out_path}")
    print(f"عدد الكلمات: {len(script.split())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
