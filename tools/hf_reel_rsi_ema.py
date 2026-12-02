"""Dark 9:16 hook reel: "Gold ke liye best indicator? RSI vs EMA". Cluttered chart -> clean EMA 50 -> RSI 14 panel ->
combo (trend + timing + stop loss). Illustrative series with real EMA/RSI math (rsi_ema_data.py). Built on hf_reel_dark.Reel.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_rsi_ema.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import Reel, G, R, Y, W, T, esc, pop, ding, boom, whoosh, riser  # noqa: E402
from rsi_ema_data import build, ema  # noqa: E402

O, B = "#ff8a3d", "#38bdf8"
CS, EMA50, RSI = build()
N = len(CS)
P0, P1, YT, YB = 4145, 4320, 470, 1030
RT, RB = 1110, 1380
CX0, CSTEP, CW = 50, 33, 22
SWING = min(range(N), key=lambda i: CS[i][3])


def px(i):
    return CX0 + i * CSTEP


def py(p):
    return YB - (p - P0) / (P1 - P0) * (YB - YT)


def ry(v):
    return RB - v / 100 * (RB - RT)


def poly(vals, f):
    return " ".join(f"{px(i) + CW / 2:.0f},{f(v):.0f}" for i, v in enumerate(vals) if v is not None)


class RE(Reel):
    def svg(self, sid, body):
        self.el.append(f'<svg id="{sid}" class="chart" width="{W}" height="1920" viewBox="0 0 {W} 1920">{body}</svg>')

    def draw(self, sel, at, dur=0.6):
        self.js.append(f'tl.fromTo("{sel}",{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:{dur},ease:"power2.out",'
                       f'immediateRender:false}},{T(at)});')

    def fade_in(self, sel, at, dur=0.3):
        self.js.append(f'tl.set("{sel}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:{dur},immediateRender:false}},{T(at)});')

    def ring(self, rid, cx, cy, r, col, at, until):
        self.svg(rid, f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="none" stroke="{col}" stroke-width="6" '
                      f'style="filter:drop-shadow(0 0 12px {col})"/>')
        self.js.append(f'tl.set("#{rid}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("#{rid}",{{opacity:0,scale:2,svgOrigin:"{cx:.0f} {cy:.0f}"}},{{opacity:1,scale:1,duration:0.35,'
                       f'ease:"back.out(2)",immediateRender:false}},{T(at)});')
        self.sfx.append((pop(0.05, 1200), at, 0.35))
        self.hide(f"#{rid}", until)

    def base(self):
        end = self.seg[3][1] + 0.15
        grid = "".join(f'<line x1="40" y1="{py(p):.0f}" x2="{W - 40}" y2="{py(p):.0f}" stroke="#ffffff0d" stroke-width="2"/>'
                       for p in range(4150, 4321, 25))
        cs = ""
        for i, (o, c, hi, lo) in enumerate(CS):
            col = G if c >= o else R
            x = px(i)
            top, bot = py(max(o, c)), py(min(o, c))
            cs += (f'<g id="k{i}" style="filter:drop-shadow(0 0 6px {col}88)"><line x1="{x + CW / 2}" y1="{py(hi):.0f}" '
                   f'x2="{x + CW / 2}" y2="{py(lo):.0f}" stroke="{col}" stroke-width="3"/><rect x="{x}" y="{top:.0f}" width="{CW}" '
                   f'height="{max(bot - top, 4):.0f}" rx="3" fill="{col}"/></g>')
        self.svg("pc", grid + cs)
        self.js.append('tl.set("#pc",{opacity:1},0);')
        for i in range(N):
            self.js.append(f'tl.fromTo("#k{i}",{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,'
                           f'duration:0.16,ease:"back.out(2)",immediateRender:false}},{T(0.1 + 1.2 * i / N)});')
            self.js.append(f'tl.set("#k{i}",{{opacity:0}},0);')
        self.hide("#pc", end)
        return end

    # ---------------------------------------------------------------- chapters
    def c1(self, end):
        a, e = self.seg[0]
        d = e - a
        closes = [c[1] for c in CS]
        cols = ["#a78bfa", "#f472b6", B, O, "#facc15", "#94a3b8", "#34d399"]
        lines = [ema(closes, 3), ema(closes, 6), [v + 28 for v in ema(closes, 8)], [v - 28 for v in ema(closes, 8)],
                 ema(closes, 12), [v + 12 for v in ema(closes, 20)], [v - 14 for v in ema(closes, 4)]]
        body = "".join(f'<polyline class="cl" points="{poly(l, py)}" fill="none" stroke="{cols[j]}" stroke-width="4" '
                       f'pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" opacity="0.9"/>' for j, l in enumerate(lines))
        osc = [50 + 35 * ((i * 7) % 11 - 5) / 5 for i in range(N)]
        osc2 = [50 + 30 * ((i * 5) % 7 - 3) / 3 for i in range(N)]
        body += (f'<rect x="40" y="{RT}" width="{W - 80}" height="{RB - RT}" rx="14" fill="#ffffff08"/>'
                 f'<polyline class="cl" points="{poly(osc, ry)}" fill="none" stroke="#f472b6" stroke-width="4" pathLength="100" '
                 f'stroke-dasharray="100" stroke-dashoffset="100"/>'
                 f'<polyline class="cl" points="{poly(osc2, ry)}" fill="none" stroke="{B}" stroke-width="4" pathLength="100" '
                 f'stroke-dasharray="100" stroke-dashoffset="100"/>')
        self.svg("clut", body)
        self.js.append('tl.set("#clut",{opacity:1},0);')
        self.js.append(f'tl.to("#clut .cl",{{strokeDashoffset:0,duration:0.5,stagger:0.12,ease:"power2.out"}},{T(0.5)});')
        self.sfx.append((riser(1.0), 0.5, 0.35))
        self.tagbox("n1", "10 INDICATORS 😵", 300, 1000, O, 1.4, a + d * 0.62)
        mk = a + d * 0.42
        self.tagbox("bm1", "✕ BIGGEST MISTAKE", 60, 400, R, mk, a + d * 0.66)
        self.sfx.append((boom(), mk, 0.5))
        self.js.append(f'tl.fromTo("#stage",{{x:0}},{{x:14,duration:0.04,yoyo:true,repeat:7,ease:"none",immediateRender:false}},{T(mk)});')
        cl = a + d * 0.66
        self.js.append(f'tl.to("#clut",{{opacity:0,duration:0.35}},{T(cl)});')
        self.sfx.append((whoosh(0.4), cl, 0.55))
        self.el.append(f'<div id="vs1"><span class="e">EMA</span><i>या</i><span class="r">RSI</span><b>?</b></div>')
        va = a + d * 0.78
        self.js.append(f'tl.fromTo("#vs1",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(3)",'
                       f'immediateRender:false}},{T(va)});')
        self.sfx.append((ding(), va, 0.45))
        self.hide("#vs1", self.seg[1][0] - 0.2)

    def c2(self, end):
        a, e = self.seg[1]
        d = e - a
        t2 = self.seg[2][0] - 0.2
        self.svg("ema", f'<polyline id="eml" points="{poly(EMA50, py)}" fill="none" stroke="{Y}" stroke-width="7" '
                        f'stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" '
                        f'style="filter:drop-shadow(0 0 10px {Y})"/>'
                        f'<text x="{W - 210}" y="{py(EMA50[-1]) + 46:.0f}" class="ll" fill="{Y}">EMA 50</text>')
        self.fade_in("#ema", a - 0.1)
        self.draw("#eml", a + 0.05, 0.8)
        self.sfx.append((riser(0.8), a + 0.05, 0.3))
        self.tagbox("dn2", "नीचे = DOWNTREND", px(3), py(CS[SWING][3]) + 18, R, a + d * 0.3, t2)
        cross = next(i for i in range(5, N) if CS[i][1] > EMA50[i])
        self.ring("rc2", px(cross) + CW / 2, py(EMA50[cross]), 40, Y, a + d * 0.6, t2)
        self.tagbox("up2", "ऊपर = UPTREND", px(13), py(4300), G, a + d * 0.68, t2)
        self.sfx.append((ding(), a + d * 0.68, 0.4))
        self.hide("#ema", end)

    def c3(self, end):
        a, e = self.seg[2]
        d = e - a
        end = self.seg[3][0] - 0.2
        band = (f'<rect x="40" y="{RT}" width="{W - 80}" height="{RB - RT}" rx="14" fill="#ffffff08"/>'
                f'<rect x="40" y="{ry(100):.0f}" width="{W - 80}" height="{ry(70) - ry(100):.0f}" fill="{O}" opacity="0.10"/>'
                f'<rect x="40" y="{ry(30):.0f}" width="{W - 80}" height="{ry(0) - ry(30):.0f}" fill="{B}" opacity="0.10"/>'
                f'<line x1="40" y1="{ry(70):.0f}" x2="{W - 40}" y2="{ry(70):.0f}" stroke="{O}" stroke-width="3" stroke-dasharray="12 8"/>'
                f'<line x1="40" y1="{ry(30):.0f}" x2="{W - 40}" y2="{ry(30):.0f}" stroke="{B}" stroke-width="3" stroke-dasharray="12 8"/>'
                f'<text x="{W - 100}" y="{ry(70) - 10:.0f}" class="ll" fill="{O}">70</text>'
                f'<text x="{W - 100}" y="{ry(30) + 36:.0f}" class="ll" fill="{B}">30</text>'
                f'<text x="52" y="{RT + 36}" class="ll" fill="#ffffff88" style="font-size:24px">RSI 14</text>')
        self.svg("rsi", band + f'<polyline id="rsl" points="{poly(RSI, ry)}" fill="none" stroke="#e2e8f0" stroke-width="5" '
                              f'pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>')
        self.fade_in("#rsi", a - 0.15)
        self.js.append(f'tl.set("#rsi",{{opacity:1}},{T(end + 0.25)});')
        self.draw("#rsl", a + 0.1, 0.9)
        self.sfx.append((whoosh(0.4), a - 0.1, 0.5))
        lo = min(range(N), key=lambda i: RSI[i])
        hi = next(i for i in range(lo, N) if RSI[i] > 70)
        self.ring("ro3", px(lo) + CW / 2, ry(RSI[lo]), 36, B, a + d * 0.28, end)
        self.tagbox("os3", "30 के नीचे = OVERSOLD", px(lo) - 120, RT - 70, B, a + d * 0.3, a + d * 0.6)
        self.ring("rb3", px(hi + 2) + CW / 2, ry(RSI[hi + 2]), 36, O, a + d * 0.55, end)
        self.tagbox("ob3", "70 के ऊपर = OVERBOUGHT", px(hi) - 330, RT - 70, O, a + d * 0.58, end)
        wa = a + d * 0.74
        self.tagbox("pu3", "फिर भी प्राइस ऊपर गया", px(N - 1) - 470, py(4318), G, wa, end)
        self.tagbox("wn3", "⚠ सिर्फ़ RSI देखकर ट्रेड नहीं", 60, 400, R, wa, end)
        self.sfx.append((boom(), wa, 0.4))
        return "#rsi"

    def c4(self, end):
        a, e = self.seg[3]
        d = e - a
        self.js.append(f'tl.to("#ema",{{opacity:1,duration:0.2}},{T(a - 0.2)});')
        steps = [("EMA: TREND", 0.05), ("RSI: TIMING", 0.30), ("STOP LOSS", 0.52)]
        self.el.append('<div id="steps">' + "".join(
            f'<div id="sp{j}" class="sp"><b id="sk{j}">{j + 1}</b>{s}</div>' for j, (s, _) in enumerate(steps)) + "</div>")
        self.js.append(f'tl.fromTo("#steps",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:0.3,immediateRender:false}},{T(a - 0.2)});')
        for j, (s, f) in enumerate(steps):
            at = a + d * f
            self.js.append(f'tl.to("#sp{j}",{{background:"#22e58b22",borderColor:"{G}",color:"#ffffff",duration:0.2}},{T(at)});')
            self.js.append(f'tl.set("#sk{j}",{{innerHTML:"✓"}},{T(at)});')
            self.js.append(f'tl.fromTo("#sk{j}",{{scale:0.3}},{{scale:1,duration:0.3,ease:"back.out(3)",immediateRender:false}},{T(at)});')
            self.sfx.append((ding(), at, 0.35))
        sa = a + d * 0.52
        y = py(CS[SWING][3] - 4)
        self.svg("sl4", f'<line x1="40" y1="{y:.0f}" x2="{W - 40}" y2="{y:.0f}" stroke="{R}" stroke-width="5" stroke-dasharray="14 10"/>'
                        f'<text x="{W - 330}" y="{y + 40:.0f}" class="ll" fill="{R}">STOP LOSS</text>')
        self.js.append('tl.set("#sl4",{opacity:0},0);')
        self.js.append(f'tl.fromTo("#sl4",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.35,ease:"expo.out",immediateRender:false}},{T(sa)});')
        self.el.append(f'<div id="no4">कोई इंडिकेटर <span>100%</span> सही नहीं</div>')
        na = a + d * 0.72
        self.js.append(f'tl.fromTo("#no4",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(2.5)",'
                       f'immediateRender:false}},{T(na)});')
        self.sfx.append((pop(0.08, 500), na, 0.5))
        self.hide("#steps,#sl4,#no4", end)

    def c5(self):
        a, e = self.seg[4]
        d = e - a
        self.el.append(f'<div id="end5"><div class="logo">CP</div><div class="bn">TRADE WITH<br>CAPTAIN PRAVIN</div>'
                       f'<div class="ck" style="letter-spacing:0;font:900 44px HindiUI">आप कौनसा इंडिकेटर यूज़ करते हो? 👇</div>'
                       f'<div class="cbox"><i></i><span id="typ"></span><u id="cur">|</u></div>'
                       f'<div class="row5"><div id="sv5">📌 SAVE</div><div id="fol">+ FOLLOW</div></div></div>')
        self.js.append(f'tl.fromTo("#end5",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.5,ease:"expo.out",'
                       f'immediateRender:false}},{T(a - 0.1)});')
        ta = a + d * 0.12
        for j, ch in enumerate(["E", "EM", "EMA", "EMA +", "EMA + R", "EMA + RS", "EMA + RSI"]):
            self.js.append(f'tl.set("#typ",{{innerHTML:"{ch}"}},{T(ta + 0.12 * j)});')
            self.sfx.append((pop(0.03, 2200), ta + 0.12 * j, 0.3))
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
#bg{{background:radial-gradient(circle at 50% 45%,#16120a 0%,#070604 55%,#000 100%) !important}}
#grid{{opacity:.5}}
#vs1{{position:absolute;left:0;right:0;top:660px;text-align:center;opacity:0;font:900 120px 'Poppins'}}
#vs1 span{{display:inline-block;padding:10px 40px 16px;border-radius:30px}}
#vs1 .e{{background:{Y};color:#111;box-shadow:0 0 50px {Y}88}}
#vs1 .r{{background:#111;color:#e2e8f0;border:6px solid #e2e8f0;box-shadow:0 0 50px #e2e8f088}}
#vs1 i{{font:900 70px 'HindiUI';font-style:normal;color:#ffffffaa;margin:0 24px}}
#vs1 b{{display:block;font-size:150px;color:{Y};text-shadow:0 0 40px {Y}}}
#steps{{top:370px}}
#steps .sp{{font-size:28px}}
#no4{{position:absolute;left:90px;right:90px;top:1150px;padding:26px 20px;border-radius:30px;background:#0e0e0e;border:4px solid {R};
 text-align:center;font:900 60px 'HindiUI','Poppins';color:#fff;box-shadow:0 0 40px {R}55;opacity:0}}
#no4 span{{color:{R}}}
.row5{{display:flex;gap:30px;justify-content:center;margin-top:60px}}
#sv5{{padding:20px 50px;border-radius:24px;background:#ffffff;color:#0b0b0b;font:900 56px 'Poppins';opacity:0}}
.row5 #fol{{margin-top:0}}
.cbox{{text-align:center !important}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    D.CSS += EXTRA
    D.KEYS.extend(["इंडिकेटर", "ईएमए", "आरएसआई", "ट्रेंड", "ओवरसोल्ड", "ओवरबॉट", "मोमेंटम", "टाइमिंग", "सेव", "गलती"])
    r = RE(folder, s)
    r.chrome()
    r.el = [x.replace('<div class="live"><i></i>LIVE · 15m · EXAMPLE CHART</div>',
                      '<div class="live" style="color:#ffffff88">EXAMPLE CHART · NOT LIVE</div>')
             .replace('<span class="tk">EMA?</span>', '<span class="tk y">EMA?</span>')
             .replace('<span class="tk">EMA</span>', '<span class="tk y">EMA</span>')
             .replace('<span class="tk">साथ</span>', '<span class="tk g">साथ</span>') for x in r.el]
    end = r.base()
    r.c1(end); r.c2(end); r.c3(end); r.c4(end); r.c5()
    r.hide("#rsi", end)
    r.captions()
    r.write(D.music(folder))


if __name__ == "__main__":
    main()
