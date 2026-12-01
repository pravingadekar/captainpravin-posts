"""Editorial-style 9:16 reel (cream paper, serif headlines, red accent, Hindi karaoke words) announcing the
DAY 1-100 candlestick notebook PDF. Same look as reels/2026-12-01-ai-chart-editorial.

  python tools/hf_reel_editorial_pdf.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4

Needs <folder>/script.json chapters c1..c5 and voice/c1..c5.wav (Sarvam ratan, see script.json "sarvam").
"""
import json, os, sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import Reel, W, H, T, esc, pop, ding, whoosh, boom, music  # noqa: E402
from hf_lesson import word_times  # noqa: E402

RED, GRN, INK, MUT = "#c8322b", "#1f8a4c", "#1d1d1f", "#8a8580"
CREAM, PINK, MINT = "#f2eee6", "#f4ddd6", "#e6f2ea"
RED_W = ["सौ", "पीडीएफ", "नहीं", "स्टॉप", "लॉस,", "कमेंट", "प्रतिशत"]
GRN_W = ["आसान", "सेव", "कन्फर्मेशन", "पांच", "नोटबुक,", "भेजो।", "आपका"]
SHOW_DAY = "DAY071"         # pages shown in the "5 pages" chapter (Head & Shoulders)


class Ed(Reel):
    def head(self, k, tag, title_html, until):
        a = self.seg[k - 1][0] - 0.3          # k = chapter number (1-based)
        self.el.append(f'<div id="hd{k}" class="hd"><div class="tg">{tag}</div><div class="tt">{title_html}</div></div>')
        self.js.append(f'tl.fromTo("#hd{k}",{{opacity:0,y:-24}},{{opacity:1,y:0,duration:0.35,ease:"expo.out",'
                       f'immediateRender:false}},{T(max(a, 0.05))});')
        self.js.append(f'tl.to("#hd{k}",{{opacity:0,duration:0.2}},{T(until - 0.2)});')
        self.js.append(f'tl.set("#hd{k}",{{visibility:"hidden"}},{T(until)});')

    def pop_in(self, sel, at, sfx=True, y=30):
        self.js.append(f'tl.fromTo("{sel}",{{opacity:0,y:{y},scale:0.92}},{{opacity:1,y:0,scale:1,duration:0.35,'
                       f'ease:"back.out(2)",immediateRender:false}},{T(at)});')
        if sfx:
            self.sfx.append((pop(0.06, 1200), at, 0.35))

    def out(self, sel, at):
        self.js.append(f'tl.to("{sel}",{{opacity:0,duration:0.2}},{T(at - 0.2)});')
        self.js.append(f'tl.set("{sel}",{{visibility:"hidden"}},{T(at)});')

    def frame(self):
        self.el.append('<div id="rule"><i id="ruler"></i></div>')
        self.js.append(f'tl.fromTo("#ruler",{{scaleX:0}},{{scaleX:1,duration:{self.total:.2f},ease:"none"}},0);')
        self.el.append('<div id="foot"><b>Sirf education ke liye | Investment advice nahi</b>'
                       '<span>AI voice | Example pages | Koi pattern 100% nahi</span></div>')
        ends = [self.seg[k + 1][0] - 0.15 for k in range(len(self.seg) - 1)] + [self.total + 1]
        bgs = [CREAM, CREAM, CREAM, PINK, MINT]
        for k in range(1, 5):
            if bgs[k] != bgs[k - 1]:
                self.js.append(f'tl.to("#bg",{{background:"{bgs[k]}",duration:0.3}},{T(self.seg[k][0] - 0.3)});')
            self.sfx.append((whoosh(0.4), self.seg[k][0] - 0.3, 0.4))
        return ends

    def captions(self, top=1440):
        for i, c in enumerate(self.s["chapters"]):
            wt = word_times(c["text"], *self.seg[i])
            groups, cur = [], []
            for wd in wt:
                cur.append(wd)
                if len(cur) >= 3 or wd[0].endswith((",", "।", "?", "!")):
                    groups.append(cur)
                    cur = []
            if cur:
                groups.append(cur)
            for g, grp in enumerate(groups):
                gid = f"cp{i}_{g}"
                self.el.append(f'<div id="{gid}" class="cap" style="top:{top}px">' + " ".join(
                    f'<span id="{gid}_{k}">{esc(w)}</span>' for k, (w, a, b) in enumerate(grp)) + "</div>")
                g0 = grp[0][1] - 0.04
                nxt = groups[g + 1][0][1] - 0.04 if g + 1 < len(groups) else grp[-1][2] + 0.25
                self.js.append(f'tl.fromTo("#{gid}",{{opacity:0,scale:0.9}},{{opacity:1,scale:1,duration:0.12,'
                               f'ease:"back.out(2)",immediateRender:false}},{T(g0)});')
                for k, (w, a, b) in enumerate(grp):
                    col = RED if any(x in w for x in RED_W) else GRN if any(x in w for x in GRN_W) else INK
                    self.js.append(f'tl.to("#{gid}_{k}",{{color:"{col}",duration:0.05}},{T(a)});')
                self.js.append(f'tl.to("#{gid}",{{opacity:0,duration:0.06}},{T(nxt - 0.06)});')
                self.js.append(f'tl.set("#{gid}",{{visibility:"hidden"}},{T(nxt)});')

    # ------------------------------------------------------------------ chapters
    def c1(self, end):
        a, e = self.seg[0]
        self.el.append('<div id="c1"><div class="kick">TRADER KI NOTEBOOK</div><div class="big">100 DAYS</div>'
                       '<div class="timer"><span id="cnt">DAY 001</span></div><div class="sub">1 notebook. 1 PDF.</div></div>')
        self.pop_in("#c1 .kick", 0.1, sfx=False)
        self.js.append(f'tl.fromTo("#c1 .big",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.4,ease:"power4.out",'
                       f'immediateRender:false}},{T(0.25)});')
        self.sfx.append((boom(), 0.25, 0.6))
        self.pop_in("#c1 .timer", 0.6, sfx=False)
        steps = [1, 3, 7, 12, 18, 25, 33, 42, 51, 60, 68, 75, 81, 86, 90, 93, 96, 98, 99, 100]
        for j, n in enumerate(steps):
            at = 0.7 + j * 0.075
            self.js.append(f'tl.set("#cnt",{{innerHTML:"DAY {n:03d}"}},{T(at)});')
            if j % 3 == 0:
                self.sfx.append((pop(0.02, 2400), at, 0.2))
        done = 0.7 + len(steps) * 0.075
        self.js.append(f'tl.to("#cnt",{{color:"{RED}",duration:0.15}},{T(done)});')
        self.sfx.append((ding(), done, 0.5))
        self.pop_in("#c1 .sub", a + (e - a) * 0.55)
        self.out("#c1", end)

    def c2(self, end):
        a, e = self.seg[1]
        d = e - a
        self.head(2, "ANDAR KYA HAI", 'Ek PDF, <em>3 cheezein</em>', end)
        cards = [("Candlestick Patterns", "Hammer · Doji · Engulfing · Morning Star"),
                 ("Chart Patterns", "Head &amp; Shoulders · Flag · Triangle · Cup"),
                 ("Risk Management", "Stop-Loss · Position Size · Risk:Reward")]
        self.el.append('<div id="c2">' + "".join(
            f'<div class="card" id="cd{j}"><b>0{j + 1}</b><div><h3>{t}</h3><p>{s}</p></div></div>'
            for j, (t, s) in enumerate(cards)) + "</div>")
        for j, f in enumerate((0.02, 0.28, 0.52)):
            self.pop_in(f"#cd{j}", a + d * f)
        self.out("#c2", end)

    def c3(self, end):
        a, e = self.seg[2]
        d = e - a
        self.head(3, "500 PAGES", 'Har lesson = <em>5 pages</em>', end)
        rots = [-14, -7, 0, 7, 14]
        xs = [70, 230, 390, 550, 710]
        self.el.append('<div id="c3">' + "".join(
            f'<img id="pg{j}" class="pg" src="assets/p{j + 1}.jpg" style="left:{xs[j]}px;transform:rotate({rots[j]}deg)"/>'
            for j in range(5)) + '<div id="math">100 × 5 = <em>500 PAGES</em></div></div>')
        for j in range(5):
            at = a - 0.1 + j * 0.16
            self.js.append(f'tl.fromTo("#pg{j}",{{opacity:0,y:160,rotation:{rots[j] * 2}}},{{opacity:1,y:0,rotation:{rots[j]},'
                           f'duration:0.4,ease:"back.out(1.6)",immediateRender:false}},{T(at)});')
            self.sfx.append((pop(0.05, 700 + 120 * j), at, 0.3))
        self.pop_in("#math", a + d * 0.6)
        self.sfx.append((ding(), a + d * 0.6, 0.45))
        self.out("#c3", end)

    def c4(self, end):
        a, e = self.seg[3]
        d = e - a
        self.el.append('<div id="c4"><div class="ban">YAAD RAKHO!</div>'
                       '<div class="row" id="r0"><b>01</b><span>Pattern 100% <em>NAHI</em> chalta</span></div>'
                       '<div class="row" id="r1"><b>02</b><span>Confirmation <i>zaroori</i></span></div>'
                       '<div class="row" id="r2"><b>03</b><span>Stop-loss + risk = <em>AAPKA</em> kaam</span></div></div>')
        self.js.append(f'tl.fromTo("#c4 .ban",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:0.3,ease:"power4.out",'
                       f'immediateRender:false}},{T(a - 0.2)});')
        self.sfx.append((boom(), a - 0.2, 0.5))
        for j, f in enumerate((0.15, 0.5, 0.72)):
            self.pop_in(f"#r{j}", a + d * f)
        self.out("#c4", end)

    def c5(self, end):
        a, e = self.seg[4]
        d = e - a
        self.el.append('<div id="c5"><div class="tt2">PDF ka link<br><em>PEHLE COMMENT</em> mein</div>'
                       '<div class="cmt"><div class="av">CP</div><div class="cb"><div class="nm">@tradewithcaptainpravin '
                       '<span>PINNED</span></div><div class="tx">FREE PDF: 100 Days Candlestick &amp; Chart Pattern Notebook'
                       ' (Hindi) <u>link</u></div></div></div>'
                       '<div class="btns"><div id="bs" class="bt">SAVE karo</div><div id="bsh" class="bt bt2">Dost ko bhejo</div></div>'
                       '<div class="arrow" id="arw">&#8595;</div></div>')
        self.js.append(f'tl.fromTo("#c5 .tt2",{{opacity:0,y:-24}},{{opacity:1,y:0,duration:0.35,ease:"expo.out",'
                       f'immediateRender:false}},{T(a - 0.2)});')
        self.pop_in("#c5 .cmt", a + d * 0.12)
        self.js.append(f'tl.fromTo("#arw",{{opacity:0,y:-20}},{{opacity:1,y:10,duration:0.4,yoyo:true,repeat:5,ease:"sine.inOut",'
                       f'immediateRender:false}},{T(a + d * 0.2)});')
        self.pop_in("#bs", a + d * 0.5)
        self.pop_in("#bsh", a + d * 0.72)
        self.js.append(f'tl.to("#bs",{{scale:1.07,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{T(a + d * 0.5 + 0.4)});')


