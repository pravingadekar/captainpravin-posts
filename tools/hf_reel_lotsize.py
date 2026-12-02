"""Dark 9:16 hook reel: "Lot Size Kaise Nikale? 1% Rule" (calculator cards instead of a big chart, so the hook layout
differs from the chart-pattern reels). Built on hf_reel_dark.Reel.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_lotsize.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4

script.json chapters: c1 hook (-10% in one trade), c2 1% risk, c3 SL pips + pip value, c4 formula + compare, c5 CTA.
Example math: $1,000 x 1% = $10 risk; SL 20 pips; EURUSD 1 lot = $10/pip; lot = 10 / (20 x 10) = 0.05.
Check: 0.05 lot = $0.50/pip x 20 = $10 (1%). Wrong lot 0.5 = $5/pip x 20 = $100 (10%).
"""
import json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import Reel, G, R, Y, W, T, esc, pop, ding, boom, whoosh, riser  # noqa: E402

ENTRY, SLP = 1.0850, 1.0830
EY, SY = 820, 1120                       # y of entry and SL lines in c3


def pyc(p):
    return EY + (ENTRY - p) / (ENTRY - SLP) * (SY - EY)


class Lot(Reel):
    def card(self, cid, html, at, until, cls="cd"):
        self.el.append(f'<div id="{cid}" class="{cls}">{html}</div>')
        self.js.append(f'tl.fromTo("#{cid}",{{opacity:0,scale:0.6,y:40}},{{opacity:1,scale:1,y:0,duration:0.45,'
                       f'ease:"back.out(2.2)",immediateRender:false}},{T(at)});')
        self.sfx.append((pop(0.06, 900), at, 0.4))
        if until:
            self.js.append(f'tl.to("#{cid}",{{opacity:0,duration:0.2}},{T(until)});')
            self.js.append(f'tl.set("#{cid}",{{visibility:"hidden"}},{T(until + 0.21)});')

    def counter(self, sel, vals, at, dur):
        for j, v in enumerate(vals):
            self.js.append(f'tl.set("{sel}",{{innerHTML:"{v}"}},{T(at + dur * j / len(vals))});')

    # ---------------------------------------------------------------- chapters
    def c1(self):
        a, e = self.seg[0]
        d = e - a
        out = self.seg[1][0] - 0.25
        self.card("ac1", '<div class="lb">ACCOUNT</div><div class="big">$1,000</div>', 0.3, out, "cd ac")
        self.card("tr1", f'<div class="row"><span>LOT</span><b style="color:{R}">0.5</b></div>'
                         f'<div class="row"><span>STOP LOSS</span><b>20 PIPS</b></div>', 0.75, out, "cd tr")
        hit = a + d * 0.38
        self.el.append(f'<div id="ls1" class="loss">-$0</div>')
        self.js.append('tl.set("#ls1",{opacity:0},0);')
        self.js.append(f'tl.fromTo("#ls1",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.2,immediateRender:false}},{T(hit)});')
        self.counter("#ls1", [f"-${v}" for v in range(10, 101, 10)], hit, 0.7)
        for j in range(5):
            self.sfx.append((pop(0.03, 600 - 60 * j), hit + 0.14 * j, 0.3))
        self.js.append(f'tl.to("#ac1 .big",{{color:"{R}",duration:0.2}},{T(hit + 0.7)});')
        self.counter("#ac1 .big", [f"${1000 - v}" for v in range(10, 101, 10)], hit, 0.7)
        self.stamp("st1", "-10%", hit + 0.75, out - 0.1, col=R, top=1030)
        self.hide("#ls1", hit + 0.72)

    def c2(self):
        a, e = self.seg[1]
        d = e - a
        out = self.seg[2][0] - 0.25
        self.el.append(f'<div id="eq2" class="eq"><div id="e2a" class="eb">$1,000<i>ACCOUNT</i></div><div id="e2x" class="op">×</div>'
                       f'<div id="e2b" class="eb y">1%<i>RISK</i></div></div>'
                       f'<div id="e2r" class="res"><span>=</span> $10<i>MAX नुकसान / ट्रेड</i></div>')
        t0 = a + d * 0.12
        self.js.append(f'tl.set("#eq2",{{opacity:1}},{T(t0)});')
        for j, sid in enumerate(["#e2a", "#e2x", "#e2b"]):
            at = t0 + [0.0, d * 0.25, d * 0.3][j]
            self.js.append(f'tl.fromTo("{sid}",{{opacity:0,scale:0.5,y:30}},{{opacity:1,scale:1,y:0,duration:0.4,ease:"back.out(2.4)",'
                           f'immediateRender:false}},{T(at)});')
            self.sfx.append((pop(0.05, 1000 + 150 * j), at, 0.35))
        ra = a + d * 0.72
        self.js.append(f'tl.fromTo("#e2r",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.5,ease:"elastic.out(1,0.55)",'
                       f'immediateRender:false}},{T(ra)});')
        self.sfx.append((ding(), ra, 0.55))
        self.hide("#eq2,#e2r", out)

    def c3(self):
        a, e = self.seg[2]
        d = e - a
        out = self.seg[3][0] - 0.25
        rng = random.Random(11)
        p, cs = 1.0864, ""
        for i in range(11):
            o = p
            c = o + rng.uniform(-0.0007, 0.0005) if i < 10 else ENTRY
            if i == 10:
                c = ENTRY
            hi, lo = max(o, c) + rng.uniform(0.0001, 0.0003), min(o, c) - rng.uniform(0.0001, 0.0003)
            col = G if c >= o else R
            x = 90 + i * 48
            top, bot = pyc(max(o, c)), pyc(min(o, c))
            cs += (f'<g class="k3"><line x1="{x + 15}" y1="{pyc(hi):.0f}" x2="{x + 15}" y2="{pyc(lo):.0f}" stroke="{col}" '
                   f'stroke-width="4"/><rect x="{x}" y="{top:.0f}" width="30" height="{max(bot - top, 5):.0f}" rx="4" fill="{col}"/></g>')
            p = c
        bx = 700
        self.el.append(f'<svg id="ch3" class="chart" width="{W}" height="1920" viewBox="0 0 {W} 1920">{cs}'
                       f'<line id="en3" x1="60" y1="{EY}" x2="{W - 60}" y2="{EY}" stroke="{G}" stroke-width="5" stroke-dasharray="16 10"/>'
                       f'<text id="ent3" x="66" y="{EY - 18}" class="ll" fill="{G}">ENTRY 1.0850</text>'
                       f'<line id="sl3" x1="60" y1="{SY}" x2="{W - 60}" y2="{SY}" stroke="{R}" stroke-width="5" stroke-dasharray="16 10"/>'
                       f'<text id="slt3" x="66" y="{SY + 44}" class="ll" fill="{R}">SL 1.0830</text>'
                       f'<g id="br3"><line x1="{bx}" y1="{EY + 8}" x2="{bx}" y2="{SY - 8}" stroke="{Y}" stroke-width="6"/>'
                       f'<line x1="{bx - 22}" y1="{EY + 8}" x2="{bx + 22}" y2="{EY + 8}" stroke="{Y}" stroke-width="6"/>'
                       f'<line x1="{bx - 22}" y1="{SY - 8}" x2="{bx + 22}" y2="{SY - 8}" stroke="{Y}" stroke-width="6"/></g></svg>'
                       f'<div id="pp3" class="pips">20 PIPS</div>')
        self.js.append('tl.set(["#ch3","#ch3 .k3"],{opacity:0},0);')
        self.js.append(f'tl.fromTo("#ch3",{{opacity:0}},{{opacity:1,duration:0.3,immediateRender:false}},{T(a - 0.15)});')
        self.js.append(f'tl.fromTo("#ch3 .k3",{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,duration:0.16,'
                       f'stagger:0.07,ease:"back.out(2)",immediateRender:false}},{T(a - 0.1)});')
        self.js.append('tl.set(["#en3","#ent3","#sl3","#slt3","#br3","#pp3"],{opacity:0},0);')
        self.js.append(f'tl.fromTo(["#en3","#ent3"],{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.35,ease:"expo.out",'
                       f'immediateRender:false}},{T(a + 0.6)});')
        sa = a + d * 0.12
        self.js.append(f'tl.fromTo(["#sl3","#slt3"],{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.35,ease:"expo.out",'
                       f'immediateRender:false}},{T(sa)});')
        self.sfx.append((whoosh(0.4), sa, 0.5))
        ba = a + d * 0.3
        self.js.append(f'tl.fromTo("#br3",{{opacity:0,scaleY:0,svgOrigin:"{bx} {EY}"}},{{opacity:1,scaleY:1,duration:0.45,'
                       f'ease:"power2.out",immediateRender:false}},{T(ba)});')
        self.js.append(f'tl.fromTo("#pp3",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(3)",'
                       f'immediateRender:false}},{T(ba + 0.35)});')
        self.sfx.append((riser(0.45), ba, 0.3))
        self.sfx.append((ding(), ba + 0.35, 0.45))
        self.card("pv3", f'1 LOT <span style="color:#ffffff88">(EURUSD)</span> = <b style="color:{Y}">$10</b> / पिप',
                  a + d * 0.58, out, "cd pv")
        self.hide("#ch3,#pp3", out)

    def c4(self):
        a, e = self.seg[3]
        d = e - a
        out = e + 0.2
        self.card("fm4", f'<div class="f1">LOT = RISK ÷ (SL पिप × पिप वैल्यू)</div>'
                         f'<div id="f2" class="f2">= $10 ÷ (20 × $10)</div>', a - 0.1, out, "cd fm")
        self.js.append('tl.set("#f2",{opacity:0},0);')
        n2 = a + d * 0.3
        self.js.append(f'tl.fromTo("#f2",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,immediateRender:false}},{T(n2)});')
        self.sfx.append((pop(0.05, 1400), n2, 0.4))
        ra = a + d * 0.5
        self.el.append(f'<div id="ans4" class="ans">0.05 LOT</div>')
        self.js.append(f'tl.fromTo("#ans4",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:0.3,ease:"power4.out",'
                       f'immediateRender:false}},{T(ra)});')
        self.js.append(f'tl.to("#ans4",{{scale:1.06,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{T(ra + 0.35)});')
        self.sfx.append((boom(), ra, 0.5))
        self.sfx.append((ding(), ra + 0.05, 0.5))
        self.particles(ra + 0.05, W // 2, 900, 22, cols=(G, Y, "#ffffff"))
        ca = a + d * 0.74
        self.el.append(f'<div id="cmp4"><div id="cl4" class="cb bad"><div class="cl">0.5 LOT</div><div class="cv">SL = -$100</div>'
                       f'<div class="cp">-10%</div></div>'
                       f'<div id="cr4" class="cb good"><div class="cl">0.05 LOT</div><div class="cv">SL = -$10</div>'
                       f'<div class="cp">-1%</div></div></div>')
        self.js.append(f'tl.set("#cmp4",{{opacity:1}},{T(ca)});')
        self.js.append(f'tl.fromTo("#cl4",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:0.35,ease:"expo.out",immediateRender:false}},{T(ca)});')
        self.js.append(f'tl.fromTo("#cr4",{{opacity:0,x:80}},{{opacity:1,x:0,duration:0.35,ease:"expo.out",immediateRender:false}},'
                       f'{T(ca + 0.3)});')
        self.sfx.append((whoosh(0.35), ca, 0.4))
        self.sfx.append((ding(), ca + 0.3, 0.45))
        self.hide("#ans4,#cmp4", out)

    def c5(self):
        a, e = self.seg[4]
        d = e - a
        self.el.append(f'<div id="end5"><div class="logo">CP</div><div class="bn">TRADE WITH<br>CAPTAIN PRAVIN</div>'
                       f'<div class="ck" style="letter-spacing:0;font:900 44px HindiUI">आप कितना रिस्क लेते हो? कमेंट करो 👇</div>'
                       f'<div class="cbox"><i></i><span id="typ"></span><u id="cur">|</u></div>'
                       f'<div class="row5"><div id="sv5">📌 SAVE</div><div id="fol">+ FOLLOW</div></div></div>')
        self.js.append(f'tl.fromTo("#end5",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.5,ease:"expo.out",'
                       f'immediateRender:false}},{T(a - 0.1)});')
        ta = a + d * 0.15
        for j, ch in enumerate(["1", "1%"]):
            self.js.append(f'tl.set("#typ",{{innerHTML:"{ch}"}},{T(ta + 0.25 * j)});')
            self.sfx.append((pop(0.03, 2200), ta + 0.25 * j, 0.35))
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
#bg{{background:radial-gradient(circle at 50% 45%,#111 0%,#060606 55%,#000 100%) !important}}
#grid{{opacity:.5}}
.cd{{position:absolute;left:90px;right:90px;padding:26px 36px;border-radius:30px;background:#0e0e0e;border:4px solid #ffffff33;
 text-align:center;color:#fff;opacity:0}}
.cd .lb{{font:800 34px 'Poppins';letter-spacing:.25em;color:#ffffff88}}
.cd .big{{font:900 150px/1.1 'Poppins';color:#fff}}
.ac{{top:440px;border-color:{G};box-shadow:0 0 40px {G}44}}
.tr{{top:770px;padding:20px 50px}}
.tr .row{{display:flex;justify-content:space-between;font:800 50px/1.5 'Poppins'}}
.tr .row span{{color:#ffffff88}}
.loss{{position:absolute;left:0;right:0;top:960px;text-align:center;font:900 130px 'Poppins';color:{R};
 text-shadow:0 0 40px {R};opacity:0}}
.eq{{position:absolute;left:40px;right:40px;top:520px;display:flex;align-items:center;justify-content:center;gap:24px;opacity:0}}
.eb{{padding:26px 34px;border-radius:30px;background:#0e0e0e;border:4px solid #ffffff44;font:900 100px/1.1 'Poppins';color:#fff;
 text-align:center;opacity:0}}
.eb i,.res i{{display:block;font:800 28px 'Poppins','HindiUI';font-style:normal;letter-spacing:.15em;color:#ffffff88;margin-top:6px}}
.eb.y{{color:{Y};border-color:{Y};box-shadow:0 0 40px {Y}55}}
.op{{font:900 100px 'Poppins';color:#ffffffaa;opacity:0}}
.res{{position:absolute;left:150px;right:150px;top:900px;padding:30px;border-radius:36px;background:#0b1f17;border:5px solid {G};
 text-align:center;font:900 170px/1.05 'Poppins';color:{G};box-shadow:0 0 60px {G}66;opacity:0}}
.res span{{color:#ffffffaa;font-size:110px}}
.res i{{color:#ffffffcc;letter-spacing:.04em;font-size:40px}}
.pips{{position:absolute;left:735px;top:{(EY + SY) / 2 - 50:.0f}px;padding:10px 26px;border-radius:20px;background:{Y};color:#111;
 font:900 64px 'Poppins';box-shadow:0 0 40px {Y}88;opacity:0}}
.pv{{top:1240px;font:900 60px 'Poppins','HindiUI';border-color:{Y};box-shadow:0 0 40px {Y}44}}
.fm{{top:420px;padding:30px 20px}}
.fm .f1{{font:800 44px 'Poppins','HindiUI';color:#ffffffcc}}
.fm .f2{{font:900 70px 'Poppins';color:{Y};margin-top:14px}}
.ans{{position:absolute;left:0;right:0;top:780px;text-align:center;font:900 190px 'Poppins';color:{G};text-shadow:0 0 60px {G};
 opacity:0}}
#cmp4{{position:absolute;left:60px;right:60px;top:1060px;display:flex;gap:30px;opacity:0}}
.cb{{flex:1;padding:22px 10px;border-radius:30px;text-align:center;opacity:0}}
.cb.bad{{background:#2a0a10;border:5px solid {R};box-shadow:0 0 40px {R}55}}
.cb.good{{background:#0b1f17;border:5px solid {G};box-shadow:0 0 40px {G}55}}
.cl{{font:900 56px 'Poppins';color:#fff}}
.cv{{font:800 44px 'Poppins';color:#ffffffbb;margin-top:6px}}
.bad .cp{{font:900 96px 'Poppins';color:{R}}}
.good .cp{{font:900 96px 'Poppins';color:{G}}}
.row5{{display:flex;gap:30px;justify-content:center;margin-top:60px}}
#sv5{{padding:20px 50px;border-radius:24px;background:#ffffff;color:#0b0b0b;font:900 56px 'Poppins';opacity:0}}
.row5 #fol{{margin-top:0}}
.cbox{{text-align:center !important}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    D.CSS += EXTRA
    D.KEYS.extend(["परसेंट", "पिप", "फ़ॉर्मूला", "डॉलर", "साइज़", "ज़ीरो", "फ़ाइव", "सेव"])
    r = Lot(folder, s)
    r.chrome()
    r.el = [x.replace('<span class="tk">1%</span>', '<span class="tk y">1%</span>')
             .replace('<span class="tk">Lot</span>', '<span class="tk g">Lot</span>')
             .replace('<span class="tk">पिप?</span>', '<span class="tk y">पिप?</span>') for x in r.el]
    r.el = [x.replace('<div class="live"><i></i>LIVE · 15m · EXAMPLE CHART</div>', "") for x in r.el]
    r.c1(); r.c2(); r.c3(); r.c4(); r.c5()
    r.captions()
    r.write(D.music(folder))


if __name__ == "__main__":
    main()
