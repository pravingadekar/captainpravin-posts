"""Light 9:16 explainer reel: "2027 Trading Roadmap: 5 steps" (cream Market Story look).
Format idea from a reference reel (dilsetrader.in DgbtMZNSZJL, '2027 trading roadmap'); forex script, numbers and visuals are
our own. Education only: example math, no profit promise.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_roadmap.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import T, esc, pop, ding, boom, riser  # noqa: E402
from hf_reel_story import SHADOW, RED, INK, GRN, YEL, GREY  # noqa: E402
import hf_reel_btc_crash as B  # noqa: E402

STEPS = ["DEMO", "CAPITAL", "RISK 1%", "1:2", "LIMIT"]
PX = [170, 355, 540, 725, 910]


class Road(B.Btc):
    def road(self, k, at, until):
        """Roadmap strip with 5 milestones; step k (1-5) highlighted, 0 = none."""
        g = f'<line x1="{PX[0]}" y1="360" x2="{PX[-1]}" y2="360" stroke="#d9d3c8" stroke-width="10" stroke-linecap="round"/>'
        if k > 1:
            g += f'<line x1="{PX[0]}" y1="360" x2="{PX[k - 1]}" y2="360" stroke="{GRN}" stroke-width="10" stroke-linecap="round"/>'
        for j, x in enumerate(PX):
            col = GRN if j < k - 1 else (RED if j == k - 1 else "#fff")
            tc = "#fff" if j < k else INK
            g += (f'<circle cx="{x}" cy="360" r="{36 if j == k - 1 else 28}" fill="{col}" stroke="{INK if j >= k else col}" stroke-width="4"/>'
                  f'<text x="{x}" y="{371 if j == k - 1 else 369}" text-anchor="middle" class="t1" fill="{tc}" '
                  f'style="font-size:{30 if j == k - 1 else 26}px">{j + 1}</text>'
                  f'<text x="{x}" y="430" text-anchor="middle" class="t1" fill="{INK if j == k - 1 else GREY}" style="font-size:22px">'
                  f'{STEPS[j]}</text>')
        self.svg(f"rd{k}", g)
        self.pin(f"#rd{k}", at, until, frm="opacity:0", dur=0.2, snd=False)

    def s1(self):
        a, e = self.seg[0]
        d = e - a
        out = self.nxt(0)
        self.div("yr1", "2027", "year", "top:520px")
        self.pin("#yr1", 0.05, out, frm="opacity:0,scale:1.8", dur=0.3, ease="power4.out")
        self.sfx.append((boom(), 0.05, 0.5))
        self.label("lb1", "TRADING ROADMAP", "FOREX BEGINNERS KE LIYE", 0.1, out)
        pts = [(150, 1180), (330, 1090), (560, 1080), (760, 990), (930, 960)]
        path = (f'<path d="M150 1180 C 250 1120, 260 1090, 330 1090 S 480 1100, 560 1080 S 700 1000, 760 990 S 880 960, 930 960" '
                f'fill="none" stroke="#cfc8bb" stroke-width="12" stroke-linecap="round"/>')
        dots = "".join(f'<g class="m1" opacity="0"><circle cx="{x}" cy="{y}" r="34" fill="{RED if j == 4 else "#fff"}" stroke="{INK}" '
                       f'stroke-width="5"/><text x="{x}" y="{y + 11}" text-anchor="middle" fill="{"#fff" if j == 4 else INK}" '
                       f'style="font:800 32px Poppins">{j + 1}</text></g>'
                       for j, (x, y) in enumerate(pts))
        self.svg("pa1", path + dots)
        self.pin("#pa1", a + d * 0.35, out, frm="opacity:0,y:40")
        self.js.append(f'tl.to("#pa1 .m1",{{opacity:1,duration:0.15,stagger:0.12}},{T(a + d * 0.4)});')
        self.sfx.append((riser(0.6), a + d * 0.35, 0.25))
        self.div("sv1", "📌 SAVE KARO", "pl2", "top:820px;background:" + RED)
        self.pin("#sv1", a + d * 0.75, out, frm="opacity:0,scale:2", dur=0.25, ease="power4.out")
        self.sfx.append((ding(), a + d * 0.75, 0.5))

    def s2(self):
        a, e = self.seg[1]
        d = e - a
        out = self.nxt(1)
        self.label("lb2", "STEP 1 · JAN - MAR", "", a - 0.1, out)
        self.road(1, a, out)
        months = "".join(f'<div class="mo"><b>{m}</b><span>DEMO</span></div>' for m in ("JAN", "FEB", "MAR"))
        self.div("mo2", months, "mos", "top:500px")
        self.pin("#mo2", a + 0.05, out, frm="opacity:0,y:40")
        self.div("dc2", '<div class="lb">DEMO TRADES</div><div class="bv" id="cnt2">0</div>', "card2", "top:760px;text-align:center")
        self.pin("#dc2", a + d * 0.3, out, frm="opacity:0,y:40")
        self.counter("#cnt2", [str(v) for v in (8, 19, 33, 47, 60, 74, 88, 100)], a + d * 0.35, 1.2)
        self.js.append(f'tl.set("#cnt2",{{color:"{GRN}"}},{T(a + d * 0.35 + 1.2)});')
        self.sfx.append((ding(), a + d * 0.35 + 1.2, 0.45))
        self.div("jr2", "✍ HAR TRADE JOURNAL MEIN", "pl2", "top:1180px")
        self.pin("#jr2", a + d * 0.78, out)

    def s3(self):
        a, e = self.seg[2]
        d = e - a
        out = self.nxt(2)
        self.label("lb3", "STEP 2 · CAPITAL", "", a - 0.1, out)
        self.road(2, a, out)
        self.div("wl3", '<div class="lb">TRADING ACCOUNT</div><div class="bv" style="color:#111">$1,000</div>'
                        '<div class="ex">EXAMPLE</div>', "card2", "top:520px;text-align:center")
        self.pin("#wl3", a + d * 0.1, out, frm="opacity:0,y:40")
        self.div("ks3", f'SIRF WO PAISA JO <span style="color:{RED}">KHO SAKO</span>', "head", "top:850px;font-size:56px")
        self.pin("#ks3", a + d * 0.2, out)
        self.div("ln3", '<b>✕</b>LOAN / EMI KA PAISA', "row6", "top:980px")
        self.pin("#ln3", a + d * 0.7, out, frm="opacity:0,x:-80")
        self.stamp2("kn3", "KABHI NAHI", 560, 1080, a + d * 0.78, out, rot=-8, size=50)
        self.sfx.append((boom(), a + d * 0.78, 0.45))

    def s4(self):
        a, e = self.seg[3]
        d = e - a
        out = self.nxt(3)
        self.label("lb4", "STEP 3 · RISK PER TRADE", "", a - 0.1, out)
        self.road(3, a, out)
        self.div("rk4", f'1% <span style="color:{GREY}">=</span> <span style="color:{RED}">$10</span>', "big",
                 "top:560px;font-size:200px")
        self.pin("#rk4", a + d * 0.1, out, frm="opacity:0,scale:0.6")
        self.sfx.append((ding(), a + d * 0.1, 0.4))
        self.div("of4", "$1,000 KA 1%", "pl2", "top:820px")
        self.pin("#of4", a + d * 0.3, out)
        self.div("r4", "1R", "badge", "left:410px;top:960px;font-size:150px")
        self.pin("#r4", a + d * 0.7, out, frm="opacity:0,scale:2.2,rotation:-20", dur=0.25, ease="power4.out")
        self.sfx.append((boom(), a + d * 0.7, 0.5))

    def s5(self):
        a, e = self.seg[4]
        d = e - a
        out = self.nxt(4)
        self.label("lb5", "STEP 4 · RISK : REWARD", "100 TRADES · 40 JEETE · 60 HAARE", a - 0.1, out)
        self.road(4, a, out)
        for j, (rr, calc, res, col, f) in enumerate([("1 : 1", "40×1R - 60×1R", "-20R", RED, 0.35),
                                                     ("1 : 2", "40×2R - 60×1R", "+20R", GRN, 0.68)]):
            self.div(f"cc5_{j}", f'<div class="rr">{rr}</div><div class="cl">{calc}</div><div class="rs" style="color:{col}">{res}</div>',
                     "rcard", f"top:{500 + j * 330}px;border-color:{col}")
            self.pin(f"#cc5_{j}", a + d * f, out, frm="opacity:0,x:-80")
            self.sfx.append((boom() if j else ding(), a + d * f + 0.2, 0.45))
        self.div("ex5", "EXAMPLE MATH · FEES / SLIPPAGE ALAG", "exl2")
        self.pin("#ex5", a + d * 0.7, out, snd=False)

    def s6(self):
        a, e = self.seg[5]
        d = e - a
        out = self.nxt(5)
        self.label("lb6", "STEP 5 · LIMIT + REVIEW", "", a - 0.1, out)
        self.road(5, a, out)
        for k in range(2):
            self.div(f"sl6_{k}", f"SL {k + 1}", "circ", f"left:{300 + k * 260}px;top:500px")
            self.pin(f"#sl6_{k}", a + d * (0.08 + 0.1 * k), out, frm="opacity:0,scale:0.3", ease="back.out(3)")
        self.div("bs6", f'AAJ <span style="color:{RED}">BAS.</span>', "head", "top:740px;font-size:80px")
        self.pin("#bs6", a + d * 0.3, out)
        self.sfx.append((boom(), a + d * 0.3, 0.45))
        self.div("rv6", '<b>✓</b>HAR MAHINE JOURNAL REVIEW', "row6", "top:930px;font-size:44px")
        self.pin("#rv6", a + d * 0.6, out, frm="opacity:0,x:-80")
        self.js.append(f'tl.set("#rv6 b",{{background:"{GRN}"}},0);')
        self.sfx.append((ding(), a + d * 0.65, 0.4))

    def s7(self):
        a, e = self.seg[6]
        d = e - a
        cm = (f'<div class="ch"><b>CP</b><div><div class="cn">Captain Pravin</div><div class="cs">Trade With Captain Pravin</div></div></div>'
              f'<div class="cq">Aapka 2027 trading goal kya hai?</div>'
              f'<div class="ci"><span id="ty7"></span><u id="cu7">|</u></div>')
        self.div("cm7", cm, "cmt")
        self.pin("#cm7", a - 0.1, None, frm="opacity:0,y:60")
        txt = "100 demo trades pehle"
        for j in range(1, len(txt) + 1, 2):
            self.js.append(f'tl.set("#ty7",{{innerHTML:"{txt[:j]}"}},{T(a + d * 0.15 + 0.05 * j)});')
        self.js.append(f'tl.set("#ty7",{{innerHTML:"{txt}"}},{T(a + d * 0.15 + 0.05 * (len(txt) + 1))});')
        self.js.append(f'tl.fromTo("#cu7",{{opacity:1}},{{opacity:0,duration:0.3,yoyo:true,repeat:{int(d / 0.6) + 2},ease:"none",'
                       f'immediateRender:false}},{T(a)});')
        self.div("dm7", "SIRF EXAMPLE · GUARANTEE NAHI", "pl2", "top:960px")
        self.pin("#dm7", a + 0.05, None)
        self.div("cta7", '<span class="sv">📌 SAVE</span><span class="fl">+ FOLLOW</span>', "cta", "top:1110px")
        sa = a + d * 0.7
        self.pin("#cta7", sa, None, frm="opacity:0,scale:0.5", ease="back.out(3)")
        self.js.append(f'tl.to("#cta7 .fl",{{scale:1.08,duration:0.35,yoyo:true,repeat:{int((e - sa) / 0.7) + 1},ease:"sine.inOut"}},'
                       f'{T(sa + 0.5)});')
        self.sfx.append((ding(), sa, 0.5))


CSS = B.CSS + f"""
.lab{{top:200px}}
.mos{{position:absolute;left:110px;right:110px;display:flex;gap:30px;opacity:0}}
.mo{{flex:1;background:#fff;border-radius:24px;box-shadow:0 18px 40px #0000001f;text-align:center;padding:24px 0}}
.mo b{{display:block;font:900 64px 'Poppins'}}
.mo span{{display:inline-block;margin-top:8px;background:{GRN};color:#fff;font:800 26px 'Poppins';padding:4px 18px;border-radius:20px}}
.rcard{{position:absolute;left:110px;right:110px;height:280px;background:#fff;border-radius:28px;border:6px solid;
 box-shadow:0 18px 40px #0000001f;opacity:0}}
.rcard .rr{{position:absolute;left:44px;top:30px;font:900 80px 'Poppins'}}
.rcard .cl{{position:absolute;left:48px;top:170px;font:800 36px 'Poppins';color:{GREY}}}
.rcard .rs{{position:absolute;right:44px;top:60px;font:900 140px 'Poppins';letter-spacing:-.04em}}
.circ{{position:absolute;width:200px;height:200px;border-radius:50%;background:{RED};color:#fff;font:900 56px/200px 'Poppins';
 text-align:center;opacity:0;box-shadow:0 14px 40px #e6394655}}
.exl2{{position:absolute;left:0;right:0;top:1170px;text-align:center;font:800 26px 'Poppins';color:#00000077;letter-spacing:.1em;opacity:0}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    D.CSS = CSS
    r = Road(folder, s)
    r.chrome2()
    r.s1(); r.s2(); r.s3(); r.s4(); r.s5(); r.s6(); r.s7()
    r.captions2()
    r.write(D.music(folder))


if __name__ == "__main__":
    main()