def copy_pages(folder):
    dst = os.path.join(folder, "hf", "assets")
    os.makedirs(dst, exist_ok=True)
    src = os.path.join(os.path.dirname(HERE), "candlestick", "days", SHOW_DAY)
    for i in range(1, 6):
        Image.open(os.path.join(src, f"page{i}.png")).convert("RGB").resize((360, 640), Image.LANCZOS).save(
            os.path.join(dst, f"p{i}.jpg"), quality=88)


CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Inter:wght@600;700;800;900&family=JetBrains+Mono:wght@700;800&display=block');
@font-face{{font-family:'HindiUI';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:700 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:{CREAM}}}
#root{{position:relative;width:100%;height:100%;overflow:hidden;font-family:'Inter','HindiUI',sans-serif;color:{INK}}}
#bg{{position:absolute;inset:0;background:{CREAM}}}
#grid{{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#ffffff55,#00000008 80%)}}
#rule{{position:absolute;left:60px;right:60px;top:64px;height:3px;background:#d9d3c8}}
#rule i{{position:absolute;left:0;top:-1px;height:5px;width:100%;background:{RED};transform-origin:0 50%;transform:scaleX(0)}}
#foot{{position:absolute;left:60px;right:60px;top:1745px;border-top:3px solid #cfc8bc;padding-top:22px;text-align:center}}
#foot b{{display:block;font:800 30px 'Inter'}}
#foot span{{display:block;font:600 24px 'Inter';color:{MUT};margin-top:6px}}
.hd{{position:absolute;left:60px;right:60px;top:130px;text-align:center;opacity:0}}
.tg{{display:inline-block;font:800 32px 'Inter';letter-spacing:.22em;color:{RED};border-bottom:4px solid {RED};padding-bottom:4px}}
.tt{{font:400 92px/1.1 'DM Serif Display';margin-top:26px}}
.tt em,.tt2 em{{font-style:normal;color:{RED}}}
#c1{{position:absolute;left:0;right:0;top:250px;text-align:center}}
#c1 .kick{{font:400 60px 'DM Serif Display';letter-spacing:.02em;opacity:0}}
#c1 .big{{font:400 210px/1 'DM Serif Display';color:{RED};margin-top:20px;opacity:0}}
#c1 .timer{{display:inline-block;margin-top:50px;padding:24px 50px;border-top:4px solid {INK};border-bottom:4px solid {INK};
 font:800 110px 'JetBrains Mono';letter-spacing:.04em;opacity:0}}
