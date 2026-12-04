"""Light 9:16 explainer reel: "Bitcoin ~60% neeche: sasta ya trap? 3 baatein" (cream Market Story look).
Format idea from a reference reel (kingcryptocalls Df-GtvePpnV); script, recovery-math angle and visuals are our own.
Education only: no buy / wait call, no price prediction.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_btc_crash.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4
"""
import json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import T, esc, pop, ding, boom, riser  # noqa: E402
from hf_reel_story import Story, SHADOW, CSS as STORY_CSS, RED, INK, GRN, YEL, GREY  # noqa: E402

ORG = "#f7931a"


def walk(seed, pts, n=90, jit=0.02):
    """Illustrative price path through key points [(frac, price)], with noise."""
    rng = random.Random(seed)
    out = []
    for k in range(n + 1):
        f = k / n
        for (f0, p0), (f1, p1) in zip(pts, pts[1:]):
            if f0 <= f <= f1:
                p = p0 + (p1 - p0) * (f - f0) / (f1 - f0)
                break
        edge = min(abs(f - q[0]) for q in pts)
        out.append((f, p * (1 + (rng.gauss(0, jit) if edge > 0.02 else 0))))
    return out


class Btc(Story):
    def tag(self, tid, text, x, y, bg, at, until, size=34, col="#fff"):
        self.div(tid, esc(text), "tagp", f"left:{x:.0f}px;top:{y:.0f}px;background:{bg};color:{col};font-size:{size}px")
        self.pin(f"#{tid}", at, until, frm="opacity:0,scale:0.6")

    def s1(self):
        a, e = self.seg[0]
        d = e - a
        out = self.nxt(0)
        self.label("lb1", "BITCOIN · BTC", "ALL-TIME HIGH SE", 0.05, out)
        self.div("cn1", '<b>₿</b>', "coin")
        self.pin("#cn1", 0.05, out, frm="opacity:0,scale:0.4,rotation:-90", ease="back.out(2)")
        self.div("pr1", "$126K", "big", "top:760px;font-size:230px")
        self.pin("#pr1", 0.15, out, frm="opacity:0,scale:0.6")
        fall = a + d * 0.12
        self.counter("#pr1", ["$118K", "$104K", "$92K", "$80K", "$69K", "$60K", "$54K", "$51K"], fall, 1.0)
        self.js.append(f'tl.to("#pr1",{{color:"{RED}",duration:0.2}},{T(fall + 0.5)});')
        self.sfx.append((riser(0.8), fall, 0.3))
        self.div("pc1", "-59%", "badge", "left:560px;top:1010px")
        self.pin("#pc1", fall + 1.05, out, frm="opacity:0,scale:2.2,rotation:-20", dur=0.25, ease="power4.out")
        self.sfx.append((boom(), fall + 1.05, 0.6))
        self.js.append(f'tl.fromTo("#stage",{{x:0}},{{x:12,duration:0.04,yoyo:true,repeat:7,ease:"none",immediateRender:false}},'
                       f'{T(fall + 1.05)});')
        self.div("q1", f'SASTA? <span style="color:{RED}">YA TRAP?</span>', "head", "top:1180px;font-size:80px")
        self.pin("#q1", a + d * 0.45, out)
        self.div("ck1", '<b>3</b><span>BAATEIN</span>', "bigck")
        self.pin("#ck1", a + d * 0.75, out, frm="opacity:0,scale:2.2", dur=0.3, ease="power4.out")
        self.js.append(f'tl.to("#q1",{{opacity:0,duration:0.15}},{T(a + d * 0.73)});')
        self.sfx.append((ding(), a + d * 0.75, 0.6))

    def s2(self):
        a, e = self.seg[1]
        d = e - a
        out = self.nxt(1)
        self.label("lb2", "ABHI KI HALAT", "BTC / USD · ILLUSTRATIVE", a - 0.1, out)
        x0, x1, yt, yb = 130, 950, 560, 1130

        def yy(p):
            return yb - (p - 40) / (135 - 40) * (yb - yt)
        path = walk(11, [(0, 95), (0.12, 112), (0.22, 126), (0.45, 104), (0.62, 88), (0.8, 74), (0.92, 60), (1.0, 51)])
        pts = " ".join(f"{x0 + f * (x1 - x0):.0f},{yy(p):.0f}" for f, p in path)
        hx, hy = x0 + 0.22 * (x1 - x0), yy(126)
        lx, ly = x1, yy(51)
        ch = (f'<rect x="80" y="440" width="920" height="760" rx="28" fill="#fff" filter="url(#sh)"/>'
              f'<line x1="{x0}" y1="{hy:.0f}" x2="{x1}" y2="{hy:.0f}" stroke="{GREY}" stroke-width="3" stroke-dasharray="10 10"/>'
              f'<clipPath id="cp2"><rect id="cr2" x="{x0 - 10}" y="{yt - 80}" width="0" height="{yb - yt + 120}"/></clipPath>'
              f'<g clip-path="url(#cp2)"><polyline points="{pts}" fill="none" stroke="{ORG}" stroke-width="7" stroke-linejoin="round"/>'
              f'<circle cx="{lx:.0f}" cy="{ly:.0f}" r="14" fill="{RED}"/></g>'
              f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="14" fill="{GRN}"/>'
              f'<text x="{x0}" y="{yb + 40}" class="t1" fill="{GREY}" style="font-size:26px">OCT 2025</text>'
              f'<text x="{x1}" y="{yb + 40}" text-anchor="end" class="t1" fill="{GREY}" style="font-size:26px">4 DEC 2026</text>')
        self.svg("ch2", SHADOW + ch)
        self.pin("#ch2", a - 0.05, out, frm="opacity:0,y:40")
        self.tag("th2", "HIGH ~$126K", hx - 40, hy - 90, GRN, a + d * 0.1, out, size=38)
        self.sfx.append((ding(), a + d * 0.1, 0.4))
        self.js.append(f'tl.to("#cr2",{{attr:{{width:{x1 - x0 + 40}}},duration:{d * 0.5:.2f},ease:"power1.in"}},{T(a + d * 0.3)});')
        self.tag("tl2", "AAJ ~$51K", lx - 250, ly - 110, RED, a + d * 0.82, out, size=38)
        self.sfx.append((boom(), a + d * 0.82, 0.5))

    def s3(self):
        a, e = self.seg[2]
        d = e - a
        out = self.nxt(2)
        self.label("lb3", "BAAT 1 · GIRAWAT KA GANIT", "", a - 0.1, out)
        self.div("hh3", '<span>GIRA</span><span>WAPAS AANE KO</span>', "mrow hdr", "top:360px")
        self.pin("#hh3", a + 0.05, out)
        rows = [("-10%", "+11%", 0.22, INK), ("-50%", "+100%", 0.45, INK), ("-60%", "+150%", 0.66, RED)]
        for j, (g, w, f, col) in enumerate(rows):
            self.div(f"mr3_{j}", f'<b style="color:{RED}">{g}</b><b style="color:{GRN if col == INK else RED}">{w}</b>',
                     "mrow" + (" hot" if col == RED else ""), f"top:{470 + j * 190}px")
            at = a + d * f
            self.pin(f"#mr3_{j}", at, out, frm="opacity:0,x:-80")
            self.sfx.append((ding() if col == INK else boom(), at, 0.4))
        self.div("hd3", f'$100 GIRKE $40 · WAPAS $100 = <span style="color:{RED}">2.5x</span>', "head",
                 "top:1080px;font-size:46px")
        self.pin("#hd3", a + d * 0.82, out)

    def s4(self):
        a, e = self.seg[3]
        d = e - a
        out = self.nxt(3)
        self.label("lb4", "BAAT 2 · BOTTOM?", "", a - 0.1, out)
        x0, x1, yt, yb = 130, 950, 470, 1150

        def yy(p):
            return yb - (p - 20) / (100 - 20) * (yb - yt)
        keys = [(0, 92), (0.2, 70), (0.3, 78), (0.5, 55), (0.6, 63), (0.8, 40), (0.88, 47), (1.0, 30)]
        path = walk(3, keys, jit=0.012)
        pts = " ".join(f"{x0 + f * (x1 - x0):.0f},{yy(p):.0f}" for f, p in path)
        ch = (f'<rect x="80" y="400" width="920" height="810" rx="28" fill="#fff" filter="url(#sh)"/>'
              f'<text x="120" y="455" class="t1" fill="{GREY}" style="font-size:26px">ILLUSTRATIVE · NOT A PREDICTION</text>'
              f'<clipPath id="cp4"><rect id="cr4" x="{x0 - 10}" y="{yt - 60}" width="0" height="{yb - yt + 100}"/></clipPath>'
              f'<g clip-path="url(#cp4)"><polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="7" stroke-linejoin="round"/></g>')
        self.svg("ch4", SHADOW + ch)
        self.pin("#ch4", a - 0.1, out, frm="opacity:0,y:40")
        self.js.append(f'tl.to("#cr4",{{attr:{{width:{x1 - x0 + 30}}},duration:{d * 0.8:.2f},ease:"none"}},{T(a + 0.1)});')
        for k, (f, p) in enumerate([keys[1], keys[3], keys[5]]):
            cx, cy = x0 + f * (x1 - x0), yy(p)
            at = a + 0.1 + d * 0.8 * f + 0.05
            self.svg(f"rg4_{k}", f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="40" fill="none" stroke="{INK}" stroke-width="5" '
                                 'stroke-dasharray="10 8"/>')
            self.pin(f"#rg4_{k}", at, out, frm="opacity:0,scale:0.4", snd=False)
            self.tag(f"tb4_{k}", "BOTTOM?", cx - 75, cy + 50, INK, at, out, size=28)
            self.sfx.append((pop(0.03, 1500), at, 0.3))
        self.div("hd4", f'SASTA BHI <span style="color:{RED}">AUR SASTA</span> HO SAKTA', "head", "top:1240px;font-size:54px")
        self.pin("#hd4", a + d * 0.55, out)

    def s5(self):
        a, e = self.seg[4]
        d = e - a
        out = self.nxt(4)
        self.label("lb5", "BAAT 3 · DCA KYA HAI?", "", a - 0.1, out)
        card = (f'<rect x="80" y="380" width="430" height="640" rx="28" fill="#fff" filter="url(#sh)"/>'
                f'<rect x="570" y="380" width="430" height="640" rx="28" fill="#fff" filter="url(#sh)"/>'
                f'<text x="295" y="450" text-anchor="middle" class="t1">EK SAATH</text>'
                f'<text x="785" y="450" text-anchor="middle" class="t1">DCA</text>'
                f'<rect id="lump5" x="215" y="520" width="160" height="420" rx="14" fill="{GREY}"/>'
                f'<text x="295" y="985" text-anchor="middle" class="t1" fill="{GREY}" style="font-size:24px">SAB PAISA, EK DIN</text>')
        bars = "".join(f'<g id="db5_{k}" opacity="0"><rect x="{600 + k * 64}" y="870" width="48" height="70" rx="8" fill="{GRN}"/>'
                       f'<text x="{624 + k * 64}" y="985" text-anchor="middle" class="t1" style="font-size:20px" fill="{GREY}">M{k + 1}</text></g>'
                       for k in range(6))
        self.svg("dc5", SHADOW + card + bars)
        self.pin("#dc5", a - 0.05, out, frm="opacity:0,y:40")
        for k in range(6):
            at = a + d * 0.22 + 0.22 * k
            self.js.append(f'tl.to("#db5_{k}",{{opacity:1,duration:0.15}},{T(at)});')
            self.sfx.append((pop(0.02, 1200 + 120 * k), at, 0.22))
        self.div("fx5", "HAR MAHINE FIXED AMOUNT", "pl2", "top:1070px")
        self.pin("#fx5", a + d * 0.35, out)
        self.stamp2("rk5", "RISK KHATAM NAHI", 230, 1180, a + d * 0.78, out, rot=-6, size=54)

    def s6(self):
        a, e = self.seg[5]
        d = e - a
        out = self.nxt(5)
        self.label("lb6", "SABSE ZAROORI", "", a - 0.1, out)
        for j, t in enumerate(["LOAN KA PAISA", "EMERGENCY FUND"]):
            self.div(f"rw6_{j}", f'<b>✕</b>{t}', "row6", f"top:{420 + j * 200}px")
            self.pin(f"#rw6_{j}", a + d * (0.05 + 0.18 * j), out, frm="opacity:0,x:-80")
        self.stamp2("kn6", "KABHI NAHI", 300, 830, a + d * 0.45, out, rot=-8, size=86)
        self.sfx.append((boom(), a + d * 0.45, 0.5))
        self.div("hd6", f'CRYPTO = <span style="color:{RED}">BAHUT RISKY</span>', "head", "top:1110px;font-size:70px")
        self.pin("#hd6", a + d * 0.7, out)

    def s7(self):
        a, e = self.seg[6]
        d = e - a
        cm = (f'<div class="ch"><b>CP</b><div><div class="cn">Captain Pravin</div><div class="cs">Trade With Captain Pravin</div></div></div>'
              f'<div class="cq">Badi girawat mein aap kya karte ho?</div>'
              f'<div class="ci"><span id="ty7"></span><u id="cu7">|</u></div>')
        self.div("cm7", cm, "cmt")
        self.pin("#cm7", a - 0.1, None, frm="opacity:0,y:60")
        txt = "Pehle plan banata hoon"
        for j in range(1, len(txt) + 1, 2):
            self.js.append(f'tl.set("#ty7",{{innerHTML:"{txt[:j]}"}},{T(a + d * 0.15 + 0.05 * j)});')
        self.js.append(f'tl.set("#ty7",{{innerHTML:"{txt}"}},{T(a + d * 0.15 + 0.05 * (len(txt) + 1))});')
        self.js.append(f'tl.fromTo("#cu7",{{opacity:1}},{{opacity:0,duration:0.3,yoyo:true,repeat:{int(d / 0.6) + 2},ease:"none",'
                       f'immediateRender:false}},{T(a)});')
        self.div("dm7", "SIRF SEEKH · SALAH NAHI", "pl2", "top:960px")
        self.pin("#dm7", a + d * 0.45, None)
        self.div("cta7", '<span class="sv">📌 SAVE</span><span class="fl">+ FOLLOW</span>', "cta", "top:1110px")
        sa = a + d * 0.7
        self.pin("#cta7", sa, None, frm="opacity:0,scale:0.5", ease="back.out(3)")
        self.js.append(f'tl.to("#cta7 .fl",{{scale:1.08,duration:0.35,yoyo:true,repeat:{int((e - sa) / 0.7) + 1},ease:"sine.inOut"}},'
                       f'{T(sa + 0.5)});')
        self.sfx.append((ding(), sa, 0.5))


