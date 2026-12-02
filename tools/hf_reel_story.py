"""Light 9:16 "Market Story" reel (format: reels/REFERENCE_PATTERNS.md "Format: Market Story").
Cream background, red series pill, giant black numbers, white chart cards, stamps, warning radar, comment card,
UPPERCASE Roman Hinglish captions. Built on hf_reel_dark.Reel (voice/mix/write), with its own light CSS.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_story.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4

script.json: {series, chapters:[{id, text (Devanagari voice), cap (Roman caption, *red words*)}] x7}
First story: Swiss Franc Shock, 15 Jan 2015 (SNB dropped the EUR/CHF 1.20 floor set in Sept 2011; EUR/CHF hit ~0.85).
Scenes: s1 hook number, s2 the floor, s3 warning "agla part", s4 news + crash chart, s5 slippage + brokers, s6 lesson,
s7 comment card.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import Reel, W, T, esc, pop, ding, boom, whoosh, riser  # noqa: E402
from hf_lesson import word_times  # noqa: E402

RED, INK, GRN, YEL, GREY = "#e63946", "#111111", "#16a34a", "#f5b700", "#8a8580"


def bank_svg(x, y, s=1.0, col=INK):
    """Simple bank icon (roof + 4 columns + base) at x,y (top-left), size ~120*s."""
    w = 120 * s
    cols = "".join(f'<rect x="{x + (14 + k * 26) * s:.0f}" y="{y + 44 * s:.0f}" width="{12 * s:.0f}" height="{50 * s:.0f}" fill="{col}"/>'
                   for k in range(4))
    return (f'<polygon points="{x},{y + 40 * s:.0f} {x + w / 2:.0f},{y} {x + w:.0f},{y + 40 * s:.0f}" fill="{col}"/>{cols}'
            f'<rect x="{x}" y="{y + 98 * s:.0f}" width="{w:.0f}" height="{12 * s:.0f}" fill="{col}"/>')


def person_svg(x, y, col=INK):
    return f'<circle cx="{x}" cy="{y}" r="18" fill="{col}"/><path d="M{x - 30},{y + 62} Q{x},{y + 10} {x + 30},{y + 62} Z" fill="{col}"/>'


class Story(Reel):
    def __init__(self, folder, s):
        super().__init__(folder, s)

    # ---------------------------------------------------------- helpers
    def svg(self, sid, body, cls="lay"):
        self.el.append(f'<svg id="{sid}" class="{cls}" width="{W}" height="1920" viewBox="0 0 {W} 1920">{body}</svg>')

    def pin(self, sel, at, until=None, frm="opacity:0,y:30", dur=0.35, ease="back.out(2)", snd=True):
        self.js.append(f'tl.set("{sel}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("{sel}",{{{frm}}},{{opacity:1,y:0,x:0,scale:1,rotation:0,duration:{dur},ease:"{ease}",'
                       f'immediateRender:false}},{T(at)});')
        if snd:
            self.sfx.append((pop(0.05, 1100), at, 0.3))
        if until is not None:
            self.js.append(f'tl.to("{sel}",{{opacity:0,duration:0.2}},{T(until)});')
            self.js.append(f'tl.set("{sel}",{{visibility:"hidden"}},{T(until + 0.21)});')

    def div(self, did, html, cls, style=""):
        self.el.append(f'<div id="{did}" class="{cls}" style="{style}">{html}</div>')

    def label(self, lid, pill, sub, at, until):
        self.div(lid, f'<span class="pl">{esc(pill)}</span>' + (f'<div class="sub">{esc(sub)}</div>' if sub else ""), "lab")
        self.pin(f"#{lid}", at, until, snd=False)

    def stamp2(self, sid, text, x, y, at, until, rot=-12, size=64):
        self.div(sid, esc(text), "stp", f"left:{x}px;top:{y}px;font-size:{size}px")
        self.js.append(f'tl.set("#{sid}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("#{sid}",{{opacity:0,scale:2.4,rotation:{rot - 10}}},{{opacity:1,scale:1,rotation:{rot},duration:0.22,'
                       f'ease:"power4.out",immediateRender:false}},{T(at)});')
        self.sfx.append((boom(), at, 0.5))
        self.hide(f"#{sid}", until)

    def counter(self, sel, vals, at, dur):
        for j, v in enumerate(vals):
            self.js.append(f'tl.set("{sel}",{{innerHTML:"{v}"}},{T(at + dur * j / len(vals))});')

    # ---------------------------------------------------------- chrome + captions
    def chrome2(self):
        arcs = "".join(f'<circle cx="980" cy="260" r="{r}" fill="none" stroke="#e4dfd6" stroke-width="{w}"/>'
                       for r, w in [(520, 26), (610, 14), (700, 8)])
        self.svg("arcs", arcs, "bgl")
        self.el.append('<div id="tb"><div id="bl">CAPTAIN PRAVIN<i></i></div>'
                       f'<div id="sr">{esc(self.s.get("series", ""))}</div></div>')
        self.el.append('<div id="bb">TRADE WITH CAPTAIN PRAVIN</div>')
        self.el.append('<div id="dc">Educational only • Not financial advice • AI voice • Illustrative charts</div>')

    def captions2(self, top=1400):
        for i, c in enumerate(self.s["chapters"]):
            wt = word_times(c["cap"], *self.seg[i])
            groups, cur = [], []
            for wd in wt:
                cur.append(wd)
                if len(cur) >= 3 or wd[0].rstrip("*").endswith((",", ".", "?", "!", ":")):
                    groups.append(cur)
                    cur = []
            if cur:
                groups.append(cur)
            for g, grp in enumerate(groups):
                gid = f"cp{i}_{g}"
                spans = " ".join(f'<span class="{"r" if "*" in w else ""}">{esc(w.replace("*", ""))}</span>' for w, _, _ in grp)
                self.el.append(f'<div id="{gid}" class="cap2" style="top:{top}px">{spans}</div>')
                g0 = grp[0][1] - 0.04
                nxt = groups[g + 1][0][1] - 0.04 if g + 1 < len(groups) else grp[-1][2] + 0.25
                self.js.append(f'tl.fromTo("#{gid}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.12,ease:"back.out(2)",'
                               f'immediateRender:false}},{T(g0)});')
                self.js.append(f'tl.set("#{gid}",{{opacity:0}},{T(nxt)});')
                self.js.append(f'tl.set("#{gid}",{{opacity:0}},0);')

    def nxt(self, i):
        return self.seg[i + 1][0] - 0.25 if i + 1 < len(self.seg) else self.total

    # ---------------------------------------------------------- scenes
    def s1(self):
        a, e = self.seg[0]
        d = e - a
        out = self.nxt(0)
        self.div("yr1", "2015", "year")
        self.pin("#yr1", 0.05, a + d * 0.3, frm="opacity:0,scale:1.8", dur=0.3, ease="power4.out")
        self.sfx.append((boom(), 0.05, 0.5))
        self.label("lb1", "15 JAN 2015 · EUR/CHF", "SIRF KUCH MINUTE...", a + d * 0.3, out)
        self.div("pr1", "1.20", "big")
        self.pin("#pr1", a + d * 0.32, out, frm="opacity:0,scale:0.6")
        fall = a + d * 0.55
        self.counter("#pr1", ["1.15", "1.08", "1.01", "0.94", "0.89", "0.85"], fall, 0.7)
        self.js.append(f'tl.to("#pr1",{{color:"{RED}",duration:0.2}},{T(fall + 0.3)});')
        self.sfx.append((riser(0.6), fall, 0.3))
        self.div("pc1", "-30%", "badge")
        self.pin("#pc1", fall + 0.75, out, frm="opacity:0,scale:2.2,rotation:-20", dur=0.25, ease="power4.out")
        self.sfx.append((boom(), fall + 0.75, 0.6))
        self.js.append(f'tl.fromTo("#stage",{{x:0}},{{x:12,duration:0.04,yoyo:true,repeat:7,ease:"none",immediateRender:false}},'
                       f'{T(fall + 0.75)});')

    def s2(self):
        a, e = self.seg[1]
        d = e - a
        out = self.nxt(1)
        self.label("lb2", "2011 · SWISS NATIONAL BANK", "EK LIMIT, EK VAADA", a - 0.1, out)
        card = (f'<rect x="90" y="420" width="300" height="250" rx="28" fill="#fff" filter="url(#sh)"/>{bank_svg(180, 455)}'
                f'<text x="240" y="635" text-anchor="middle" class="t1">SWISS BANK</text>'
                f'<line x1="400" y1="545" x2="660" y2="545" stroke="{INK}" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round"/>'
                f'<rect x="670" y="440" width="320" height="210" rx="28" fill="#fff" filter="url(#sh)"/>'
                f'<text x="830" y="510" text-anchor="middle" class="t1">1 EURO =</text>'
                f'<text x="830" y="600" text-anchor="middle" class="t2" fill="{RED}">1.20</text>'
                f'<text x="830" y="636" text-anchor="middle" class="t1" style="font-size:24px">CHF (KAM SE KAM)</text>')
        self.svg("cd2", SHADOW + card)
        self.pin("#cd2", a + d * 0.05, out, frm="opacity:0,y:40")
        # flat chart sitting on the 1.20 floor
        pts, x = [], 120
        import random
        rng = random.Random(4)
        while x <= 960:
            pts.append(f"{x},{1010 - rng.uniform(4, 60):.0f}")
            x += 28
        ch = (f'<rect x="90" y="760" width="900" height="330" rx="28" fill="#fff" filter="url(#sh)"/>'
              f'<line x1="120" y1="1020" x2="960" y2="1020" stroke="{RED}" stroke-width="5" stroke-dasharray="14 10"/>'
              f'<text x="130" y="1060" class="t1" fill="{RED}">FLOOR 1.20</text>'
              f'<polyline id="fl2" points="{" ".join(pts)}" fill="none" stroke="{GRN}" stroke-width="6" stroke-linejoin="round" '
              f'pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/>'
              f'<text x="130" y="810" class="t1" fill="{GREY}" style="font-size:24px">EUR/CHF · 2011-2014 (ILLUSTRATIVE)</text>')
        self.svg("ch2", SHADOW + ch)
        ca = a + d * 0.4
        self.pin("#ch2", ca, out, frm="opacity:0,y:40")
        self.js.append(f'tl.to("#fl2",{{strokeDashoffset:0,duration:1.2,ease:"none"}},{T(ca + 0.2)});')
        ppl = "".join(person_svg(330 + k * 110, 1150) for k in range(4))
        self.svg("pp2", ppl + f'<text x="830" y="1205" text-anchor="middle" class="t1" fill="{GRN}">SAFE? ✓</text>')
        self.pin("#pp2", a + d * 0.75, out)

    def s3(self):
        a, e = self.seg[2]
        out = self.nxt(2)
        rings = "".join(f'<circle class="rg" cx="540" cy="640" r="{r}" fill="none" stroke="{RED}" stroke-width="5" opacity="0.5"/>'
                        for r in (120, 200, 280, 360))
        tri = f'<polygon points="540,560 630,715 450,715" fill="{YEL}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>' \
              f'<text x="540" y="700" text-anchor="middle" style="font:900 100px Poppins" fill="{INK}">!</text>'
        self.svg("rd3", rings + tri)
        self.pin("#rd3", a - 0.15, out, frm="opacity:0,scale:0.5")
        self.js.append(f'tl.fromTo("#rd3 .rg",{{scale:0.7,opacity:0.7,svgOrigin:"540 640"}},{{scale:1.15,opacity:0,duration:1.1,'
                       f'stagger:0.25,repeat:2,ease:"power1.out",immediateRender:false}},{T(a)});')
        self.sfx.append((boom(), a - 0.1, 0.5))
        self.div("tx3", f'<div class="t3a">AGAR AAP TRADING KARTE HO</div><div class="t3b">AGLA PART</div>'
                        f'<span class="pl">DHYAAN SE SUNO</span>', "mid", "top:880px")
        self.pin("#tx3", a + 0.2, out)

    def s4(self):
        a, e = self.seg[3]
        d = e - a
        out = self.nxt(3)
        sw = a + d * 0.42
        news = (f'<div class="nh">MARKET NEWS</div><div class="nd">THURSDAY, 15 JANUARY 2015</div>'
                f'<div class="nt">SWISS BANK REMOVES THE 1.20 LIMIT</div>'
                + "".join('<div class="nl"></div>' for _ in range(5)) + '<div class="nl s"></div>')
        self.div("nw4", news, "news")
        self.pin("#nw4", a - 0.1, sw, frm="opacity:0,y:60,rotation:-4")
        self.stamp2("bk4", "BREAKING", 560, 800, a + d * 0.15, sw, rot=-10, size=54)
        # crash chart
        self.div("hd4", "KHEL PALAT GAYA", "head")
        self.pin("#hd4", sw, out)
        x0, x1, yt, yb = 110, 970, 560, 1130

        def yy(p):
            return yb - (p - 0.80) / (1.25 - 0.80) * (yb - yt)

        path = [(0.00, 1.205), (0.10, 1.202), (0.20, 1.207), (0.30, 1.201), (0.40, 1.204), (0.48, 1.201), (0.52, 1.10),
                (0.56, 0.97), (0.60, 0.85), (0.66, 0.93), (0.74, 0.99), (0.84, 1.03), (1.00, 1.02)]
        pts = " ".join(f"{x0 + f * (x1 - x0):.0f},{yy(p):.0f}" for f, p in path)
        area = f"{x0},{yb} {pts} {x1},{yb}"
        lx, ly = x0 + 0.60 * (x1 - x0), yy(0.85)
        cr = "".join(f'<line x1="{lx:.0f}" y1="{ly:.0f}" x2="{lx + dx:.0f}" y2="{ly + dy:.0f}" stroke="{INK}" stroke-width="3"/>'
                     for dx, dy in [(-90, -120), (70, -150), (-130, 40), (110, 60), (20, -210)])
        ch = (f'<rect x="80" y="520" width="920" height="660" rx="28" fill="#fff" filter="url(#sh)"/>'
              f'<clipPath id="cp4"><rect id="cr4" x="{x0}" y="{yt - 40}" width="0" height="{yb - yt + 60}"/></clipPath>'
              f'<g clip-path="url(#cp4)"><polygon points="{area}" fill="{RED}" opacity="0.85"/>'
              f'<polyline points="{pts}" fill="none" stroke="#a4161a" stroke-width="5"/></g>'
              f'<text x="{x0}" y="{yy(1.20) - 16:.0f}" class="t1" fill="{GREY}" style="font-size:26px">1.20</text>'
              f'<text x="{x0}" y="{yb + 34}" class="t1" fill="{GREY}" style="font-size:24px">10:30 AM</text>'
              f'<text x="{x1}" y="{yb + 34}" text-anchor="end" class="t1" fill="{GREY}" style="font-size:24px">CLOSE</text>'
              f'<g id="ck4">{cr}</g>')
        self.svg("ch4", SHADOW + ch)
        self.pin("#ch4", sw + 0.05, out, frm="opacity:0,y:40", snd=False)
        self.js.append(f'tl.to("#cr4",{{attr:{{width:{x1 - x0}}},duration:1.6,ease:"power1.inOut"}},{T(sw + 0.3)});')
        crash = sw + 0.3 + 1.6 * 0.56
        self.sfx.append((boom(), crash, 0.7))
        self.pin("#ck4", crash + 0.1, None, frm="opacity:0,scale:0.4", dur=0.2, ease="power4.out", snd=False)
        self.div("vp4", "0.85", "vpill", f"left:{lx - 70:.0f}px;top:{ly + 18:.0f}px")
        self.pin("#vp4", crash + 0.2, out, frm="opacity:0,scale:2", dur=0.25, ease="power4.out")

    def s5(self):
        a, e = self.seg[4]
        d = e - a
        out = self.nxt(4)
        self.div("sl5", f'<div class="rw"><span>STOP LOSS SET</span><b>1.1950</b></div>'
                        f'<div class="rw"><span>FILLED AT</span><b style="color:{RED}">MUCH LOWER</b></div>'
                        f'<div class="ex">EXAMPLE</div>', "card2", "top:300px")
        self.pin("#sl5", a - 0.1, out, frm="opacity:0,y:40")
        self.stamp2("sp5", "SLIPPAGE", 560, 528, a + d * 0.22, out, rot=-6, size=52)
        self.div("ac5", f'<div class="lb">ACCOUNT BALANCE</div><div class="bv">-$2,400</div><div class="ex">EXAMPLE</div>',
                 "card2", "top:640px;text-align:center")
        self.pin("#ac5", a + d * 0.45, out, frm="opacity:0,y:40")
        bro = "".join(bank_svg(170 + k * 280, 1010, 0.9, GREY if k != 1 else INK) for k in range(3))
        bro += "".join(f'<text x="{224 + k * 280}" y="1150" text-anchor="middle" class="t1" style="font-size:24px">BROKER</text>'
                       for k in range(3))
        self.svg("br5", bro)
        self.pin("#br5", a + d * 0.7, out)
        self.stamp2("bs5", "BUST", 420, 1040, a + d * 0.8, out, rot=-14, size=60)

    def s6(self):
        a, e = self.seg[5]
        d = e - a
        out = self.nxt(5)
        self.label("lb6", "AAJ KA SABAK", "", a - 0.1, out)
        self.div("hd6", f'KOI LEVEL <span style="color:{RED}">HAMESHA</span> NAHI', "head", "top:330px;font-size:76px")
        self.pin("#hd6", a + 0.1, out)
        rows = [("LEVERAGE KAM", 0.35), ("RISK 1% / TRADE", 0.55), ("BADI NEWS = SAAVDHAN", 0.75)]
        for j, (t, f) in enumerate(rows):
            self.div(f"rw6_{j}", f'<b id="ck6_{j}">{j + 1}</b>{esc(t)}', "row6", f"top:{560 + j * 190}px")
            at = a + d * f
            self.pin(f"#rw6_{j}", at, out, frm="opacity:0,x:-80")
            self.js.append(f'tl.set("#ck6_{j}",{{innerHTML:"✓",background:"{GRN}"}},{T(at + 0.3)});')
            self.sfx.append((ding(), at + 0.3, 0.35))

    def s7(self):
        a, e = self.seg[6]
        d = e - a
        cm = (f'<div class="ch"><b>CP</b><div><div class="cn">Captain Pravin</div><div class="cs">Trade With Captain Pravin</div></div></div>'
              f'<div class="cq">Kya aapne kabhi news par aisa bada gap dekha hai?</div>'
              f'<div class="ci"><span id="ty7"></span><u id="cu7">|</u></div>')
        self.div("cm7", cm, "cmt")
        self.pin("#cm7", a - 0.1, None, frm="opacity:0,y:60")
        txt = "HAAN, 2015 mein"
        for j in range(1, len(txt) + 1, 2):
            self.js.append(f'tl.set("#ty7",{{innerHTML:"{txt[:j]}"}},{T(a + d * 0.2 + 0.07 * j)});')
        self.js.append(f'tl.set("#ty7",{{innerHTML:"{txt}"}},{T(a + d * 0.2 + 0.07 * (len(txt) + 1))});')
        self.js.append(f'tl.fromTo("#cu7",{{opacity:1}},{{opacity:0,duration:0.3,yoyo:true,repeat:{int(d / 0.6) + 2},ease:"none",'
                       f'immediateRender:false}},{T(a)});')
        for k in range(4):
            hid = f"ht7_{k}"
            self.div(hid, "♥", "heart", f"left:{860 + (k % 2) * 40}px;top:{900 - k * 10}px")
            at = a + d * 0.35 + 0.35 * k
            self.js.append(f'tl.set("#{hid}",{{opacity:0}},0);')
            self.js.append(f'tl.fromTo("#{hid}",{{opacity:1,y:0,scale:0.6}},{{opacity:0,y:-260,scale:1.3,duration:1.4,ease:"power1.out",'
                           f'immediateRender:false}},{T(at)});')
            self.sfx.append((pop(0.03, 1800), at, 0.25))
        self.div("cta7", '<span class="sv">📌 SAVE</span><span class="fl">+ FOLLOW</span>', "cta")
        sa = a + d * 0.5
        self.pin("#cta7", sa, None, frm="opacity:0,scale:0.5", ease="back.out(3)")
        self.js.append(f'tl.to("#cta7 .fl",{{scale:1.08,duration:0.35,yoyo:true,repeat:{int((e - sa) / 0.7) + 1},ease:"sine.inOut"}},'
                       f'{T(sa + 0.5)});')
        self.sfx.append((ding(), sa, 0.5))


SHADOW = ('<defs><filter id="sh" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="10" stdDeviation="14" '
          'flood-color="#000" flood-opacity="0.12"/></filter></defs>')

CSS = f"""
@font-face{{font-family:'Poppins';src:url('assets/fonts/Poppins-SemiBold.ttf');font-weight:500 600}}
@font-face{{font-family:'Poppins';src:url('assets/fonts/Poppins-Bold.ttf');font-weight:700}}
@font-face{{font-family:'Poppins';src:url('assets/fonts/Poppins-ExtraBold.ttf');font-weight:800 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:1920px;overflow:hidden;background:#f2efe9}}
#root{{position:relative;width:100%;height:100%;overflow:hidden;font-family:'Poppins',sans-serif;color:{INK}}}
#bg{{position:absolute;inset:0;background:#f2efe9}}
#grid{{display:none}}
.bgl,.lay{{position:absolute;left:0;top:0}}
#tb{{position:absolute;left:60px;right:60px;top:70px;display:flex;justify-content:space-between;align-items:center}}
#bl{{font:800 28px 'Poppins';letter-spacing:.04em;position:relative}}
#bl i{{position:absolute;left:0;top:44px;width:70px;height:6px;background:{RED};border-radius:3px}}
#sr{{background:{RED};color:#fff;font:800 24px 'Poppins';letter-spacing:.06em;padding:8px 22px;border-radius:30px}}
#bb{{position:absolute;left:0;right:0;top:1790px;text-align:center;font:800 24px 'Poppins';letter-spacing:.2em;color:#00000066}}
#dc{{position:absolute;left:0;right:0;top:1836px;text-align:center;font:600 22px 'Poppins';color:#00000055}}
.cap2{{position:absolute;left:40px;right:40px;text-align:center;font:900 84px/1.1 'Poppins';text-transform:uppercase;opacity:0;
 letter-spacing:-.01em}}
.cap2 span{{display:inline-block;margin:0 10px}}
.cap2 .r{{color:{RED}}}
.lab{{position:absolute;left:0;right:0;top:230px;text-align:center;opacity:0}}
.pl{{display:inline-block;background:{INK};color:#fff;font:800 30px 'Poppins';letter-spacing:.05em;padding:10px 28px;border-radius:30px}}
.sub{{font:700 30px 'Poppins';color:{GREY};margin-top:18px;letter-spacing:.06em}}
.year{{position:absolute;left:0;right:0;top:640px;text-align:center;font:900 260px/1 'Poppins';color:{RED};letter-spacing:-.04em;opacity:0}}
.big{{position:absolute;left:0;right:0;top:560px;text-align:center;font:900 300px/1 'Poppins';letter-spacing:-.05em;opacity:0}}
.badge{{position:absolute;left:600px;top:900px;background:{RED};color:#fff;font:900 96px/1 'Poppins';padding:14px 30px 20px;
 border-radius:26px;box-shadow:0 14px 40px #e6394666;opacity:0}}
.t1{{font:800 32px 'Poppins'}}
.t2{{font:900 96px 'Poppins'}}
.mid{{position:absolute;left:0;right:0;text-align:center;opacity:0}}
.t3a{{font:800 36px 'Poppins';letter-spacing:.06em}}
.t3b{{font:900 150px/1.1 'Poppins';color:{RED};letter-spacing:-.03em;margin:6px 0 18px}}
.news{{position:absolute;left:110px;right:110px;top:300px;background:#fffdf8;border-radius:10px;padding:40px 46px 50px;
 box-shadow:0 20px 50px #00000022;opacity:0}}
.nh{{font:900 66px 'Poppins';letter-spacing:-.02em;border-bottom:4px solid {INK};padding-bottom:10px}}
.nd{{font:800 24px 'Poppins';color:{RED};margin:14px 0 26px;letter-spacing:.08em}}
.nt{{font:900 52px/1.15 'Poppins';margin-bottom:28px}}
.nl{{height:16px;background:#e2ddd3;border-radius:8px;margin:16px 0}}
.nl.s{{width:55%}}
.stp{{position:absolute;padding:6px 26px;border:7px solid {RED};color:{RED};font-weight:900;font-family:'Poppins';letter-spacing:.06em;
 border-radius:12px;background:#ffffffcc;opacity:0}}
.head{{position:absolute;left:0;right:0;top:300px;text-align:center;font:900 96px/1.05 'Poppins';letter-spacing:-.03em;opacity:0}}
.vpill{{position:absolute;background:{RED};color:#fff;font:900 48px 'Poppins';padding:6px 22px;border-radius:30px;opacity:0;
 box-shadow:0 10px 30px #e6394666}}
.card2{{position:absolute;left:110px;right:110px;background:#fff;border-radius:28px;padding:34px 44px;box-shadow:0 18px 40px #0000001f;
 opacity:0}}
.card2 .rw{{display:flex;justify-content:space-between;font:800 44px/1.6 'Poppins'}}
.card2 .rw span{{color:{GREY}}}
.card2 .lb{{font:800 30px 'Poppins';letter-spacing:.2em;color:{GREY}}}
.card2 .bv{{font:900 150px/1.1 'Poppins';color:{RED};letter-spacing:-.04em}}
.card2 .ex{{position:absolute;right:20px;top:14px;font:800 20px 'Poppins';color:#00000055;letter-spacing:.15em}}
.row6{{position:absolute;left:110px;right:110px;height:150px;background:#fff;border-radius:28px;box-shadow:0 18px 40px #0000001f;
 display:flex;align-items:center;padding:0 40px;font:900 50px 'Poppins';opacity:0;white-space:nowrap}}
.row6 b{{width:80px;height:80px;border-radius:50%;background:{INK};color:#fff;font:900 44px/80px 'Poppins';text-align:center;
 margin-right:34px;flex:none}}
.cmt{{position:absolute;left:90px;right:90px;top:440px;background:#fff;border-radius:34px;padding:40px;box-shadow:0 20px 50px #00000022;
 opacity:0}}
.cmt .ch{{display:flex;align-items:center;gap:22px}}
.cmt .ch b{{width:86px;height:86px;border-radius:50%;background:{INK};color:#fff;font:900 36px/86px 'Poppins';text-align:center}}
.cn{{font:800 36px 'Poppins'}}
.cs{{font:600 24px 'Poppins';color:{GREY}}}
.cq{{font:800 50px/1.25 'Poppins';margin:34px 0}}
.ci{{background:#f1ede6;border-radius:24px;padding:22px 30px;font:700 40px 'Poppins';color:#555;min-height:90px}}
.ci u{{text-decoration:none;color:{RED}}}
.heart{{position:absolute;font:900 64px 'Poppins';color:{RED};opacity:0}}
.cta{{position:absolute;left:0;right:0;top:1060px;text-align:center;opacity:0}}
.cta span{{display:inline-block;margin:0 16px;padding:20px 50px;border-radius:24px;font:900 56px 'Poppins'}}
.cta .sv{{background:#fff;color:{INK};box-shadow:0 14px 30px #0000001f}}
.cta .fl{{background:{RED};color:#fff;box-shadow:0 14px 30px #e6394666}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    D.CSS = CSS
    r = Story(folder, s)
    r.chrome2()
    r.s1(); r.s2(); r.s3(); r.s4(); r.s5(); r.s6(); r.s7()
    r.captions2()
    r.write(D.music(folder))


if __name__ == "__main__":
    main()
