#!/usr/bin/env python3
"""
جمع بحث حقيقي من روابط ويب أو فيديوهات، وحفظه كنص نظيف جاهز للسكريبت.

يستخدم trafilatura لتنظيف صفحات الويب و yt-dlp لسحب النص المكتوب من الفيديوهات.
كلاهما مجاني ومفتوح المصدر، ولا يحتاج أي مفتاح.

أمثلة:
    python Scripts/02_research_collect.py --url "https://example.com/post" --out-dir research
    python Scripts/02_research_collect.py --url-file links.txt --out-dir research
    python Scripts/02_research_collect.py --video "https://www.youtube.com/watch?v=abc" --out-dir research
"""

import argparse
import re
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path
from urllib.parse import urlparse


def slugify(value: str, fallback: str) -> str:
    """تحويل العنوان إلى اسم ملف آمن."""
    value = re.sub(r"[^\w\u0600-\u06FF-]+", "-", value, flags=re.UNICODE).strip("-")
    return (value[:60] or fallback)


def fetch_article(url: str) -> tuple[str, str]:
    """إرجاع (العنوان، النص) من صفحة ويب."""
    try:
        import trafilatura
    except ImportError:
        print("مكتبة trafilatura غير مثبتة. نفّذ: pip install trafilatura", file=sys.stderr)
        raise SystemExit(2)

    downloaded = trafilatura.fetch_url(url)
    if not downloaded:
        raise RuntimeError("تعذر تحميل الصفحة")

    text = trafilatura.extract(
        downloaded,
        include_comments=False,
        include_tables=True,
        favor_recall=True,
    )
    if not text:
        raise RuntimeError("لم نجد نصاً قابلاً للقراءة في الصفحة")

    title = urlparse(url).path.rsplit("/", 1)[-1] or urlparse(url).netloc
    metadata = trafilatura.extract_metadata(downloaded)
    if metadata and metadata.title:
        title = metadata.title
    return title, text


def fetch_video_transcript(url: str) -> tuple[str, str]:
    """سحب النص المكتوب من فيديو عبر yt-dlp بدون تنزيل الفيديو نفسه."""
    with tempfile.TemporaryDirectory() as tmp:
        cmd = [
            sys.executable, "-m", "yt_dlp",
            "--skip-download",
            "--write-auto-subs",
            "--write-subs",
            "--sub-langs", "ar.*,en.*",
            "--sub-format", "vtt",
            "-o", str(Path(tmp) / "%(title)s.%(ext)s"),
            url,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip().splitlines()[-1] if result.stderr else "فشل yt-dlp")

        files = sorted(Path(tmp).glob("*.vtt"))
        if not files:
            raise RuntimeError("لا يوجد نص مكتوب لهذا الفيديو")

        raw = files[0].read_text(encoding="utf-8", errors="ignore")
        lines = []
        for line in raw.splitlines():
            line = line.strip()
            if not line or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
                continue
            if "-->" in line or re.fullmatch(r"\d+", line):
                continue
            if line not in lines[-1:]:
                lines.append(line)
        return files[0].stem, "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="جمع بحث من روابط ويب أو فيديوهات")
    parser.add_argument("--url", action="append", default=[], help="رابط صفحة (يتكرر)")
    parser.add_argument("--url-file", help="ملف فيه رابط في كل سطر")
    parser.add_argument("--video", action="append", default=[], help="رابط فيديو لسحب النص المكتوب")
    parser.add_argument("--out-dir", default="research", help="مجلد الحفظ")
    args = parser.parse_args()

    urls = list(args.url)
    if args.url_file:
        lines = Path(args.url_file).read_text(encoding="utf-8").splitlines()
        urls += [line.strip() for line in lines if line.strip() and not line.startswith("#")]

    if not urls and not args.video:
        parser.error("مرّر --url أو --url-file أو --video")

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    saved = []

    for url in urls:
        print(f"جلب: {url}")
        try:
            title, text = fetch_article(url)
        except Exception as exc:  # noqa: BLE001 - نريد المتابعة حتى لو فشل رابط واحد
            print(f"  فشل: {exc}", file=sys.stderr)
            continue
        path = out_dir / f"{slugify(title, 'article')}.md"
        path.write_text(f"# {title}\n\nالمصدر: {url}\n\n{text}\n", encoding="utf-8")
        saved.append(path)
        print(f"  حفظ: {path} ({len(text.split())} كلمة)")

    for url in args.video:
        print(f"سحب نص الفيديو: {url}")
        try:
            title, text = fetch_video_transcript(url)
        except Exception as exc:  # noqa: BLE001
            print(f"  فشل: {exc}", file=sys.stderr)
            continue
        path = out_dir / f"{slugify(title, 'video')}-transcript.md"
        path.write_text(f"# {title}\n\nالمصدر: {url}\n\n{text}\n", encoding="utf-8")
        saved.append(path)
        print(f"  حفظ: {path} ({len(text.split())} كلمة)")

    if not saved:
        print("لم نحفظ أي ملف. راجع الرسائل أعلاه.", file=sys.stderr)
        return 1

    index = out_dir / "00-index.md"
    with index.open("a", encoding="utf-8") as handle:
        handle.write(f"\n## دفعة {date.today().isoformat()}\n")
        for path in saved:
            handle.write(f"- [{path.stem}]({path.name})\n")

    print(f"\nتم. {len(saved)} ملف في {out_dir}، والفهرس: {index}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
