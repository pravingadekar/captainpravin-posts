"""Dark 9:16 chart-pattern reel: Ascending Triangle, "Breakout ya Trap?" (black bg, big candles, pill tags,
TRAP stamp, 3-check chips, comment CTA). Built on hf_reel_dark.Reel.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_triangle.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4

script.json chapters: c1 hook, c2 pattern, c3 trap, c4 real (3 checks + SL), c5 CTA.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import Reel, G, R, Y, W, T, esc, pop, ding, boom, whoosh, riser  # noqa: E402

O = "#ff8a3d"
RES = 60.0
PY0, PY1, YT, YB = 42, 74, 520, 1290
VY = 1380
CX0, CSTEP, CW = 40, 37, 26
SL_PRICE = 54.6

# (open, close, high, low): flat top at 60, higher lows 48 -> 52 -> 55.5
BASE = [(44.5, 48, 48.6, 44), (48, 52, 52.6, 47.4), (52, 56, 56.7, 51.5), (56, 59.2, 60, 55.6),
        (59.2, 55, 59.6, 54.4), (55, 51, 55.5, 50.4), (51, 49, 51.6, 48), (49, 53.5, 54, 48.6),
        (53.5, 57.5, 58, 53), (57.5, 59.4, 60, 57), (59.4, 55.5, 59.8, 55), (55.5, 53, 56, 52),
        (53, 57, 57.5, 52.6), (57, 59.5, 60, 56.6), (59.5, 57, 59.8, 56.6), (57, 56.2, 57.4, 55.5),
        (56.2, 58.6, 59, 55.9), (58.6, 59.3, 59.7, 58.2)]
TOUCH = [3, 9, 13]
HL = [(6, 48.0), (11, 52.0), (15, 55.5)]
TRAP = [(59.3, 59.6, 62.8, 58.9), (59.6, 57, 59.9, 56.6), (57, 55, 57.3, 54.5), (55, 52.5, 55.4, 52),
        (52.5, 53.2, 53.8, 52), (53.2, 50.5, 53.5, 50), (50.5, 49, 51, 48.5), (49, 49.8, 50.3, 48.6),
        (49.8, 47.5, 50, 47)]
REAL = [(59.3, 63, 63.5, 59), (63, 65, 65.6, 62.6), (65, 62.2, 65.3, 61.8), (62.2, 60.6, 62.6, 60.2),
        (60.6, 63.5, 64, 60.3), (63.5, 66, 66.5, 63), (66, 68.5, 69, 65.6), (68.5, 67.5, 69.2, 67),
        (67.5, 70.5, 71, 67.2)]
BASE_VOL = [60, 55, 58, 50, 45, 48, 42, 40, 44, 38, 36, 38, 34, 33, 30, 32, 30, 28]
TRAP_VOL = BASE_VOL + [35, 48, 55, 50, 42, 45, 40, 38, 40]
REAL_VOL = BASE_VOL + [125, 90, 50, 45, 70, 72, 65, 60, 62]
BO = len(BASE)
SLOPE = (HL[2][1] - HL[0][1]) / (HL[2][0] - HL[0][0])


def px(i):
    return CX0 + i * CSTEP


def py(p):
    return YB - (p - PY0) / (PY1 - PY0) * (YB - YT)


def sup(i):
    return HL[0][1] + (i - HL[0][0]) * SLOPE


def candle_svg(gid, i, o, c, hi, lo):
    col = G if c >= o else R
    x = px(i)
    top, bot = py(max(o, c)), py(min(o, c))
    return (f'<g id="{gid}" style="filter:drop-shadow(0 0 8px {col}88)">'
            f'<line x1="{x + CW / 2}" y1="{py(hi):.0f}" x2="{x + CW / 2}" y2="{py(lo):.0f}" stroke="{col}" stroke-width="4"/>'
            f'<rect x="{x}" y="{top:.0f}" width="{CW}" height="{max(bot - top, 5):.0f}" rx="4" fill="{col}"/></g>')


class Tri(Reel):
    def chart(self, k, data, vols, show_at, hide_at, build_n=0, build_dur=1.5):
        grid = "".join(f'<line x1="40" y1="{py(p):.0f}" x2="{W - 40}" y2="{py(p):.0f}" stroke="#ffffff0d" stroke-width="2"/>'
                       for p in range(44, 75, 5))
        cs = "".join(candle_svg(f"k{k}_{i}", i, *d) for i, d in enumerate(data))
        vb = "".join(f'<rect id="v{k}_{i}" x="{px(i) + 3}" y="{VY - v * 0.7:.0f}" width="{CW - 6}" height="{v * 0.7:.0f}" '
                     f'rx="3" fill="{G if data[i][1] >= data[i][0] else R}" opacity="0.45"/>' for i, v in enumerate(vols))
        lab = f'<text x="46" y="{VY + 34}" class="ll" fill="#ffffff55" style="font-size:24px">VOLUME</text>'
        self.el.append(f'<svg id="cv{k}" class="chart" width="{W}" height="1920" viewBox="0 0 {W} 1920">{grid}{lab}{vb}{cs}</svg>')
        self.js.append(f'tl.set("#cv{k}",{{opacity:0}},0);')
        self.js.append(f'tl.to("#cv{k}",{{opacity:1,duration:0.25}},{T(show_at)});')
        for i in range(len(data)):
            if i >= BO:
                self.js.append(f'tl.set(["#k{k}_{i}","#v{k}_{i}"],{{opacity:0}},0);')
            elif build_n:
                at = show_at + build_dur * i / BO
                self.js.append(f'tl.fromTo(["#k{k}_{i}","#v{k}_{i}"],{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},'
                               f'{{opacity:1,scaleY:1,duration:0.16,ease:"back.out(2)",immediateRender:false}},{T(at)});')
        self.js.append(f'tl.to("#cv{k}",{{opacity:0,duration:0.25}},{T(hide_at)});')
        self.js.append(f'tl.set("#cv{k}",{{visibility:"hidden"}},{T(hide_at + 0.26)});')

    def show(self, k, i, at, op=0.45, big=False):
        self.js.append(f'tl.fromTo("#k{k}_{i}",{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,'
                       f'duration:{0.35 if big else 0.16},ease:"back.out(2)",immediateRender:false}},{T(at)});')
        self.js.append(f'tl.fromTo("#v{k}_{i}",{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},{{opacity:{op},scaleY:1,'
                       f'duration:0.25,immediateRender:false}},{T(at)});')
        self.sfx.append((pop(0.05, 700 if big else 1100), at, 0.5 if big else 0.25))

    def lines(self, at, until):
        """Flat resistance + rising higher-low line + triangle glow, kept from c1 to the end of c4."""
        x0, xa = px(0), px(21) + CW
        ys0 = py(sup(0))
        tri = f'{x0},{py(RES):.0f} {xa},{py(RES):.0f} {x0},{ys0:.0f}'
        self.el.append(f'<svg id="tri" class="chart" width="{W}" height="1920" viewBox="0 0 {W} 1920">'
                       f'<polygon id="trf" points="{tri}" fill="{Y}" opacity="0"/>'
                       f'<line id="rl" x1="40" y1="{py(RES):.0f}" x2="{W - 40}" y2="{py(RES):.0f}" stroke="#e2e8f0" '
                       f'stroke-width="5" stroke-dasharray="16 12"/>'
                       f'<text id="rlt" x="46" y="{py(RES) - 22:.0f}" class="ll" fill="#e2e8f0">RESISTANCE</text>'
                       f'<line id="sl" x1="{x0}" y1="{ys0:.0f}" x2="{xa}" y2="{py(sup(21)):.0f}" stroke="{Y}" stroke-width="6" '
                       f'stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" '
                       f'style="filter:drop-shadow(0 0 10px {Y})"/></svg>')
        self.js.append('tl.set("#tri",{opacity:1},0);')
        self.js.append('tl.set(["#rl","#rlt"],{opacity:0},0);')
        self.js.append(f'tl.fromTo(["#rl","#rlt"],{{opacity:0,x:-80}},{{opacity:1,x:0,duration:0.4,ease:"expo.out",'
                       f'immediateRender:false}},{T(at)});')
        self.sfx.append((whoosh(0.4), at, 0.5))
        self.js.append(f'tl.to("#sl",{{strokeDashoffset:0,duration:0.6,ease:"power2.out"}},{T(at + 0.45)});')
        self.sfx.append((riser(0.6), at + 0.45, 0.3))
        self.js.append(f'tl.to("#trf",{{opacity:0.14,duration:0.4}},{T(at + 1.0)});')
        self.js.append(f'tl.to("#trf",{{opacity:0.05,duration:0.6,yoyo:true,repeat:3}},{T(at + 1.4)});')
        self.hide("#tri", until)

    # ---------------------------------------------------------------- chapters
    def c1(self):
        a, e = self.seg[0]
        self.chart(1, BASE, BASE_VOL, 0.1, self.seg[1][1] + 0.1, build_n=BO, build_dur=1.4)
        self.lines(1.5, self.seg[3][1] + 0.1)
        self.el.append(f'<div id="q1">?</div>')
        self.js.append(f'tl.fromTo("#q1",{{opacity:0,scale:0.2,rotation:-20}},{{opacity:1,scale:1,rotation:0,duration:0.45,'
                       f'ease:"back.out(3)",immediateRender:false}},{T(2.4)});')
        self.js.append(f'tl.to("#q1",{{scale:1.12,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{T(2.9)});')
        self.sfx.append((boom(), 2.4, 0.6))
        self.hide("#q1", e + 0.1)

    def c2(self):
        a, e = self.seg[1]
        d = e - a
        # resistance touches
        for j, i in enumerate(TOUCH):
            at = a + d * 0.08 + 0.2 * j
            cid = f"tc{j}"
            self.el.append(f'<svg id="{cid}" class="chart" width="{W}" height="1920" viewBox="0 0 {W} 1920">'
                           f'<circle cx="{px(i) + CW / 2}" cy="{py(RES):.0f}" r="30" fill="none" stroke="#fff" stroke-width="5"/></svg>')
            self.js.append(f'tl.set("#{cid}",{{opacity:0}},0);')
            self.js.append(f'tl.fromTo("#{cid}",{{opacity:0,scale:2,svgOrigin:"{px(i) + CW / 2} {py(RES):.0f}"}},{{opacity:1,scale:1,'
                           f'duration:0.3,ease:"back.out(2)",immediateRender:false}},{T(at)});')
            self.sfx.append((pop(0.05, 1200 + 100 * j), at, 0.3))
        self.tagbox("ft2", "FLAT TOP ×3", px(TOUCH[1]) - 40, py(RES) - 120, "#e2e8f0", a + d * 0.2, e)
        # higher lows
        for j, (i, p) in enumerate(HL):
            at = a + d * (0.36 + 0.07 * j)
            self.tagbox(f"hl{j}", f"HL{j + 1}", px(i) - 22, py(p) + 22, Y, at, e)
        self.tagbox("by2", "BUYERS ↑ दबाव", px(10), py(46.5), G, a + d * 0.72, e)
        self.sfx.append((ding(), a + d * 0.72, 0.4))
        self.hide("#tc0,#tc1,#tc2", e)

    def c3(self):
        a, e = self.seg[2]
        d = e - a
        data = BASE + TRAP
        self.chart(3, data, TRAP_VOL, a - 0.3, e + 0.1)
        bo = a + 0.35
        self.show(3, BO, bo, 0.45, big=True)
        self.tagbox("wk3", "सिर्फ़ विक ऊपर", px(BO) - 330, py(63.5) - 20, O, bo + 0.3, e)
        self.tagbox("bm3", "✕ BIGGEST MISTAKE: तुरंत BUY", 60, 450, R, a + d * 0.2, e)
        self.sfx.append((boom(), a + d * 0.2, 0.4))
        self.tagbox("lv3", "VOLUME कम ⚠", px(BO) - 120, VY - 130, O, a + d * 0.5, a + d * 0.84)
        back = a + d * 0.64
        self.show(3, BO + 1, back, 0.45, big=True)
        self.stamp("st3", "TRAP", back + 0.15, back + 1.4, col=O, top=640)
        for j, i in enumerate(range(BO + 2, len(data))):
            self.show(3, i, back + 0.5 + 0.2 * j)
        self.tagbox("bd3", "↓ ट्रेंडलाइन टूटी", px(22) - 60, py(45.3), R, a + d * 0.86, e)

    def c4(self):
        a, e = self.seg[3]
        d = e - a
        data = BASE + REAL
        self.chart(4, data, REAL_VOL, a - 0.3, e + 0.1)
        steps = [("CLOSE", 0.18), ("VOLUME", 0.40), ("RETEST", 0.58)]
        self.el.append('<div id="steps">' + "".join(
            f'<div id="sp{j}" class="sp"><b id="sk{j}">{j + 1}</b>{s}</div>' for j, (s, _) in enumerate(steps)) + "</div>")
        self.js.append(f'tl.fromTo("#steps",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:0.3,immediateRender:false}},{T(a - 0.1)});')
        for j, (s, f) in enumerate(steps):
            at = a + d * f
            self.js.append(f'tl.to("#sp{j}",{{background:"#22e58b22",borderColor:"{G}",color:"#ffffff",duration:0.2}},{T(at)});')
            self.js.append(f'tl.set("#sk{j}",{{innerHTML:"✓"}},{T(at)});')
            self.js.append(f'tl.fromTo("#sk{j}",{{scale:0.3}},{{scale:1,duration:0.3,ease:"back.out(3)",immediateRender:false}},{T(at)});')
            self.sfx.append((ding(), at, 0.35))
        bo = a + d * 0.12
        self.show(4, BO, bo, 0.9, big=True)
        self.tagbox("cl4", "✓ CLOSE ऊपर", px(BO) - 330, py(65), G, a + d * 0.18, e)
        self.tagbox("vl4", "✓ VOLUME ↑", px(BO) - 300, VY - 150, G, a + d * 0.40, e)
        for j, i in enumerate(range(BO + 1, BO + 4)):
            self.show(4, i, a + d * 0.44 + 0.22 * j)
        rt = a + d * 0.58
        cx, cy = px(BO + 3) + CW / 2, py(60.4)
        self.el.append(f'<svg id="rr4" class="chart" width="{W}" height="1920" viewBox="0 0 {W} 1920">'
                       f'<circle cx="{cx}" cy="{cy:.0f}" r="46" fill="none" stroke="{G}" stroke-width="7" '
                       f'style="filter:drop-shadow(0 0 12px {G})"/></svg>')
        self.js.append('tl.set("#rr4",{opacity:0},0);')
        self.js.append(f'tl.fromTo("#rr4",{{opacity:0,scale:2,svgOrigin:"{cx} {cy:.0f}"}},{{opacity:1,scale:1,'
                       f'duration:0.35,ease:"back.out(2)",immediateRender:false}},{T(rt)});')
        self.tagbox("rt4", "✓ RETEST HOLD", px(BO + 3) - 60, py(RES) + 70, G, rt + 0.15, e)
        for j, i in enumerate(range(BO + 4, len(data))):
            self.show(4, i, rt + 0.4 + 0.2 * j)
        sl = a + d * 0.78
        self.hline("sl4", 4, SL_PRICE, R, "", sl, x1=40, x2=W - 40)
        self.tagbox("slt4", "SL: आख़िरी HL के नीचे", px(BO) - 20, py(SL_PRICE) + 16, R, sl + 0.1, e + 0.1)
        self.hide("#steps,#rr4,#sl4", e + 0.1)

    def hline(self, hid, k, price, col, label, at, dash="14 10", x1=40, x2=W - 40, w=4):
        y = py(price)
        self.el.append(f'<svg id="{hid}" class="chart" width="{W}" height="1920" viewBox="0 0 {W} 1920">'
                       f'<line x1="{x1}" y1="{y:.0f}" x2="{x2}" y2="{y:.0f}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"/>'
                       f'<text x="{x1 + 6}" y="{y + 40:.0f}" class="ll" fill="{col}">{esc(label)}</text></svg>')
        self.js.append(f'tl.set("#{hid}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("#{hid}",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.35,ease:"expo.out",immediateRender:false}},'
                       f'{T(at)});')

    def c5(self):
        a, e = self.seg[4]
        d = e - a
        self.el.append(f'<div id="end5"><div class="logo">CP</div><div class="bn">TRADE WITH<br>CAPTAIN PRAVIN</div>'
                       f'<div class="ck" style="letter-spacing:0;font:900 44px HindiUI">ये पैटर्न देखा है? कमेंट करो 👇</div>'
                       f'<div class="cbox" style="text-align:center;font-family:HindiUI">'
                       f'<span style="color:{G}">हाँ</span> / <span style="color:{R}">ना</span></div>'
                       f'<div class="row5"><div id="sv5">📌 SAVE</div><div id="fol">+ FOLLOW</div></div></div>')
        self.js.append(f'tl.fromTo("#end5",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.5,ease:"expo.out",'
                       f'immediateRender:false}},{T(a - 0.1)});')
        sa = a + d * 0.4
        self.js.append(f'tl.fromTo("#sv5",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(3)",'
                       f'immediateRender:false}},{T(sa)});')
        self.js.append(f'tl.fromTo("#fol",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(3)",'
                       f'immediateRender:false}},{T(sa + 0.5)});')
        self.js.append(f'tl.to("#fol",{{scale:1.08,duration:0.35,yoyo:true,repeat:{int((e - sa) / 0.7) + 1},ease:"sine.inOut"}},'
                       f'{T(sa + 0.9)});')
        self.sfx.append((ding(), sa, 0.5))
        self.sfx.append((pop(0.06, 1500), sa + 0.5, 0.5))


EXTRA = f"""
.tt .tk.g{{color:{G};text-shadow:0 0 26px {G}88}}
.tt .tk.y{{color:{Y};text-shadow:0 0 26px {Y}88}}
#q1{{position:absolute;left:{px(19)}px;top:{py(RES) - 330:.0f}px;font:900 240px/1 'Poppins';color:{Y};
 text-shadow:0 0 50px {Y};opacity:0}}
#steps{{top:380px}}
.row5{{display:flex;gap:30px;justify-content:center;margin-top:60px}}
#sv5{{padding:20px 50px;border-radius:24px;background:#ffffff;color:#0b0b0b;font:900 56px 'Poppins';opacity:0}}
.row5 #fol{{margin-top:0}}
#bg{{background:radial-gradient(circle at 50% 45%,#111 0%,#060606 55%,#000 100%) !important}}
#grid{{opacity:.5}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    D.CSS += EXTRA
    D.KEYS.extend(["ब्रेकआउट", "ट्रायंगल", "रेज़िस्टेंस", "हायर", "वॉल्यूम", "रीटेस्ट", "गलती:", "ट्रेंडलाइन", "सेव"])
    r = Tri(folder, s)
    r.chrome()
    r.el = [x.replace('<span class="tk">Real</span>', '<span class="tk g">Real</span>')
             .replace('<span class="tk">Ascending</span>', '<span class="tk y">Ascending</span>')
             .replace('<span class="tk">पक्का?</span>', '<span class="tk y">पक्का?</span>') for x in r.el]
    r.c1(); r.c2(); r.c3(); r.c4(); r.c5()
    r.captions()
    r.write(D.music(folder))


if __name__ == "__main__":
    main()
