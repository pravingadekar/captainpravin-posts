"""Opener + ending for the Lesson 2 IG/FB reel (user 12 Dec: "shuru mein hi benefit dikhao"):\nopener = PDF notes -> "comment PDF" (card1, cta0), ending = full masterclass free on YouTube -> subscribe (card2, cta2).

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
    "cta0": "करेंसी पेयर का पूरा लेसन, और साथ में फ़्री पीडीएफ़ नोट्स। पीडीएफ़ चाहिए, तो अभी कमेंट में लिखो, पीडीएफ़।",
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
    center(d, 210, "CURRENCY PAIR LESSON +", 70)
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


def clip(card, voice, dur, mu_at, out, fade=True):
    """One card with a slow punch-in zoom, the voice (0.2 s in) over a soft bed of the lesson's own music."""
    fps = 30
    music = os.path.join(LESSON, "hf", "music.wav")
    fv = ",fade=t=in:st=0:d=0.2" if fade else ""
    flt = (f"[0:v]scale=1188:2112,zoompan=z='min(1+0.0012*on,1.08)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2'"
           f":d={int(dur * fps)}:s={W}x{H}:fps={fps}{fv},setsar=1[v];"
           f"[1:a]adelay=200|200,apad=whole_dur={dur:.3f},aresample=48000[vo];"
           f"[2:a]atrim=start={mu_at}:duration={dur:.3f},asetpts=PTS-STARTPTS,volume=0.09,aresample=48000[mu];"
           f"[vo][mu]amix=inputs=2:duration=first:normalize=0[a]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", card, "-i", voice, "-i", music, "-filter_complex", flt,
                    "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out], check=True)


def main():
    """Final reel = opener (benefit first: PDF, comment PDF) + lesson cut + end card (masterclass free on YouTube)."""
    from longform_tts_sarvam import tts
    lens = {}
    for k, txt in LINES.items():
        p = os.path.join(HERE, k + ".wav")
        if not os.path.exists(p):
            open(p, "wb").write(tts(txt, CFG))
        lens[k] = wav_len(p)
    j = lambda n: os.path.join(HERE, n)  # noqa: E731
    card1(j("card1.png"))
    card2(j("card2.png"))
    d0, d2 = lens["cta0"] + 0.45, lens["cta2"] + 0.9
    clip(j("card1.png"), j("cta0.wav"), d0, 280, j("open.mp4"), fade=False)
    clip(j("card2.png"), j("cta2.wav"), d2, 300, j("end.mp4"))
    final = j("reel_final.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", j("open.mp4"), "-i", j("reel.mp4"), "-i", j("end.mp4"),
                    "-filter_complex", "[0:v]setsar=1[v0];[1:v]setsar=1[v1];[2:v]setsar=1[v2];"
                    "[1:a]aresample=48000[a1];[v0][0:a][v1][a1][v2][2:a]concat=n=3:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]",
                    "-r", "30", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", final], check=True)
    print("open", round(d0, 2), "end", round(d2, 2), "->", final)


if __name__ == "__main__":
    main()
