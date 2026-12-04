"""Light 9:16 setup-explainer reel: "Gold trade se pehle 4 check" (cream Market Story look, UPPERCASE Roman captions).
Format idea from a reference reel (kingcryptocalls Dgh4aUEzn-s, gold 5-min setup); script, numbers, charts are our own.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_gold_check.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4

Scenes: s1 hook (SL HIT stamps + 4 CHECK), s2 session timeline (IST), s3 trend vs 50 EMA, s4 pullback to 20 EMA +
green candle, s5 SL / 2x target boxes + 1% risk, s6 news-day + 2-SL daily stop, s7 comment card + save/follow.
Chart is synthetic (ILLUSTRATIVE), not a real XAUUSD chart.
"""
import json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import W, T, esc, pop, ding, boom, riser  # noqa: E402
from hf_reel_story import Story, SHADOW, CSS as STORY_CSS, RED, INK, GRN, YEL, GREY  # noqa: E402

# ------------------------------------------------------------------ synthetic chart data
X0, X1, YT, YB = 120, 960, 560, 1120     # plot area inside the white card
FIRST, ENTRY, LAST = 30, 68, 79          # drawn candles FIRST..LAST, entry candle index


def ema(xs, n):
    k, o = 2 / (n + 1), [xs[0]]
    for x in xs[1:]:
        o.append(o[-1] + k * (x - o[-1]))
    return o


def data():
    rng = random.Random(7)
    c = [2600.0]
    for i in range(1, LAST + 1):
        if i < 62:
            c.append(c[-1] + rng.gauss(1.6, 3.0))
        elif i < ENTRY:
            c.append(c[-1] - rng.uniform(2.5, 4.5))
        elif i == ENTRY:
            c.append(c[-1] + 9)
        else:
            c.append(c[-1] + rng.uniform(1.5, 5.5))
    o = [c[0]] + c[:-1]
    hi = [max(a, b) + rng.uniform(0.8, 3.0) for a, b in zip(o, c)]
    lo = [min(a, b) - rng.uniform(0.8, 3.0) for a, b in zip(o, c)]
    lo[ENTRY] = min(o[ENTRY], c[ENTRY]) - 6          # hammer-like wick on the entry candle
    return o, hi, lo, c, ema(c, 20), ema(c, 50)


O, HI, LO, C, E20, E50 = data()
PMIN = min(LO[FIRST:] + E50[FIRST:] + E20[FIRST:]) - 6
PMAX = max(HI[FIRST:]) + 14
STEP = (X1 - X0) / (LAST - FIRST + 1)


def px(i):
    return X0 + (i - FIRST + 0.5) * STEP


def py(p):
    return YB - (p - PMIN) / (PMAX - PMIN) * (YB - YT)


def candles(i0, i1):
    out = []
    for i in range(i0, i1 + 1):
        up = C[i] >= O[i]
        col = GRN if up else RED
        top, bot = py(max(O[i], C[i])), py(min(O[i], C[i]))
        out.append(f'<line x1="{px(i):.1f}" y1="{py(HI[i]):.1f}" x2="{px(i):.1f}" y2="{py(LO[i]):.1f}" stroke="{col}" stroke-width="3"/>'
                   f'<rect x="{px(i) - STEP * 0.32:.1f}" y="{top:.1f}" width="{STEP * 0.64:.1f}" height="{max(bot - top, 3):.1f}" '
                   f'fill="{col}" rx="2"/>')
    return "".join(out)


def line(vals, i0, i1):
    return " ".join(f"{px(i):.1f},{py(vals[i]):.1f}" for i in range(i0, i1 + 1))


