"""Dark 9:16 hook reel: "FOMO: candle chhoot gayi? Ye galti mat karo". Breakout candle -> FOMO buy at the top ->
pullback -> long-position boxes: FOMO R:R 1:0.5 vs retest entry R:R 1:3. Built on hf_reel_dark.Reel.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_fomo.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4

Math: SL 53.6 (below breakout level 54 and the retest low 54.3), TP 63.2.
FOMO entry 60: risk 6.4, reward 3.2 = 1:0.5.  Retest entry 56: risk 2.4, reward 7.2 = 1:3.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import Reel, G, R, Y, W, T, esc, pop, ding, boom, whoosh, riser  # noqa: E402

CS = [(51, 52.5, 53, 50.6), (52.5, 51.2, 53.2, 50.8), (51.2, 53.4, 53.8, 51), (53.4, 52, 54, 51.6), (52, 50.4, 52.4, 50),
      (50.4, 51.8, 52.2, 49.8), (51.8, 53.6, 54, 51.5), (53.6, 52.4, 54.1, 52), (52.4, 51, 52.8, 50.6), (51, 52.6, 53, 50.8),
      (52.6, 53.8, 54, 52.3), (53.8, 53.2, 54.2, 52.8), (53.2, 59.6, 60.2, 53), (59.6, 60.4, 61, 59.2), (60.4, 58.6, 60.8, 58.2),
      (58.6, 56.8, 59, 56.4), (56.8, 55.4, 57.2, 55), (55.4, 56, 56.2, 54.3), (56, 58, 58.4, 55.8), (58, 59.6, 60, 57.6),
      (59.6, 61.2, 61.6, 59.2), (61.2, 60.6, 61.8, 60.2), (60.6, 62.6, 63, 60.4), (62.6, 64, 64.4, 62.2)]
N = len(CS)
BIG, FOMO_I, RETEST = 12, 13, 17
LEVEL, SL, TP = 54.0, 53.6, 63.2
FOMO_E, GOOD_E = 60.0, 56.0
P0, P1, YT, YB = 48, 66, 470, 1330
CX0, CSTEP, CW = 70, 40, 28


def px(i):
    return CX0 + i * CSTEP


def py(p):
    return YB - (p - P0) / (P1 - P0) * (YB - YT)


def rr(e):
    return (TP - e) / (e - SL)


class Fomo(Reel):
    def svg(self, sid, body):
        self.el.append(f'<svg id="{sid}" class="chart" width="{W}" height="1920" viewBox="0 0 {W} 1920">{body}</svg>')

    def chart(self, k, show_at, hide_at, upto, build=True):
        grid = "".join(f'<line x1="40" y1="{py(p):.0f}" x2="{W - 40}" y2="{py(p):.0f}" stroke="#ffffff0d" stroke-width="2"/>'
                       for p in range(49, 66, 3))
        cs = ""
        for i, (o, c, hi, lo) in enumerate(CS):
            col = G if c >= o else R
            x = px(i)
            top, bot = py(max(o, c)), py(min(o, c))
            cs += (f'<g id="k{k}_{i}" style="filter:drop-shadow(0 0 {14 if i == BIG else 6}px {col}{"" if i == BIG else "88"})">'
                   f'<line x1="{x + CW / 2}" y1="{py(hi):.0f}" x2="{x + CW / 2}" y2="{py(lo):.0f}" stroke="{col}" stroke-width="4"/>'
                   f'<rect x="{x}" y="{top:.0f}" width="{CW}" height="{max(bot - top, 5):.0f}" rx="4" fill="{col}"/></g>')
        self.svg(f"cv{k}", grid + cs)
        self.js.append(f'tl.set("#cv{k}",{{opacity:0}},0);')
        self.js.append(f'tl.to("#cv{k}",{{opacity:1,duration:0.25}},{T(show_at)});')
        for i in range(N):
            if i >= upto:
                self.js.append(f'tl.set("#k{k}_{i}",{{opacity:0}},0);')
            elif build:
                self.js.append(f'tl.set("#k{k}_{i}",{{opacity:0}},0);')
                self.js.append(f'tl.fromTo("#k{k}_{i}",{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,'
                               f'duration:0.16,ease:"back.out(2)",immediateRender:false}},{T(show_at + 0.9 * i / upto)});')
        self.js.append(f'tl.to("#cv{k}",{{opacity:0,duration:0.25}},{T(hide_at)});')
        self.js.append(f'tl.set("#cv{k}",{{visibility:"hidden"}},{T(hide_at + 0.26)});')

    def show(self, k, i, at, big=False):
        self.js.append(f'tl.fromTo("#k{k}_{i}",{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,'
                       f'duration:{0.4 if big else 0.16},ease:"{"elastic.out(1,0.5)" if big else "back.out(2)"}",'
                       f'immediateRender:false}},{T(at)});')
        self.sfx.append((pop(0.05, 600 if big else 1100), at, 0.6 if big else 0.25))

    def level(self, lid, at, until):
        y = py(LEVEL)
        self.svg(lid, f'<line x1="40" y1="{y:.0f}" x2="{W - 40}" y2="{y:.0f}" stroke="#e2e8f0" stroke-width="4" stroke-dasharray="16 10"/>'
                      f'<text x="46" y="{y - 14:.0f}" class="ll" fill="#e2e8f0" style="font-size:26px">BREAKOUT LEVEL</text>')
        self.js.append(f'tl.set("#{lid}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("#{lid}",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.35,ease:"expo.out",immediateRender:false}},{T(at)});')
        self.hide(f"#{lid}", until)

    def pos(self, pid, i0, entry, at, until, good):
        x0, x1 = px(i0), px(N - 1) + CW + 10
        yt, ye, ys = py(TP), py(entry), py(SL)
        r = rr(entry)
        rtxt = f"1 : {r:g}"
        col = G if good else R
        self.svg(pid, f'<g id="{pid}g"><rect x="{x0}" y="{yt:.0f}" width="{x1 - x0}" height="{ye - yt:.0f}" fill="{G}" opacity="0.28" '
                      f'stroke="{G}" stroke-width="3"/>'
                      f'<rect x="{x0}" y="{ye:.0f}" width="{x1 - x0}" height="{ys - ye:.0f}" fill="{R}" opacity="0.28" stroke="{R}" stroke-width="3"/>'
                      f'<line x1="{x0}" y1="{ye:.0f}" x2="{x1}" y2="{ye:.0f}" stroke="#fff" stroke-width="4"/>'
                      f'<text x="{x1 - 12}" y="{yt + 38:.0f}" text-anchor="end" class="ll" fill="{G}" style="font-size:28px">TARGET</text>'
                      f'<text x="{x1 - 12}" y="{ys + 34:.0f}" text-anchor="end" class="ll" fill="{R}" style="font-size:28px">STOP LOSS</text>'
                      f'<text x="{x0 + 10}" y="{ye - 12:.0f}" class="ll" fill="#fff" style="font-size:26px">ENTRY</text></g>')
        self.js.append(f'tl.set("#{pid}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("#{pid}",{{opacity:0,scaleY:0.2,svgOrigin:"{x0} {ye:.0f}"}},{{opacity:1,scaleY:1,duration:0.5,'
                       f'ease:"back.out(1.6)",immediateRender:false}},{T(at)});')
        self.sfx.append((riser(0.5), at, 0.35))
        self.hide(f"#{pid}", until)
        self.el.append(f'<div id="{pid}rr" class="rr" style="color:{col};border-color:{col};box-shadow:0 0 50px {col}77">'
                       f'<i>RISK : REWARD</i>{rtxt}</div>')
        self.js.append(f'tl.fromTo("#{pid}rr",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:0.3,ease:"power4.out",'
                       f'immediateRender:false}},{T(at + 0.8)});')
        self.sfx.append((boom() if not good else ding(), at + 0.8, 0.5))
        self.hide(f"#{pid}rr", until)

    # ---------------------------------------------------------------- chapters
    def c1(self):
        a, e = self.seg[0]
        d = e - a
        out = self.seg[1][0] - 0.25
        self.chart(1, 0.1, out, BIG)
        self.level("lv1", 0.9, out)
        ba = a + d * 0.12
        self.show(1, BIG, ba, big=True)
        self.sfx.append((riser(0.4), ba - 0.4, 0.4))
        self.tagbox("bg1", "BIG GREEN 🚀", px(BIG) - 330, py(59), G, ba + 0.3, out)
        fa = a + d * 0.3
        self.show(1, FOMO_I, fa)
        self.tagbox("by1", "BUY यहाँ 😬", px(FOMO_I) - 40, py(61) - 70, Y, fa + 0.1, out)
        dn = a + d * 0.5
        for j, i in enumerate(range(FOMO_I + 1, RETEST + 1)):
            self.show(1, i, dn + 0.18 * j)
        self.stamp("st1", "FOMO", a + d * 0.78, out - 0.05, col=R, top=1000)

    def c2(self):
        a, e = self.seg[1]
        d = e - a
        out = self.seg[2][0] - 0.25
        self.chart(2, a - 0.2, out, RETEST + 1, build=False)
        self.pos("p2", FOMO_I, FOMO_E, a + d * 0.1, out, good=False)
        self.tagbox("rk2", "RISK बड़ा", px(2), py(57), R, a + d * 0.45, out)
        self.tagbox("rw2", "REWARD छोटा", px(2), py(62.2), G, a + d * 0.6, out)

    def c3(self):
        a, e = self.seg[2]
        d = e - a
        end = self.seg[3][1] + 0.15
        self.chart(3, a - 0.2, end, RETEST - 1, build=False)
        self.level("lv3", a, self.seg[3][0])
        self.tagbox("w3", "⏳ WAIT", px(RETEST) - 40, py(60.5), Y, a + d * 0.15, self.seg[3][0] - 0.2)
        ra = a + d * 0.45
        self.show(3, RETEST - 1, ra - 0.25)
        self.show(3, RETEST, ra, big=True)
        cx, cy = px(RETEST) + CW / 2, py(CS[RETEST][3])
        self.svg("rg3", f'<circle cx="{cx:.0f}" cy="{cy - 30:.0f}" r="56" fill="none" stroke="{G}" stroke-width="6" '
                        f'style="filter:drop-shadow(0 0 12px {G})"/>')
        self.js.append('tl.set("#rg3",{opacity:0},0);')
        self.js.append(f'tl.fromTo("#rg3",{{opacity:0,scale:2,svgOrigin:"{cx:.0f} {cy - 30:.0f}"}},{{opacity:1,scale:1,duration:0.35,'
                       f'ease:"back.out(2)",immediateRender:false}},{T(ra + 0.25)});')
        self.hide("#rg3", self.seg[3][0] - 0.2)
        self.tagbox("cf3", "✓ RETEST + CONFIRMATION", px(4), py(51.2), G, ra + 0.35, self.seg[3][0] - 0.2)
        self.sfx.append((ding(), ra + 0.35, 0.45))
        self.c3_chart_end = end

    def c4(self):
        a, e = self.seg[3]
        d = e - a
        end = e + 0.15
        self.pos("p4", RETEST, GOOD_E, a + d * 0.05, end, good=True)
        for j, i in enumerate(range(RETEST + 1, N)):
            self.show(3, i, a + d * 0.3 + 0.16 * j)
        self.el.append(f'<div id="sk4">पुलबैक नहीं आया? <b>SKIP</b></div>')
        sa = a + d * 0.55
        self.js.append(f'tl.fromTo("#sk4",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(2.5)",'
                       f'immediateRender:false}},{T(sa)});')
        self.sfx.append((pop(0.08, 500), sa, 0.5))
        self.hide("#sk4", end)

    def c5(self):
        a, e = self.seg[4]
        d = e - a
        self.el.append(f'<div id="end5"><div class="logo">CP</div><div class="bn">TRADE WITH<br>CAPTAIN PRAVIN</div>'
                       f'<div class="ck" style="letter-spacing:0;font:900 44px HindiUI">कभी कैंडल के पीछे भागे हो? 👇</div>'
                       f'<div class="cbox"><i></i><span id="typ"></span><u id="cur">|</u></div>'
                       f'<div class="row5"><div id="sv5">📌 SAVE</div><div id="fol">+ FOLLOW</div></div></div>')
        self.js.append(f'tl.fromTo("#end5",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.5,ease:"expo.out",'
                       f'immediateRender:false}},{T(a - 0.1)});')
        ta = a + d * 0.12
        for j, ch in enumerate(["हाँ", "हाँ 😅"]):
            self.js.append(f'tl.set("#typ",{{innerHTML:"{ch}"}},{T(ta + 0.3 * j)});')
            self.sfx.append((pop(0.03, 2200), ta + 0.3 * j, 0.3))
        self.js.append(f'tl.fromTo("#cur",{{opacity:1}},{{opacity:0,duration:0.3,yoyo:true,repeat:{int(d / 0.6) + 2},ease:"none",'
                       f'immediateRender:false}},{T(a)});')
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
#bg{{background:radial-gradient(circle at 50% 45%,#1a0a0e 0%,#080506 55%,#000 100%) !important}}
#grid{{opacity:.5}}
.rr{{position:absolute;left:0;right:0;margin:0 auto;width:560px;top:380px;padding:10px 0 16px;border-radius:28px;border:5px solid;
 background:#0b0b0bee;text-align:center;font:900 96px/1.05 'Poppins';opacity:0}}
.rr i{{display:block;font:800 28px 'Poppins';font-style:normal;letter-spacing:.25em;color:#ffffffaa;margin-top:6px}}
#sk4{{position:absolute;left:90px;right:90px;top:1150px;padding:22px 20px;border-radius:30px;background:#0e0e0e;border:4px solid {Y};
 text-align:center;font:900 60px 'HindiUI','Poppins';color:#fff;box-shadow:0 0 40px {Y}55;opacity:0}}
#sk4 b{{color:{Y}}}
.row5{{display:flex;gap:30px;justify-content:center;margin-top:60px}}
#sv5{{padding:20px 50px;border-radius:24px;background:#ffffff;color:#0b0b0b;font:900 56px 'Poppins';opacity:0}}
.row5 #fol{{margin-top:0}}
.cbox{{text-align:center !important;font-family:'HindiUI','Poppins' !important}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    print("R:R fomo", rr(FOMO_E), "retest", rr(GOOD_E))
    D.CSS += EXTRA
    D.KEYS.extend(["फ़ोमो", "कैंडल", "रिस्क", "रिवॉर्ड", "टारगेट", "पुलबैक", "ब्रेकआउट", "कन्फ़र्मेशन", "इंतज़ार", "सेव"])
    r = Fomo(folder, s)
    r.chrome()
    r.el = [x.replace('<div class="live"><i></i>LIVE · 15m · EXAMPLE CHART</div>',
                      '<div class="live" style="color:#ffffff88">EXAMPLE CHART · NOT LIVE</div>')
             .replace('<span class="tk">Pullback</span>', '<span class="tk g">Pullback</span>')
             .replace('<span class="tk">R:R</span>', '<span class="tk g">R:R</span>')
             .replace('<span class="tk">छूट</span>', '<span class="tk y">छूट</span>')
             .replace('<span class="tk">गई?</span>', '<span class="tk y">गई?</span>') for x in r.el]
    r.c1(); r.c2(); r.c3(); r.c4(); r.c5()
    r.captions()
    r.write(D.music(folder))


if __name__ == "__main__":
    main()
