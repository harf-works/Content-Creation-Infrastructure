#!/usr/bin/env python3
"""
تحويل الصوت أو الفيديو إلى نص باستخدام faster-whisper (MIT، مجاني، محلي).

ينتج ثلاثة ملفات: نص عادي، ترجمة SRT، وملف JSON بكل التفاصيل.

أمثلة:
    python Audio/02_transcribe.py --input video.mp4 --out-dir output
    python Audio/02_transcribe.py --input voice.wav --model medium --language ar --words
"""

import argparse
import json
import sys
from pathlib import Path


def format_timestamp(seconds: float, comma: bool = True) -> str:
    """تحويل الثواني إلى صيغة SRT: 00:00:01,250"""
    if seconds < 0:
        seconds = 0.0
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    if millis == 1000:
        millis = 0
        secs += 1
    separator = "," if comma else "."
    return f"{hours:02d}:{minutes:02d}:{secs:02d}{separator}{millis:03d}"


def main() -> int:
    parser = argparse.ArgumentParser(description="تفريغ صوت/فيديو إلى نص وترجمة")
    parser.add_argument("--input", required=True, help="ملف الصوت أو الفيديو")
    parser.add_argument("--out-dir", default="output", help="مجلد الناتج")
    parser.add_argument("--model", default="small",
                        help="tiny, base, small, medium, large-v3 (افتراضي small)")
    parser.add_argument("--language", default=None,
                        help="كود اللغة مثل ar أو en، اتركه فارغاً للكشف التلقائي")
    parser.add_argument("--words", action="store_true", help="توقيت لكل كلمة")
    parser.add_argument("--max-line", type=int, default=42, help="أقصى طول سطر في الترجمة")
    args = parser.parse_args()

    source = Path(args.input)
    if not source.exists():
        print(f"الملف غير موجود: {source}", file=sys.stderr)
        return 2

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("faster-whisper غير مثبت. نفّذ: pip install faster-whisper", file=sys.stderr)
        return 2

    device = "cpu"
    compute_type = "int8"
    try:
        import torch  # noqa: F401
        if torch.cuda.is_available():
            device, compute_type = "cuda", "float16"
    except ImportError:
        pass

    print(f"تحميل النموذج {args.model} على {device} (أول مرة قد يستغرق دقائق لتنزيله) ...")
    model = WhisperModel(args.model, device=device, compute_type=compute_type)

    print(f"تفريغ: {source.name}")
    segments, info = model.transcribe(
        str(source),
        language=args.language,
        beam_size=5,
        vad_filter=True,
        word_timestamps=args.words,
    )
    print(f"اللغة المكتشفة: {info.language} بنسبة ثقة {info.language_probability:.2f}")

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = source.stem

    lines, srt_blocks, raw_segments = [], [], []
    for index, segment in enumerate(segments, start=1):
        text = segment.text.strip()
        if not text:
            continue
        lines.append(text)
        srt_blocks.append(
            f"{index}\n"
            f"{format_timestamp(segment.start)} --> {format_timestamp(segment.end)}\n"
            f"{text}\n"
        )
        entry = {"index": index, "start": round(segment.start, 3),
                 "end": round(segment.end, 3), "text": text}
        if args.words and segment.words:
            entry["words"] = [
                {"start": round(word.start, 3), "end": round(word.end, 3), "word": word.word}
                for word in segment.words
            ]
        raw_segments.append(entry)

    txt_path = out_dir / f"{stem}.txt"
    srt_path = out_dir / f"{stem}.srt"
    json_path = out_dir / f"{stem}.json"

    txt_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    srt_path.write_text("\n".join(srt_blocks), encoding="utf-8")
    json_path.write_text(
        json.dumps(
            {"source": str(source), "language": info.language,
             "duration": round(info.duration, 2), "segments": raw_segments},
            ensure_ascii=False, indent=2,
        ),
        encoding="utf-8",
    )

    print(f"\nتم. {len(lines)} مقطع، مدة {info.duration / 60:.1f} دقيقة")
    print(f"  نص:    {txt_path}")
    print(f"  ترجمة: {srt_path}")
    print(f"  بيانات: {json_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
