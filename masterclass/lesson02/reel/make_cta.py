"""CTA ending for the Lesson 2 Instagram reel: (1) PDF notes -> "comment PDF", (2) full masterclass free on YouTube -> subscribe.

  python masterclass/lesson02/reel/make_cta.py      (after make_reel.py)
Writes cta1.wav/cta2.wav (Sarvam sunny_hi_reels, same voice as the lesson), card1.png/card2.png, reel_final.mp4.
Policy (YT_POLICY rule 4/5): no reward for subscribing and no made-up "worth Rs X" claim; "comment PDF" is IG only.
"""
import os, subprocess, sys, wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
LESSON = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(LESSON))
sys.path.insert(0, os.path.join(ROOT, "tools"))

LINES = {
    "cta1": "ये सब, और इससे भी ज़्यादा, पूरी डिटेल में एक पीडीएफ़ में दिया है। पीडीएफ़ चाहिए, तो कमेंट में लिखो, पीडीएफ़।",
    "cta2": "और पूरी फ़ॉरेक्स मास्टरक्लास, बयालीस लेसन, ज़ीरो से प्रो तक, यूट्यूब पर सबके लिए बिल्कुल फ़्री है। "
            "अगला लेसन मिस न हो, तो यूट्यूब पर ट्रेड विद कैप्टन प्रवीण को सब्सक्राइब करो।",
}
CFG = {"speaker": "sunny_hi_reels", "model": "bulbul:v4-flash", "pace": 1.1, "temperature": 0.9}
W, H = 1080, 1920
FX = os.path.join(ROOT, "tools", "fonts", "Poppins-ExtraBold.ttf")
FB = os.path.join(ROOT, "tools", "fonts", "Poppins-SemiBold.ttf")


def F(f, n):
    return ImageFont.truetype(f, n)


def wav_len(p):
    with wave.open(p) as w:
        return w.getnframes() / w.getframerate()


def center(d, y, txt, size, font=FX, fg="#111", bg=None, shadow=True):
    f = F(font, size)
    w = d.textlength(txt, font=f)
    x = (W - w) / 2
    if bg:
        if shadow:
            d.rectangle((x - 26 + 12, y + 14, x + w + 26 + 12, y + size * 1.3 + 12), fill="#111")
        d.rectangle((x - 26, y + 2, x + w + 26, y + size * 1.3), fill=bg)
    d.text((x, y), txt, font=f, fill=fg)


def paper(d):
    d.rectangle((0, 0, W, H), fill="#f3efe6")
    d.polygon([(-20, 0), (720, 0), (660, 130), (-20, 170)], fill="#f7c51e")
    d.polygon([(360, H), (W + 20, H), (W + 20, H - 200), (400, H - 130)], fill="#f7c51e")


