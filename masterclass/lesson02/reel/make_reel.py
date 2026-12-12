"""Instagram 9:16 reel cut from Lesson 2 (video.mp4): hook (a1, a2) + golden rule (b8, b9, b10).

  python masterclass/lesson02/reel/make_reel.py
Writes reel/frame.png (paper frame with headline) and reel/reel.mp4 (1080x1920).
Scene times are rebuilt the same way tools/hf_masterclass_full.py lays them out.
"""
import json, os, subprocess, sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LESSON = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(LESSON))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from hf_lesson import SR, load_wav, trim  # noqa: E402

LEAD, GAP = 0.4, 0.55
PICK = [["a1", "a2"], ["b8", "b9", "b10"]]


def scene_times():
    s = json.load(open(os.path.join(LESSON, "script.json"), encoding="utf-8"))
    t, out = 0.0, {}
    for part in s["parts"]:
        for sc in part["scenes"]:
            d = LEAD + len(trim(load_wav(os.path.join(LESSON, "voice", sc["id"] + ".wav")))) / SR + GAP
            out[sc["id"]] = (t, t + d)
            t += d
    return out


def frame(path):
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), "#f3efe6")
    d = ImageDraw.Draw(im)
    fx = os.path.join(ROOT, "tools", "fonts", "Poppins-ExtraBold.ttf")
    fb = os.path.join(ROOT, "tools", "fonts", "Poppins-SemiBold.ttf")
    F = lambda f, n: ImageFont.truetype(f, n)  # noqa: E731
    d.polygon([(-20, 0), (700, 0), (640, 120), (-20, 160)], fill="#f7c51e")
    d.polygon([(380, H), (W + 20, H), (W + 20, H - 190), (420, H - 120)], fill="#f7c51e")
    # brand pill
    d.rounded_rectangle((60, 180, 560, 250), 35, fill="#111")
    d.text((90, 189), "FOREX MASTERCLASS · L2", font=F(fx, 34), fill="#f7c51e")

    def line(y, txt, size, bg=None, fg="#111"):
        f = F(fx, size)
        w = d.textlength(txt, font=f)
        x = (W - w) / 2
        if bg:
            d.rectangle((x - 22, y + 8, x + w + 22, y + size * 1.22), fill=bg)
            d.rectangle((x - 22 + 10, y + size * 1.22, x + w + 22 + 10, y + size * 1.22 + 10), fill="#111")
        d.text((x, y), txt, font=f, fill=fg)

    line(300, "155 BADA YA 1.08?", 92)
    line(430, "YEN SASTA HAI?", 92, bg="#22c55e")
    # video slot 1188x668 cropped to 1080x668 at y=640
    d.rectangle((0, 632, W, 640 + 668 + 8), fill="#111")
    # benefit stays on screen the whole reel (user 12 Dec 2026)
    line(1370, "FREE PDF NOTES CHAHIYE?", 60)
    line(1455, "COMMENT KARO: PDF", 78, bg="#22c55e")
    line(1615, "POORI MASTERCLASS: YOUTUBE PE FREE", 38)
    d.text((60, 1700), "AI generated visuals & voice · Sirf education, financial advice nahi", font=F(fb, 24), fill="#555")
    im.save(path)


def main():
    times = scene_times()
    src = os.path.join(LESSON, "video.mp4")
    fr = os.path.join(HERE, "frame.png")
    frame(fr)
    segs = [(times[g[0]][0], times[g[-1]][1]) for g in PICK]
    parts, flt = [], []
    for i, (a, b) in enumerate(segs):
        flt.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,scale=1188:668,crop=1080:668,fade=t=in:st=0:d=0.15[v{i}];"
                   f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.05,afade=t=out:st={b - a - 0.15:.3f}:d=0.15[a{i}]")
        parts.append(f"[v{i}][a{i}]")
    n = len(segs)
    flt.append("".join(parts) + f"concat=n={n}:v=1:a=1[vv][aa];[1:v][vv]overlay=0:640[out]")
    out = os.path.join(HERE, "reel.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-loop", "1", "-i", fr, "-filter_complex", ";".join(flt),
                    "-map", "[out]", "-map", "[aa]", "-shortest", "-r", "30", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print("reel", out, "segments", [(round(a, 2), round(b, 2)) for a, b in segs])


if __name__ == "__main__":
    main()