class Gold(Story):
    def tag(self, tid, text, x, y, bg, at, until, size=34):
        self.div(tid, esc(text), "tagp", f"left:{x:.0f}px;top:{y:.0f}px;background:{bg};font-size:{size}px")
        self.pin(f"#{tid}", at, until, frm="opacity:0,scale:0.6")

    # ---------------------------------------------------------- scenes
    def s1(self):
        a, e = self.seg[0]
        d = e - a
        out = self.nxt(0)
        self.label("lb1", "GOLD · XAUUSD", "ROZ YAHI HOTA HAI?", 0.05, out)
        for k, (x, y, r) in enumerate([(150, 420, -10), (520, 560, 8), (230, 760, -4)]):
            self.stamp2(f"sh1_{k}", "SL HIT", x, y, 0.15 + k * 0.32, out, rot=r, size=88)
        self.js.append(f'tl.fromTo("#stage",{{x:0}},{{x:10,duration:0.04,yoyo:true,repeat:5,ease:"none",immediateRender:false}},'
                       f'{T(0.8)});')
        self.div("ck1", '<b>4</b><span>CHECK</span>', "bigck")
        self.pin("#ck1", a + d * 0.6, out, frm="opacity:0,scale:2.2", dur=0.3, ease="power4.out")
        self.sfx.append((ding(), a + d * 0.6, 0.6))

    def s2(self):
        a, e = self.seg[1]
        d = e - a
        out = self.nxt(1)
        self.label("lb2", "CHECK 1 · TIME", "INDIA TIME (IST)", a - 0.1, out)
        h0, h1, bx0, bx1 = 12, 24, 130, 950        # axis 12 PM .. 12 AM

        def hx(h):
            return bx0 + (h - h0) / (h1 - h0) * (bx1 - bx0)

        ticks = "".join(f'<line x1="{hx(h):.0f}" y1="940" x2="{hx(h):.0f}" y2="960" stroke="{GREY}" stroke-width="3"/>'
                        f'<text x="{hx(h):.0f}" y="1000" text-anchor="middle" class="t1" fill="{GREY}" style="font-size:26px">'
                        f'{lab}</text>' for h, lab in [(12, "12PM"), (15, "3PM"), (18, "6PM"), (21, "9PM"), (24, "12AM")])
        bars = (f'<rect x="80" y="430" width="920" height="620" rx="28" fill="#fff" filter="url(#sh)"/>'
                f'<text x="130" y="520" class="t1" fill="{GREY}" style="font-size:26px">FOREX SESSIONS · IST (WINTER)</text>'
                f'<text x="130" y="610" class="t1">LONDON</text>'
                f'<rect id="bl2" x="{hx(13.5):.0f}" y="630" width="{hx(22.5) - hx(13.5):.0f}" height="56" rx="14" fill="#9db7e8"/>'
                f'<text x="130" y="760" class="t1">NEW YORK</text>'
                f'<rect id="bn2" x="{hx(18.5):.0f}" y="780" width="{hx(24) - hx(18.5):.0f}" height="56" rx="14" fill="#f2b36b"/>'
                f'<text x="{hx(24) - 10:.0f}" y="820" text-anchor="end" class="t1" style="font-size:26px">&#8594;</text>'
                f'<line x1="{bx0}" y1="950" x2="{bx1}" y2="950" stroke="{GREY}" stroke-width="3"/>{ticks}'
                f'<rect id="ov2" x="{hx(18.5):.0f}" y="560" width="{hx(21.5) - hx(18.5):.0f}" height="320" rx="18" '
                f'fill="{YEL}" fill-opacity="0.35" stroke="{INK}" stroke-width="4" stroke-dasharray="12 8"/>')
        self.svg("sv2", SHADOW + bars)
        self.pin("#sv2", a + 0.05, out, frm="opacity:0,y:40")
        self.js.append(f'tl.set("#ov2",{{opacity:0}},0);')
        self.js.append(f'tl.to("#ov2",{{opacity:1,duration:0.3}},{T(a + d * 0.35)});')
        self.tag("tg2", "6:30 - 9:30 PM", hx(18.5) - 20, 1080, INK, a + d * 0.38, out, size=40)
        self.sfx.append((ding(), a + d * 0.38, 0.45))
        self.div("hd2", f'OVERLAP = <span style="color:{RED}">ASLI MOVEMENT</span>', "head", "top:1180px;font-size:58px")
        self.pin("#hd2", a + d * 0.7, out)

    def chart(self):
        """One chart card shared by s3-s5, built in layers."""
        a3, a5e = self.seg[2][0], self.nxt(4)
        card = f'<rect x="80" y="430" width="920" height="760" rx="28" fill="#fff" filter="url(#sh)"/>' \
               f'<text x="120" y="490" class="t1" fill="{GREY}" style="font-size:26px">XAUUSD · 5 MIN · ILLUSTRATIVE</text>'
        self.svg("cd3", SHADOW + card)
        self.pin("#cd3", a3 - 0.1, a5e, frm="opacity:0,y:40")
        clip = f'<clipPath id="cpa"><rect id="cra" x="{X0 - 10}" y="{YT - 60}" width="0" height="{YB - YT + 120}"/></clipPath>'
        self.svg("cA", clip + f'<g clip-path="url(#cpa)">{candles(FIRST, 62)}</g>')
        self.svg("cB", candles(63, ENTRY - 1))
        self.svg("cE", candles(ENTRY, ENTRY))
        self.svg("cC", candles(ENTRY + 1, LAST))
        self.svg("l50", f'<polyline points="{line(E50, FIRST, LAST)}" fill="none" stroke="#2f6fd6" stroke-width="6" '
                        'pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>')
        self.svg("l20", f'<polyline points="{line(E20, FIRST, LAST)}" fill="none" stroke="{YEL}" stroke-width="6" '
                        'pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>')
        for sid in ("cA", "cB", "cE", "cC", "l50", "l20"):
            self.js.append(f'tl.set("#{sid}",{{opacity:1}},0);')
            self.hide(f"#{sid}", a5e)
        for sid in ("cB", "cE", "cC"):
            self.js.append(f'tl.set("#{sid}",{{opacity:0}},0);')

    def s3(self):
        a, e = self.seg[2]
        d = e - a
        out = self.nxt(2)
        self.label("lb3", "CHECK 2 · TREND", "", a - 0.1, out)
        self.js.append(f'tl.to("#cra",{{attr:{{width:{px(62) - X0 + 20:.0f}}},duration:1.2,ease:"none"}},{T(a)});')
        self.js.append(f'tl.to("#l50 polyline",{{strokeDashoffset:0,duration:1.3,ease:"none"}},{T(a + d * 0.3)});')
        self.tag("tg3", "50 EMA", px(LAST) - 150, py(E50[LAST]) + 24, "#2f6fd6", a + d * 0.35, self.nxt(3), size=30)
        self.div("by3", "UPAR = SIRF BUY", "badge2", f"background:{GRN};top:1240px")
        self.pin("#by3", a + d * 0.6, out, frm="opacity:0,scale:2", dur=0.25, ease="power4.out")
        self.sfx.append((boom(), a + d * 0.6, 0.45))

    def s4(self):
        a, e = self.seg[3]
        d = e - a
        out = self.nxt(3)
        self.label("lb4", "CHECK 3 · ENTRY", "", a - 0.1, out)
        self.js.append(f'tl.to("#l20 polyline",{{strokeDashoffset:0,duration:1.0,ease:"none"}},{T(a)});')
        self.tag("tg4", "20 EMA", px(50), py(E20[50]) - 80, "#c99400", a + 0.3, self.nxt(4), size=30)
        self.js.append(f'tl.to("#cB",{{opacity:1,duration:0.5}},{T(a + d * 0.25)});')
        self.sfx.append((riser(0.5), a + d * 0.25, 0.25))
        ring = f'<circle cx="{px(ENTRY - 1):.0f}" cy="{py(LO[ENTRY - 1]) + 4:.0f}" r="44" fill="none" stroke="{INK}" stroke-width="5" ' \
               'stroke-dasharray="10 8"/>'
        self.svg("rg4", ring)
        self.pin("#rg4", a + d * 0.45, out, frm="opacity:0,scale:0.4", snd=False)
        self.js.append(f'tl.to("#cE",{{opacity:1,duration:0.15}},{T(a + d * 0.7)});')
        self.sfx.append((ding(), a + d * 0.7, 0.5))
        self.tag("tg4b", "ENTRY", px(ENTRY) - 60, py(HI[ENTRY]) - 90, GRN, a + d * 0.72, self.nxt(4), size=34)
        self.div("hd4", f'PULLBACK + <span style="color:{GRN}">HARI CANDLE</span>', "head", "top:1240px;font-size:60px")
        self.pin("#hd4", a + d * 0.75, out)

    def s5(self):
        a, e = self.seg[4]
        d = e - a
        out = self.nxt(4)
        self.label("lb5", "CHECK 4 · RISK", "", a - 0.1, out)
        en = C[ENTRY]
        sl = min(LO[ENTRY - 3:ENTRY + 1]) - 2
        tp = en + 2 * (en - sl)
        xa, xb = px(ENTRY) - STEP * 0.5, X1 - 6
        boxes = (f'<rect id="bs5" x="{xa:.0f}" y="{py(en):.0f}" width="{xb - xa:.0f}" height="{py(sl) - py(en):.0f}" fill="{RED}" '
                 f'opacity="0.22"/>'
                 f'<rect id="bt5" x="{xa:.0f}" y="{py(tp):.0f}" width="{xb - xa:.0f}" height="{py(en) - py(tp):.0f}" fill="{GRN}" '
                 f'opacity="0.22"/>'
                 f'<line x1="{xa:.0f}" y1="{py(tp):.0f}" x2="{xb:.0f}" y2="{py(tp):.0f}" stroke="{GRN}" stroke-width="4" stroke-dasharray="10 8"/>'
                 f'<line x1="{xa:.0f}" y1="{py(sl):.0f}" x2="{xb:.0f}" y2="{py(sl):.0f}" stroke="{RED}" stroke-width="4" stroke-dasharray="10 8"/>')
        self.svg("rr5", boxes)
        self.pin("#rr5", a + d * 0.12, out, frm="opacity:0", snd=False)
        self.tag("ts5", "SL", xb - 80, py(sl) + 8, RED, a + d * 0.15, out, size=30)
        self.tag("tt5", "TARGET 2x", xb - 230, py(tp) - 60, GRN, a + d * 0.42, out, size=30)
        self.js.append(f'tl.to("#cC",{{opacity:1,duration:0.8}},{T(a + d * 0.45)});')
        self.div("rk5", f'RISK 1 : REWARD 2 &nbsp;·&nbsp; <span style="color:{RED}">RISK 1%</span>', "badge2",
                 "background:#fff;color:#111;top:1240px;font-size:50px;box-shadow:0 14px 30px #0000001f")
        self.pin("#rk5", a + d * 0.75, out, frm="opacity:0,scale:1.8", dur=0.25, ease="power4.out")
        self.sfx.append((boom(), a + d * 0.75, 0.45))
        self.div("ex5", "EXAMPLE", "exl")
        self.pin("#ex5", a + d * 0.2, out, snd=False)

    def s6(self):
        a, e = self.seg[5]
        d = e - a
        out = self.nxt(5)
        self.label("lb6", "2 AUR NIYAM", "", a - 0.1, out)
        self.div("nw6", '<div class="nh">NEWS DAY</div><div class="nt">CPI · NFP · FED</div>'
                        + "".join('<div class="nl"></div>' for _ in range(2)), "news", "top:330px")
        self.pin("#nw6", a + 0.05, out, frm="opacity:0,y:60,rotation:-3")
        self.stamp2("nt6", "NO TRADE", 520, 560, a + d * 0.25, out, rot=-10, size=60)
        for k in range(2):
            self.div(f"sl6_{k}", f"SL {k + 1}", "circ", f"left:{300 + k * 260}px;top:860px")
            self.pin(f"#sl6_{k}", a + d * (0.6 + 0.08 * k), out, frm="opacity:0,scale:0.3", ease="back.out(3)")
        self.div("bs6", f'AAJ <span style="color:{RED}">BAS.</span> LAPTOP BAND.', "head", "top:1130px;font-size:72px")
        self.pin("#bs6", a + d * 0.82, out)
        self.sfx.append((boom(), a + d * 0.82, 0.5))

    def s7(self):
        a, e = self.seg[6]
        d = e - a
        cm = (f'<div class="ch"><b>CP</b><div><div class="cn">Captain Pravin</div><div class="cs">Trade With Captain Pravin</div></div></div>'
              f'<div class="cq">Aap gold kis time trade karte ho?</div>'
              f'<div class="ci"><span id="ty7"></span><u id="cu7">|</u></div>')
        self.div("cm7", cm, "cmt")
        self.pin("#cm7", a - 0.1, None, frm="opacity:0,y:60")
        txt = "Raat 7 se 9"
        for j in range(1, len(txt) + 1, 2):
            self.js.append(f'tl.set("#ty7",{{innerHTML:"{txt[:j]}"}},{T(a + d * 0.2 + 0.07 * j)});')
        self.js.append(f'tl.set("#ty7",{{innerHTML:"{txt}"}},{T(a + d * 0.2 + 0.07 * (len(txt) + 1))});')
        self.js.append(f'tl.fromTo("#cu7",{{opacity:1}},{{opacity:0,duration:0.3,yoyo:true,repeat:{int(d / 0.6) + 2},ease:"none",'
                       f'immediateRender:false}},{T(a)});')
        self.div("dm7", "PEHLE DEMO PAR PRACTICE", "pl2")
        self.pin("#dm7", a + d * 0.45, None)
        self.div("cta7", '<span class="sv">📌 SAVE</span><span class="fl">+ FOLLOW</span>', "cta")
        sa = a + d * 0.65
        self.pin("#cta7", sa, None, frm="opacity:0,scale:0.5", ease="back.out(3)")
        self.js.append(f'tl.to("#cta7 .fl",{{scale:1.08,duration:0.35,yoyo:true,repeat:{int((e - sa) / 0.7) + 1},ease:"sine.inOut"}},'
                       f'{T(sa + 0.5)});')
        self.sfx.append((ding(), sa, 0.5))


