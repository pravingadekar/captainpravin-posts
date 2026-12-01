"""Build the DAY 1-100 candlestick notebook PDF.

Usage:  python tools/make_candle_pdf.py [--first 1] [--last 100] [--out candlestick/pdf/...pdf]

Cover page + index (DAY -> topic, from each caption.txt) + the 5 notebook pages of
every DAY in order. Pages are scaled to 720x1280 JPEG so the PDF stays well under
GitHub's 100 MB file limit. Missing DAYs are listed and skipped (use --strict to fail).
"""
import argparse
import io
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DAYS = ROOT / "candlestick" / "days"
FONTS = ROOT / "tools" / "fonts"
W, H = 720, 1280
BG = (255, 250, 238)       # notebook cream
INK = (33, 37, 41)
ACCENT = (200, 40, 40)
MUTED = (110, 110, 110)

DISCLAIMER = ("Educational content only. Not financial advice. No pattern works 100% of the time. "
              "Trading has high risk; use stop loss and risk management.")


def font(weight, size):
    return ImageFont.truetype(str(FONTS / f"Poppins-{weight}.ttf"), size)


def topic_of(day_dir: Path) -> str:
    cap = day_dir / "caption.txt"
    if cap.exists():
        for line in cap.read_text(encoding="utf-8").splitlines():
            if "DAY" in line:
                m = re.search(r"\(([^()]+)\)", line)
                if m:
                    return m.group(1).strip()
    t = day_dir / "topic.txt"   # optional, for rebuilt DAYs without a caption
    return t.read_text(encoding="utf-8").strip() if t.exists() else ""


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=fnt) <= width:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def cover(first, last):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    for y in range(160, H - 120, 48):                 # ruled notebook lines
        d.line([(60, y), (W - 60, y)], fill=(214, 228, 240), width=2)
    d.line([(110, 0), (110, H)], fill=(240, 170, 170), width=3)
    d.text((W // 2, 250), "TRADE WITH CAPTAIN PRAVIN", font=font("SemiBold", 34), fill=MUTED, anchor="mm")
    d.text((W // 2, 470), f"{last - first + 1} DAYS", font=font("ExtraBold", 120), fill=ACCENT, anchor="mm")
    d.text((W // 2, 600), "Candlestick & Chart", font=font("Bold", 58), fill=INK, anchor="mm")
    d.text((W // 2, 675), "Pattern Notebook", font=font("Bold", 58), fill=INK, anchor="mm")
    d.text((W // 2, 790), f"DAY {first} to DAY {last}  |  Hindi", font=font("Medium", 36), fill=INK, anchor="mm")
    d.text((W // 2, 850), "5 notebook pages per lesson", font=font("Regular", 30), fill=MUTED, anchor="mm")
    y = H - 260
    for line in wrap(d, DISCLAIMER, font("Regular", 24), W - 180):
        d.text((W // 2, y), line, font=font("Regular", 24), fill=MUTED, anchor="mm")
        y += 36
    d.text((W // 2, H - 90), "@tradewithcaptainpravin", font=font("SemiBold", 30), fill=ACCENT, anchor="mm")
    return im


def index_pages(entries):
    per_page, pages = 34, []
    for start in range(0, len(entries), per_page):
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        d.text((W // 2, 90), "INDEX", font=font("ExtraBold", 56), fill=ACCENT, anchor="mm")
        y, f_day, f_t = 170, font("Bold", 26), font("Regular", 26)
        for day, topic, page_no in entries[start:start + per_page]:
            d.text((70, y), f"DAY {day}", font=f_day, fill=INK)
            t = topic or "-"
            while d.textlength(t, font=f_t) > W - 330 and len(t) > 4:
                t = t[:-2]
            if t != (topic or "-"):
                t = t.rstrip() + "..."
            d.text((210, y), t, font=f_t, fill=INK)
            d.text((W - 70, y), str(page_no), font=f_t, fill=MUTED, anchor="ra")
            y += 37
        pages.append(im)
    return pages


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--first", type=int, default=1)
    ap.add_argument("--last", type=int, default=100)
    ap.add_argument("--out", default=None)
    ap.add_argument("--quality", type=int, default=62)
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    out = Path(a.out) if a.out else ROOT / "candlestick" / "pdf" / f"Captain_Pravin_Candlestick_Notebook_DAY{a.first}-{a.last}.pdf"

    days, missing = [], []
    for n in range(a.first, a.last + 1):
        dd = DAYS / f"DAY{n:03d}"
        pages = [dd / f"page{i}.png" for i in range(1, 6)]
        if all(p.exists() for p in pages):
            days.append((n, topic_of(dd), pages))
        else:
            missing.append(n)
    if missing:
        print("MISSING DAYs:", ", ".join(map(str, missing)))
        if a.strict:
            sys.exit(1)
    if not days:
        sys.exit("no DAY pages found")

    n_index = -(-len(days) // 34)
    entries, page_no = [], 1 + n_index + 1          # cover + index pages, then content
    for n, topic, _ in days:
        entries.append((n, topic, page_no))
        page_no += 5

    def jpeg(im):
        buf = io.BytesIO()
        im.convert("RGB").resize((W, H), Image.LANCZOS).save(buf, "JPEG", quality=a.quality, optimize=True)
        buf.seek(0)
        return Image.open(buf)

    head = [cover(a.first, a.last)] + index_pages(entries)
    rest = (jpeg(Image.open(p)) for _, _, pages in days for p in pages)
    out.parent.mkdir(parents=True, exist_ok=True)
    first = jpeg(head[0])
    first.save(out, "PDF", save_all=True, resolution=96,
               append_images=[jpeg(h) for h in head[1:]] + list(rest),
               title=f"Trade With Captain Pravin - {len(days)} Days Candlestick Notebook",
               author="Trade With Captain Pravin")
    mb = out.stat().st_size / 1e6
    print(f"OK {out}  days={len(days)}  pages={page_no - 1}  size={mb:.1f} MB")
    for n, t, _ in days:
        if not t:
            print(f"  note: DAY {n} has no topic for the index (add caption.txt or topic.txt)")


if __name__ == "__main__":
    main()