CSS = STORY_CSS + f"""
.coin{{position:absolute;left:0;right:0;top:400px;text-align:center;opacity:0}}
.coin b{{display:inline-block;width:260px;height:260px;border-radius:50%;background:{ORG};color:#fff;font:900 170px/260px 'Poppins';
 box-shadow:0 20px 50px #f7931a66}}
.bigck{{position:absolute;left:0;right:0;top:1160px;text-align:center;opacity:0}}
.bigck b{{display:inline-block;background:{RED};color:#fff;font:900 150px/1 'Poppins';padding:8px 42px 22px;border-radius:30px;
 box-shadow:0 14px 40px #e6394666;vertical-align:middle}}
.bigck span{{display:inline-block;font:900 110px 'Poppins';margin-left:30px;vertical-align:middle;letter-spacing:-.03em}}
.tagp{{position:absolute;font-weight:900;font-family:'Poppins';padding:6px 20px;border-radius:14px;opacity:0;white-space:nowrap}}
.mrow{{position:absolute;left:110px;right:110px;height:160px;background:#fff;border-radius:28px;box-shadow:0 18px 40px #0000001f;
 display:flex;justify-content:space-around;align-items:center;font:900 92px 'Poppins';opacity:0;letter-spacing:-.03em}}
.mrow.hot{{border:6px solid {RED};box-shadow:0 18px 40px #e6394644}}
.mrow.hdr{{background:none;box-shadow:none;height:80px;font:800 32px 'Poppins';color:{GREY};letter-spacing:.06em}}
.pl2{{position:absolute;left:0;right:0;margin:0 auto;width:max-content;background:{INK};color:#fff;font:800 40px 'Poppins';
 padding:14px 34px;border-radius:40px;opacity:0}}
.row6 b{{background:{RED}}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    D.CSS = CSS
    r = Btc(folder, s)
    r.chrome2()
    r.s1(); r.s2(); r.s3(); r.s4(); r.s5(); r.s6(); r.s7()
    r.captions2()
    r.write(D.music(folder))


if __name__ == "__main__":
    main()