#c1 .sub{{font:700 54px 'Inter';color:{MUT};margin-top:50px;opacity:0}}
#c2{{position:absolute;left:70px;right:70px;top:520px}}
.card{{display:flex;align-items:center;gap:34px;background:#fffdf8;border:3px solid #e3ddd2;border-radius:18px;
 padding:40px 40px;margin-bottom:34px;box-shadow:0 10px 30px #0000000f;opacity:0}}
.card b{{font:800 64px 'JetBrains Mono';color:{RED}}}
.card h3{{font:400 64px/1.1 'DM Serif Display'}}
.card p{{font:700 32px/1.35 'Inter';color:#5b5650;margin-top:10px}}
#c3{{position:absolute;left:0;right:0;top:0;height:{H}px}}
.pg{{position:absolute;top:470px;width:300px;height:533px;border-radius:10px;box-shadow:0 16px 40px #00000030;opacity:0;
 border:3px solid #fff}}
#math{{position:absolute;left:0;right:0;top:1130px;text-align:center;font:800 70px 'JetBrains Mono';opacity:0}}
#math em{{font-style:normal;color:{RED}}}
#c4{{position:absolute;left:70px;right:70px;top:300px;text-align:center}}
#c4 .ban{{display:inline-block;background:{RED};color:#fff;font:400 100px 'DM Serif Display';padding:22px 60px;opacity:0;
 margin-bottom:70px}}
.row{{display:flex;align-items:center;gap:30px;text-align:left;background:#fffaf6;border-radius:14px;padding:34px 40px;
 margin-bottom:30px;font:800 54px 'Inter';opacity:0}}
.row b{{font:800 40px 'JetBrains Mono';color:{RED}}}
.row em{{font-style:normal;color:{RED}}}
.row i{{font-style:normal;color:{GRN}}}
#c5{{position:absolute;left:60px;right:60px;top:200px;text-align:center}}
.tt2{{font:400 104px/1.08 'DM Serif Display';opacity:0}}
.cmt{{display:flex;gap:26px;text-align:left;margin-top:80px;background:#fff;border-radius:26px;padding:34px;
 box-shadow:0 14px 40px #0000001a;opacity:0}}
.av{{flex:none;width:110px;height:110px;border-radius:50%;background:{GRN};color:#fff;font:900 46px/110px 'Inter';text-align:center}}
.nm{{font:800 34px 'Inter'}}
.nm span{{display:inline-block;margin-left:10px;padding:4px 14px;border-radius:8px;background:{RED};color:#fff;font:800 22px 'Inter';
 letter-spacing:.1em;vertical-align:middle}}
.tx{{font:700 40px/1.3 'Inter';margin-top:12px}}
.tx u{{color:#1a5fd1}}
.arrow{{font:900 90px 'Inter';color:{RED};margin-top:10px;opacity:0}}
.btns{{display:flex;gap:30px;justify-content:center;margin-top:40px}}
.bt{{padding:26px 46px;border-radius:60px;background:{INK};color:#fff;font:800 50px 'Inter';opacity:0}}
.bt2{{background:{GRN}}}
.cap{{position:absolute;left:40px;right:40px;text-align:center;font-family:'HindiUI';font-weight:900;font-size:90px;
 line-height:1.2;color:#b8b2a8;opacity:0;text-shadow:0 4px 0 #ffffff,0 8px 24px #00000022}}
.cap span{{display:inline-block;margin:0 10px}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    r = Ed(folder, s)
    ends = r.frame()
    r.c1(ends[0]); r.c2(ends[1]); r.c3(ends[2]); r.c4(ends[3]); r.c5(ends[4])
    r.captions()
    copy_pages(folder)
    D.CSS = CSS
    r.write(music(folder))


if __name__ == "__main__":
    main()