def card1(path):
    cover = os.path.join(HERE, "pdf_cover.png")
    if not os.path.exists(cover):
        from html_render import screenshot
        screenshot(os.path.join(LESSON, "notes", "notes.html"), cover, 794, 1000)
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    paper(d)
    center(d, 210, "YE SAB DETAIL MEIN", 74)
    center(d, 310, "FREE PDF NOTES", 96, fg="#111", bg="#f7c51e")
    pc = Image.open(cover).convert("RGB").crop((0, 0, 794, 980)).resize((560, 691))
    sheet = Image.new("RGB", (580, 711), "#111")
    sheet.paste(pc, (10, 10))
    sheet = sheet.rotate(-5, expand=True, fillcolor="#f3efe6")
    im.paste(sheet, ((W - sheet.width) // 2, 500))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((640, 1130, 960, 1200), 35, fill="#111")
    d.text((672, 1138), "8 PAGES · QUIZ", font=F(FX, 36), fill="#f7c51e")
    center(d, 1320, "PDF CHAHIYE?", 110)
    center(d, 1490, "COMMENT KARO: PDF", 78, fg="#111", bg="#22c55e")
    d.text((60, 1820), "Sirf education · financial advice nahi · AI generated", font=F(FB, 26), fill="#555")
    im.save(path)


def card2(path):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    paper(d)
    center(d, 230, "POORI", 90)
    center(d, 350, "FOREX MASTERCLASS", 78, fg="#fff", bg="#111")
    center(d, 520, "42 LESSONS · ZERO SE PRO", 58)
    # YouTube style card
    d.rounded_rectangle((90, 680, 990, 1260), 44, fill="#fff", outline="#111", width=8)
    d.rounded_rectangle((90 + 14, 680 + 14, 990 + 14, 1260 + 14), 44, outline="#111", width=0)
    d.ellipse((150, 740, 370, 960), fill="#f7c51e", outline="#111", width=8)
    f = F(FX, 96)
    d.text((260 - d.textlength("CP", font=f) / 2, 790), "CP", font=f, fill="#111")
    d.text((400, 760), "TRADE WITH", font=F(FX, 52), fill="#111")
    d.text((400, 830), "CAPTAIN PRAVIN", font=F(FX, 56), fill="#111")
    d.text((402, 910), "@tradewithcaptainpravin", font=F(FB, 32), fill="#64748b")
    d.rounded_rectangle((180, 1030, 900, 1180), 75, fill="#e11d1d")
    f = F(FX, 78)
    d.text((540 - d.textlength("SUBSCRIBE", font=f) / 2, 1048), "SUBSCRIBE", font=f, fill="#fff")
    center(d, 1360, "YOUTUBE PAR", 84)
    center(d, 1475, "BILKUL FREE", 110, fg="#111", bg="#22c55e")
    center(d, 1680, "AGLA LESSON MISS NAHI HOGA", 46)
    im.save(path)


def main():
    from longform_tts_sarvam import tts
    lens = {}
    for k, txt in LINES.items():
        p = os.path.join(HERE, k + ".wav")
        if not os.path.exists(p):
            open(p, "wb").write(tts(txt, CFG))
        lens[k] = wav_len(p)
    card1(os.path.join(HERE, "card1.png"))
    card2(os.path.join(HERE, "card2.png"))
    d1, d2 = lens["cta1"] + 0.5, lens["cta2"] + 0.9
    music = os.path.join(LESSON, "hf", "music.wav")
    out = os.path.join(HERE, "cta.mp4")
    fps = 30
    zp = lambda d, i: (f"[{i}:v]scale=1188:2112,zoompan=z='min(1+0.0012*on,1.08)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2'"  # noqa: E731
                       f":d={int(d * fps)}:s={W}x{H}:fps={fps},fade=t=in:st=0:d=0.2,setsar=1[c{i}]")
    flt = [zp(d1, 0), zp(d2, 1), "[c0][c1]concat=n=2:v=1:a=0[v]",
           f"[2:a]adelay=200|200,apad=whole_dur={d1:.3f}[x1];[3:a]adelay=200|200,apad=whole_dur={d2:.3f}[x2];"
           f"[x1][x2]concat=n=2:v=0:a=1,aresample=48000[vo];"
           f"[4:a]atrim=start=300:duration={d1 + d2:.3f},asetpts=PTS-STARTPTS,volume=0.09,aresample=48000[mu];"
           f"[vo][mu]amix=inputs=2:duration=first:normalize=0,volume=1.0[a]"]
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(HERE, "card1.png"),
                    "-i", os.path.join(HERE, "card2.png"), "-i", os.path.join(HERE, "cta1.wav"),
                    "-i", os.path.join(HERE, "cta2.wav"), "-i", music, "-filter_complex", ";".join(flt),
                    "-map", "[v]", "-map", "[a]", "-t", f"{d1 + d2:.3f}", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out], check=True)
    final = os.path.join(HERE, "reel_final.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(HERE, "reel.mp4"), "-i", out, "-filter_complex",
                    "[0:v]setsar=1[v0];[1:v]setsar=1[v1];[v0][0:a][v1][1:a]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]",
                    "-r", "30", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", final], check=True)
    print("cta", round(d1, 2), round(d2, 2), "->", final)


if __name__ == "__main__":
    main()