CSS = STORY_CSS + f"""
.bigck{{position:absolute;left:0;right:0;top:1040px;text-align:center;opacity:0}}
.bigck b{{display:inline-block;background:{RED};color:#fff;font:900 170px/1 'Poppins';padding:10px 46px 24px;border-radius:30px;
 box-shadow:0 14px 40px #e6394666;vertical-align:middle}}
.bigck span{{display:inline-block;font:900 120px 'Poppins';margin-left:30px;vertical-align:middle;letter-spacing:-.03em}}
.tagp{{position:absolute;color:#fff;font-weight:900;font-family:'Poppins';padding:6px 20px;border-radius:14px;opacity:0;white-space:nowrap}}
.badge2{{position:absolute;left:0;right:0;margin:0 auto;width:max-content;color:#fff;font:900 64px 'Poppins';padding:14px 40px;
 border-radius:24px;opacity:0}}
.exl{{position:absolute;right:110px;top:450px;font:800 22px 'Poppins';color:#00000066;letter-spacing:.15em;opacity:0}}
.circ{{position:absolute;width:200px;height:200px;border-radius:50%;background:{RED};color:#fff;font:900 56px/200px 'Poppins';
 text-align:center;opacity:0;box-shadow:0 14px 40px #e6394655}}
.pl2{{position:absolute;left:0;right:0;top:960px;margin:0 auto;width:max-content;background:{INK};color:#fff;font:800 40px 'Poppins';
 padding:14px 34px;border-radius:40px;opacity:0}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    D.CSS = CSS
    r = Gold(folder, s)
    r.chrome2()
    r.s1(); r.s2(); r.chart(); r.s3(); r.s4(); r.s5(); r.s6(); r.s7()
    r.captions2()
    r.write(D.music(folder))


if __name__ == "__main__":
    main()
