"""Forex Masterclass lesson in the "paper" design (masterclass/DESIGN_BRIEF.md), 16:9 HyperFrames project.

Cream paper + yellow torn-paper strips, dark-green "$" scenes, CSS/SVG props (laptop, phone, tablet, 3D "?" and
3D text), yellow brush-stroke title banner, bold italic Hinglish captions with one green-highlighted key word,
torn-paper wipe transitions, punch-in zooms, SFX and a fresh music track per video.

  python tools/hf_masterclass_paper.py masterclass/<folder>
  cd masterclass/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4

<folder>/script.json: lesson, music{style,key,seed}, scenes[id, kind(hook|exchange|pair|roadmap), banner, say, caps[]]
(caps: Roman Hinglish chunks, *word* = green key word). Needs <folder>/voice/<id>.wav (masterclass_assets.py voice).
"""
import html, json, os, re, subprocess, sys, wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from hf_lesson import SR, load_wav, trim, whoosh, pop, ding, boom  # noqa: E402

YEL, GRN, RED, INK, PAPER = "#f7c51e", "#22c55e", "#ef4444", "#111111", "#f2ede3"
LEAD, GAP, END = 0.45, 0.6, 3.8
DISC = "सिर्फ़ शैक्षिक कंटेंट। यह फ़ाइनेंशियल सलाह नहीं है। Forex/CFD ट्रेडिंग में बहुत ज़्यादा रिस्क है, आपका पैसा डूब सकता है।"


def esc(s):
    return html.escape(s, quote=True)


def T(v):
    return f"{v:.3f}"


def torn(w, h, seed, jag=14, step=26):
    """Polygon points of a rectangle whose top and bottom edges are torn."""
    r = np.random.default_rng(seed)
    top = [(x, r.uniform(0, jag)) for x in range(0, w + step, step)]
    bot = [(x, h - r.uniform(0, jag)) for x in range(w, -step, -step)]
    return " ".join(f"{min(x, w):.0f},{y:.0f}" for x, y in top + bot)


def strip(cls, w, h, color, seed, style):
    return (f'<svg class="{cls}" style="{style}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<polygon points="{torn(w, h, seed)}" fill="{color}"/></svg>')


NOISE = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3'/>"
         "<feColorMatrix values='0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .3 0 0 0 .22 0'/></filter>"
         "<rect width='300' height='300' filter='url(%23n)'/></svg>\")")

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Anton&display=block');
@font-face{font-family:'Poppins';src:url('assets/fonts/Poppins-ExtraBold.ttf');font-weight:800 900}
@font-face{font-family:'HindiUI';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:700 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#f2ede3}
#root{position:relative;width:100%;height:100%;overflow:hidden;font-family:'Anton','Poppins',sans-serif}
.sc{position:absolute;inset:0;opacity:0;overflow:hidden}
.cam{position:absolute;inset:0;transform-origin:50% 45%}
.paper{position:absolute;inset:0;background:#f2ede3}
.paper:after{content:'';position:absolute;inset:0;background-image:NOISE;opacity:.9}
.paper:before{content:'';position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,rgba(255,255,255,.6),rgba(0,0,0,.10) 100%)}
.gbg{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#1f7a3f 0%,#0f4a28 45%,#072415 100%)}
.gdol{position:absolute;font-family:'Anton';color:#34b866;opacity:.35;filter:blur(5px)}
.ts{position:absolute;filter:drop-shadow(0 10px 14px rgba(0,0,0,.25))}
.banner{position:absolute;left:0;right:0;top:46px;margin:auto;width:max-content;padding:18px 70px 22px;
 font-family:'Anton';font-size:76px;letter-spacing:.02em;color:#111;transform:skewX(-7deg);opacity:0}
.banner:before{content:'';position:absolute;inset:0;z-index:-1;background:#f7c51e;
 clip-path:polygon(2% 12%,10% 4%,30% 9%,52% 2%,74% 8%,97% 3%,100% 40%,97% 90%,76% 96%,50% 91%,28% 98%,6% 93%,0% 60%)}
.cap{position:absolute;left:0;right:0;bottom:58px;text-align:center;font-family:'Anton';font-size:86px;
 letter-spacing:.01em;color:#fff;text-transform:uppercase;opacity:0;transform:skewX(-7deg)}
.cap .w{display:inline-block;margin:0 12px;paint-order:stroke fill;-webkit-text-stroke:13px #111}
.cap .k{display:inline-block;margin:0 10px;padding:0 22px 4px;background:#22c55e;color:#111;transform:rotate(-2deg);
 box-shadow:6px 6px 0 #111}
#brandp{position:absolute;right:46px;bottom:26px;padding:8px 22px;border-radius:30px;background:#111;color:#fff;
 font:800 22px 'Poppins';letter-spacing:.08em}
#brandp i{color:#22c55e;font-style:normal;margin-right:8px}
#lesson{position:absolute;left:46px;top:40px;padding:6px 18px;background:#111;color:#f7c51e;font:800 22px 'Poppins';
 letter-spacing:.12em;transform:skewX(-7deg)}
#ai{position:absolute;left:46px;bottom:30px;font:800 15px 'Poppins';color:#111;opacity:.45}
.q3d{position:absolute;font-family:'Anton';color:#111;-webkit-text-stroke:10px #f7c51e;paint-order:stroke fill;
 text-shadow:4px 4px 0 #c99a0a,8px 8px 0 #c99a0a,12px 12px 0 #a07a05,16px 16px 0 #a07a05,22px 26px 30px rgba(0,0,0,.35)}
.t3d{position:absolute;font-family:'Anton';color:#111;transform:skewX(-7deg);
 text-shadow:3px 3px 0 #f7c51e,6px 6px 0 #f7c51e,9px 9px 0 #e0ad10,12px 12px 0 #c99a0a,20px 24px 26px rgba(0,0,0,.3)}
.tag{position:absolute;padding:10px 24px 12px;background:#f7c51e;color:#111;font-family:'Anton';font-size:46px;
 transform:skewX(-7deg);box-shadow:6px 6px 0 #111;opacity:0}
.tag small{display:block;font:800 22px 'Poppins';color:#333;letter-spacing:.04em;margin-top:-2px}
.tag.g{background:#22c55e}.tag.r{background:#ef4444;color:#fff}
.dev{position:absolute;filter:drop-shadow(0 30px 40px rgba(0,0,0,.35))}
.wipe{position:absolute;top:-60px;left:0;width:1100px;height:1200px;transform:translateX(-1300px);filter:drop-shadow(0 0 30px rgba(0,0,0,.3))}
.end1{position:absolute;left:0;right:0;top:300px;text-align:center;font-family:'Anton';font-size:120px;color:#111;opacity:0;transform:skewX(-7deg)}
.end1 b{color:#111;background:#f7c51e;padding:0 26px;font-weight:400}
.end2{position:absolute;left:0;right:0;top:480px;text-align:center;font-family:'Anton';font-size:64px;color:#111;opacity:0}
.end2 span{background:#22c55e;padding:0 20px}
.end3{position:absolute;left:120px;right:120px;top:640px;text-align:center;font:700 28px 'HindiUI';color:#333;opacity:0}
""".replace("NOISE", NOISE)


class P:
    def __init__(self):
        self.h, self.js, self.sfx = [], [], []

    def a(self, s):
        self.h.append(s)

    def j(self, s):
        self.js.append(s)


def cap_html(cid, text):
    out = []
    for part in re.split(r"(\*[^*]+\*)", text):
        if not part.strip():
            continue
        if part.startswith("*"):
            out.append(f'<span class="k">{esc(part.strip("*"))}</span>')
        else:
            out += [f'<span class="w">{esc(w)}</span>' for w in part.split()]
    return f'<div class="cap" id="{cid}">{"".join(out)}</div>'


def caps(p, sid, chunks, a, b):
    """Chunk start times proportional to text length; returns the start times."""
    lens = [len(c.replace("*", "")) + 6 for c in chunks]
    starts, acc = [], a
    for i, c in enumerate(chunks):
        d = (b - a) * lens[i] / sum(lens)
        cid = f"{sid}c{i}"
        p.a(cap_html(cid, c))
        p.j(f'tl.fromTo("#{cid}",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.16,ease:"back.out(3)"}},{T(acc)});')
        p.j(f'tl.fromTo("#{cid} .k",{{scaleX:0}},{{scaleX:1,duration:.2,ease:"power3.out"}},{T(acc + .05)});')
        p.j(f'tl.set("#{cid}",{{opacity:0}},{T(acc + d - .02 if i < len(chunks) - 1 else b + .3)});')
        starts.append(acc)
        acc += d
    return starts


def paper_bg(p, sid, seed):
    p.a('<div class="paper"></div>')
    p.a(strip("ts", 760, 150, "#fffdf8", seed, "left:-120px;top:40px;transform:rotate(-14deg)"))
    p.a(strip("ts", 820, 170, YEL, seed + 1, f"left:-180px;top:-40px;transform:rotate(-14deg)", ))
    p.a(strip("ts", 900, 170, "#fffdf8", seed + 2, "right:-160px;bottom:40px;transform:rotate(-12deg)"))
    p.a(strip("ts", 900, 190, YEL, seed + 3, "right:-220px;bottom:-60px;transform:rotate(-12deg)"))


def green_bg(p, sid):
    p.a('<div class="gbg"></div>')
    for i, (x, y, s, r) in enumerate([(-80, -120, 700, -18), (1350, 420, 820, 14), (700, 640, 420, -8), (1450, -200, 380, 20)]):
        p.a(f'<div class="gdol" id="{sid}d{i}" style="left:{x}px;top:{y}px;font-size:{s}px;transform:rotate({r}deg)">$</div>')


def candles(n_up, n_dn, seed, x0, y0, w, h):
    rng = np.random.default_rng(seed)
    price, cs = 1.0850, []
    for i in range(n_up + n_dn):
        dr = .00045 if i < n_up else -.0006
        o = price
        c = o + dr + rng.normal(0, .00016)
        cs.append((o, max(o, c) + abs(rng.normal(0, .00012)), min(o, c) - abs(rng.normal(0, .00012)), c))
        price = c
    lo, hi = min(c[2] for c in cs) - .0002, max(c[1] for c in cs) + .0002
    Y = lambda v: y0 + h - (v - lo) / (hi - lo) * h  # noqa: E731
    bw = w / len(cs)
    out = []
    for i, (o, hh, ll, c) in enumerate(cs):
        x, col = x0 + i * bw + bw * .2, (GRN if c >= o else RED)
        a, b = sorted((Y(o), Y(c)))
        out.append((x, bw * .6, a, max(b - a, 4), Y(hh), Y(ll), col))
    return out, cs


def candle_svg(sid, tag, cs):
    s = []
    for i, (x, bw, a, bh, yh, yl, col) in enumerate(cs):
        s.append(f'<g id="{sid}{tag}{i}" opacity="0"><line x1="{x + bw / 2:.1f}" x2="{x + bw / 2:.1f}" y1="{yh:.1f}" '
                 f'y2="{yl:.1f}" stroke="{col}" stroke-width="4"/><rect x="{x:.1f}" y="{a:.1f}" width="{bw:.1f}" '
                 f'height="{bh:.1f}" rx="3" fill="{col}"/></g>')
    return "".join(s)


def laptop(sid, x, y, scale=1.0):
    cs, _ = candles(10, 4, 9, 60, 70, 680, 300)
    return f'''<svg class="dev" id="{sid}lap" style="left:{x}px;top:{y}px;width:{900 * scale}px" viewBox="0 0 900 560">
<rect x="50" y="0" width="800" height="480" rx="26" fill="#1c1c1e"/><rect x="74" y="24" width="752" height="430" rx="8" fill="#0b1220"/>
<g stroke="rgba(255,255,255,.07)" stroke-width="2">{"".join(f'<line x1="74" x2="826" y1="{60 + i * 70}" y2="{60 + i * 70}"/>' for i in range(6))}</g>
<g transform="translate(40,20)">{candle_svg(sid, "lc", cs)}</g>
<path d="M0 492 L900 492 L860 540 Q850 552 830 552 L70 552 Q50 552 40 540 Z" fill="#c9ccd2"/>
<rect x="0" y="480" width="900" height="16" rx="8" fill="#e6e8ec"/><rect x="380" y="482" width="140" height="10" rx="5" fill="#a9adb5"/>
</svg>''', len(cs)


def scene_hook(p, sid, sc, t, d, st):
    paper_bg(p, sid, 3)
    lap, n = laptop(sid, 820, 250, 1.0)
    p.a(lap)
    p.a(f'<div class="q3d" id="{sid}q" style="left:250px;top:120px;font-size:560px;line-height:1">?</div>')
    p.a(f'<div class="t3d" id="{sid}big" style="left:120px;top:250px;font-size:230px;line-height:1;opacity:0">$9 TRILLION+</div>')
    p.a(f'<div class="tag" id="{sid}tg" style="left:150px;top:560px">HAR DIN<small>daily volume (approx.)</small></div>')
    p.j(f'tl.fromTo("#{sid}lap",{{y:500,rotation:6}},{{y:0,rotation:0,duration:.7,ease:"back.out(1.4)"}},{T(t + .1)});')
    p.j(f'tl.fromTo("#{sid}q",{{scale:0,rotation:-40}},{{scale:1,rotation:-8,duration:.6,ease:"back.out(2)"}},{T(st[0])});')
    p.j(f'tl.to("#{sid}q",{{y:-24,duration:1.2,yoyo:true,repeat:2,ease:"sine.inOut"}},{T(st[0] + .6)});')
    for i in range(n):
        p.j(f'tl.fromTo("#{sid}lc{i}",{{opacity:0,scaleY:0,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,duration:.18}},{T(t + .6 + i * .16)});')
    p.j(f'tl.to("#{sid}q",{{x:-900,rotation:-60,duration:.45,ease:"power3.in"}},{T(st[3] - .2)});')
    p.j(f'tl.to("#{sid}lap",{{x:330,y:70,scale:.72,duration:.5,ease:"power3.inOut"}},{T(st[3] - .2)});')
    p.j(f'tl.fromTo("#{sid}big",{{opacity:0,scale:2.4}},{{opacity:1,scale:1,duration:.35,ease:"power4.in"}},{T(st[3])});')
    p.j(f'tl.fromTo("#{sid}tg",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.3,ease:"back.out(2)"}},{T(st[3] + .45)});')
    p.sfx += [(st[0], "pop"), (st[3] + .3, "boom"), (st[3] + .45, "pop")]
    return [st[3] + .32]


def scene_exchange(p, sid, sc, t, d, st):
    green_bg(p, sid)
    p.a(f'''<div class="dev" id="{sid}ph" style="left:790px;top:170px;width:340px;height:680px;border-radius:52px;background:#111;padding:14px">
<div style="width:100%;height:100%;border-radius:40px;background:#f7f7f2;padding:46px 22px;font-family:Poppins;color:#111">
<div style="font:800 22px Poppins;letter-spacing:.1em;text-align:center;margin-bottom:30px">CURRENCY EXCHANGE</div>
<div style="background:#fff;border-radius:22px;padding:20px;box-shadow:0 6px 18px rgba(0,0,0,.08)">
 <div style="font:800 16px Poppins;color:#888">YOU GIVE</div>
 <div style="display:flex;align-items:center;gap:14px;margin-top:8px"><div style="width:58px;height:58px;border-radius:50%;background:#f7c51e;font:800 34px/58px Poppins;text-align:center">₹</div><div style="font:800 34px Poppins">INR</div></div></div>
<div id="{sid}sw" style="width:70px;height:70px;margin:-8px auto;position:relative;z-index:2;border-radius:50%;background:#111;color:#22c55e;font:800 40px/70px Poppins;text-align:center">⇅</div>
<div style="background:#fff;border-radius:22px;padding:20px;box-shadow:0 6px 18px rgba(0,0,0,.08)">
 <div style="font:800 16px Poppins;color:#888">YOU GET</div>
 <div style="display:flex;align-items:center;gap:14px;margin-top:8px"><div style="width:58px;height:58px;border-radius:50%;background:#22c55e;font:800 34px/58px Poppins;text-align:center">$</div><div style="font:800 34px Poppins">USD</div></div></div>
<div id="{sid}btn" style="margin-top:40px;padding:20px;border-radius:20px;background:#22c55e;text-align:center;font:800 26px Poppins">EXCHANGE</div>
</div></div>''')
    p.a(f'<div class="tag" id="{sid}t1" style="left:330px;top:400px">₹ RUPEE DO</div>')
    p.a(f'<div class="tag g" id="{sid}t2" style="left:1250px;top:520px">$ DOLLAR LO</div>')
    p.a(f'<div class="tag" id="{sid}ok" style="left:1240px;top:300px;background:#fff">✓ DONE</div>')
    for i in range(4):
        p.j(f'tl.fromTo("#{sid}d{i}",{{rotation:"-=10",y:30}},{{rotation:"+=20",y:-30,duration:{T(d + .5)},ease:"none"}},{T(t)});')
    p.j(f'tl.fromTo("#{sid}ph",{{y:700,rotation:-10}},{{y:0,rotation:-4,duration:.7,ease:"back.out(1.3)"}},{T(t + .1)});')
    p.j(f'tl.fromTo("#{sid}t1",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.3,ease:"back.out(2)"}},{T(st[3])});')
    p.j(f'tl.to("#{sid}sw",{{rotation:360,duration:.6,ease:"power2.inOut"}},{T(st[3] + .4)});')
    p.j(f'tl.fromTo("#{sid}t2",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.3,ease:"back.out(2)"}},{T(st[3] + .7)});')
    p.j(f'tl.to("#{sid}btn",{{scale:.92,duration:.1,yoyo:true,repeat:1}},{T(st[4])});')
    p.j(f'tl.fromTo("#{sid}ok",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T(st[4] + .2)});')
    p.sfx += [(st[3], "pop"), (st[3] + .7, "pop"), (st[4] + .2, "ding")]
    return [st[3]]


def scene_pair(p, sid, sc, t, d, st):
    paper_bg(p, sid, 21)
    cs, raw = candles(8, 6, 4, 90, 150, 820, 330)
    p.a(f'''<svg class="dev" id="{sid}tab" style="left:470px;top:190px;width:980px" viewBox="0 0 1000 640">
<rect width="1000" height="640" rx="46" fill="#151515"/><rect x="30" y="30" width="940" height="580" rx="22" fill="#0b1220"/>
<text x="80" y="110" font-family="Anton" font-size="64" fill="#fff">EUR/USD</text>
<text id="{sid}px" x="920" y="110" text-anchor="end" font-family="Anton" font-size="64" fill="{GRN}">1.0850</text>
{candle_svg(sid, "k", cs)}</svg>''')
    p.a(f'<div class="tag" id="{sid}eur" style="left:120px;top:250px">EUR<small>Base currency</small></div>')
    p.a(f'<div class="tag" id="{sid}usd" style="left:120px;top:420px">USD<small>Quote currency</small></div>')
    p.a(f'<div class="tag g" id="{sid}up" style="left:1480px;top:260px">PRICE ▲<small>Euro mazboot</small></div>')
    p.a(f'<div class="tag r" id="{sid}dn" style="left:1480px;top:500px">PRICE ▼<small style="color:#fff">Euro kamzor</small></div>')
    p.j(f'tl.fromTo("#{sid}tab",{{y:600,rotationX:30,scale:.9}},{{y:0,rotationX:0,scale:1,duration:.7,ease:"back.out(1.3)"}},{T(t + .1)});')
    p.j(f'tl.fromTo("#{sid}eur",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.3,ease:"back.out(2)"}},{T(st[2])});')
    p.j(f'tl.fromTo("#{sid}usd",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.3,ease:"back.out(2)"}},{T(st[2] + .35)});')
    up_t, dn_t = st[3], st[4]
    for i in range(len(cs)):
        at = (t + .7 + i * (up_t + .8 - t - .7) / 8) if i < 8 else (dn_t + (i - 8) * .18)
        p.j(f'tl.fromTo("#{sid}k{i}",{{opacity:0,scaleY:0,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,duration:.2,ease:"back.out(2)"}},{T(at)});')
    peak, last = raw[7][3], raw[-1][3]
    p.j(f'''(function(){{var o={{v:1.0850}},el=document.getElementById("{sid}px");
tl.to(o,{{v:{peak:.5f},duration:{T(up_t + .8 - t - .7)},ease:"none",onUpdate:function(){{el.textContent=o.v.toFixed(4)}}}},{T(t + .7)});
tl.to(o,{{v:{last:.5f},duration:1.1,ease:"none",onUpdate:function(){{el.textContent=o.v.toFixed(4)}}}},{T(dn_t)});}})();''')
    p.j(f'tl.set("#{sid}px",{{attr:{{fill:"{RED}"}}}},{T(dn_t)});')
    p.j(f'tl.fromTo("#{sid}up",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T(up_t + .3)});')
    p.j(f'tl.fromTo("#{sid}dn",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T(dn_t + .3)});')
    p.sfx += [(st[2], "pop"), (st[2] + .35, "pop"), (up_t + .3, "ding"), (dn_t + .3, "boom")]
    return [up_t + .3, dn_t + .3]


def scene_roadmap(p, sid, sc, t, d, st):
    paper_bg(p, sid, 33)
    p.a(f'<div class="t3d" id="{sid}big" style="left:130px;top:250px;font-size:250px;line-height:1">LESSON 1</div>')
    p.a(f'<div class="q3d" id="{sid}q" style="left:1300px;top:120px;font-size:300px;line-height:1">?</div>')
    steps = ["BASICS", "CHART READING", "INDICATORS", "ADVANCED", "RISK + PSYCHOLOGY"]
    for i, s in enumerate(steps):
        cls = "tag g" if i == 4 else "tag"
        p.a(f'<div class="{cls}" id="{sid}r{i}" style="left:{1180 + i * 40}px;top:{690 - i * 112}px;font-size:40px">'
            f'{i + 1}. {s}</div>')
    p.j(f'tl.fromTo("#{sid}big",{{opacity:0,y:-300}},{{opacity:1,y:0,duration:.5,ease:"bounce.out"}},{T(t + .2)});')
    p.j(f'tl.fromTo("#{sid}q",{{scale:0,rotation:30}},{{scale:1,rotation:10,duration:.5,ease:"back.out(2)"}},{T(t + .5)});')
    p.j(f'tl.to("#{sid}q",{{scale:0,duration:.3}},{T(st[1] - .1)});')
    for i in range(5):
        p.j(f'tl.fromTo("#{sid}r{i}",{{opacity:0,x:120}},{{opacity:1,x:0,duration:.28,ease:"back.out(2)"}},{T(st[1] + i * .22)});')
        p.sfx.append((st[1] + i * .22, "pop"))
    p.sfx.append((t + .45, "boom"))
    return [st[1], st[3]]


def end_card(p, t):
    p.a('<div class="sc" id="endc"><div class="cam">')
    paper_bg(p, "end", 51)
    p.a(f'''<div class="end1" id="e1">TRADE WITH <b>CAPTAIN PRAVIN</b></div>
<div class="end2" id="e2"><span>FOREX MASTERCLASS</span> &nbsp;ZERO SE PRO</div><div class="end3" id="e3">{esc(DISC)}</div></div></div>''')
    p.j(f'tl.to("#endc",{{opacity:1,duration:.01}},{T(t)});')
    for i, k in enumerate(["e1", "e2", "e3"]):
        p.j(f'tl.fromTo("#{k}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.6)"}},{T(t + .3 + i * .25)});')


# ------------------------------------------------------------------ combined-style scenes (6 Dec 2026)
EXTRA_CSS = """
.navy{position:absolute;inset:0;background:radial-gradient(circle at 40% 40%,#14213f 0%,#0a1020 60%,#05080f 100%)}
.ngrid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 2px,transparent 2px),
 linear-gradient(90deg,rgba(255,255,255,.04) 2px,transparent 2px);background-size:64px 64px}
.redbg{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#b91c1c 0%,#6b0f0f 55%,#2a0505 100%)}
.glow{font-family:'Anton';color:#4ade80;text-shadow:0 0 30px rgba(74,222,128,.75),0 0 80px rgba(34,197,94,.45),6px 6px 0 #064e2b}
.note{position:absolute;width:420px;height:190px;border-radius:14px;background:linear-gradient(90deg,#8fd19e,#5fae73 50%,#8fd19e);
 border:4px solid #3f8a52;box-shadow:0 10px 20px rgba(0,0,0,.35)}
.note:after{content:'';position:absolute;left:170px;top:-4px;width:80px;height:190px;background:#f7c51e;border:4px solid #b88d08}
.pill{position:absolute;padding:10px 30px;border-radius:40px;background:#fff;color:#111;font-family:'Anton';font-size:48px;opacity:0}
.icard{position:absolute;left:1250px;top:200px;width:580px;padding:26px 30px;border-radius:24px;background:rgba(15,23,42,.92);
 border:2px solid rgba(255,255,255,.12);box-shadow:0 30px 60px rgba(0,0,0,.45);opacity:0}
.icard h3{font-family:'Anton';font-weight:400;font-size:52px;color:#f7c51e;margin-bottom:10px}
.irow{display:flex;align-items:center;gap:16px;padding:14px 0;border-top:2px solid rgba(255,255,255,.08);
 font:800 30px 'Poppins';color:#e2e8f0;opacity:0}
.dot{flex:none;width:40px;height:40px;border-radius:50%;font:800 24px/40px 'Poppins';text-align:center;color:#111}
.call{position:absolute;padding:8px 20px;font-family:'Anton';font-size:40px;color:#111;opacity:0;transform:skewX(-7deg)}
.fcard{position:absolute;display:flex;align-items:center;gap:22px;padding:22px 34px;border-radius:24px;background:#fff;
 box-shadow:0 20px 40px rgba(0,0,0,.35);font-family:'Anton';font-size:64px;color:#111;opacity:0}
.chk{flex:none;width:70px;height:70px;border-radius:50%;background:#22c55e;color:#fff;font:800 44px/70px 'Poppins';text-align:center}
.sheet{position:absolute;left:330px;top:175px;width:1260px;height:690px;background:#fffef9;border-radius:8px;transform:rotate(-1.2deg);
 box-shadow:0 30px 60px rgba(0,0,0,.22);background-image:linear-gradient(#cfe0f5 2px,transparent 2px);background-size:100% 92px;
 background-position:0 150px}
.sheet:before{content:'';position:absolute;left:120px;top:0;bottom:0;width:3px;background:#f19999}
.sheet h3{position:absolute;left:150px;top:40px;font-family:'Anton';font-weight:400;font-size:62px;color:#111}
.srow{position:absolute;left:150px;display:flex;align-items:center;gap:22px;font:800 40px 'Poppins';color:#1e293b;opacity:0}
.tick{flex:none;width:54px;height:54px;border-radius:50%;background:#22c55e;color:#fff;font:800 34px/54px 'Poppins';text-align:center}
"""


def scene_money(p, sid, sc, t, d, st):
    green_bg(p, sid)
    for i in range(6):
        p.a(f'<div class="note" id="{sid}n{i}" style="left:{1400 + (i % 2) * 14}px;top:{660 - i * 46}px;transform:rotate({-6 + (i % 3) * 2}deg)"></div>')
    p.a(f'<div class="tag" id="{sid}tg1" style="left:140px;top:330px;font-size:54px">DUNIYA KA SABSE BADA MARKET</div>')
    p.a(f'<div class="glow" id="{sid}num" style="position:absolute;left:110px;top:310px;font-size:220px;line-height:1;opacity:0">'
        f'$<span id="{sid}cnt">0</span> TRILLION+</div>')
    p.a(f'<div class="pill" id="{sid}pl" style="left:140px;top:600px">HAR DIN  (approx.)</div>')
    for i in range(4):
        p.j(f'tl.fromTo("#{sid}d{i}",{{rotation:"-=10",y:30}},{{rotation:"+=20",y:-30,duration:{T(d + .5)},ease:"none"}},{T(t)});')
    for i in range(6):
        p.j(f'tl.fromTo("#{sid}n{i}",{{opacity:0,y:-500}},{{opacity:1,y:0,duration:.35,ease:"bounce.out"}},{T(st[0] + i * .12)});')
    p.j(f'tl.fromTo("#{sid}tg1",{{opacity:0,x:-100}},{{opacity:1,x:0,duration:.3,ease:"back.out(2)"}},{T(st[1])});')
    p.j(f'tl.to("#{sid}tg1",{{opacity:0,y:-40,duration:.2}},{T(st[3] - .2)});')
    p.j(f'tl.fromTo("#{sid}num",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},{T(st[3])});')
    p.j(f'''(function(){{var o={{v:0}},el=document.getElementById("{sid}cnt");
tl.to(o,{{v:9,duration:.7,ease:"power2.out",onUpdate:function(){{el.textContent=Math.round(o.v)}}}},{T(st[3])});}})();''')
    p.j(f'tl.fromTo("#{sid}pl",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T(st[3] + .5)});')
    p.sfx += [(st[0], "pop"), (st[1], "pop"), (st[3] + .3, "boom"), (st[3] + .5, "ding")]
    return [st[3] + .32]


def scene_chart(p, sid, sc, t, d, st):
    p.a('<div class="navy"></div><div class="ngrid"></div>')
    cs, raw = candles(8, 6, 4, 150, 290, 880, 420)
    up_t, dn_t = st[3], st[4]
    hx, hy = cs[7][0] + cs[7][1] / 2, cs[7][4]
    ux0, uy0 = cs[0][0], cs[0][5] + 10
    lx, ly = cs[-1][0] + cs[-1][1] / 2, cs[-1][5] + 10
    p.a(f'''<svg id="{sid}ch" style="position:absolute;left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080">
<rect x="90" y="180" width="1080" height="640" rx="26" fill="rgba(15,23,42,.85)" stroke="rgba(255,255,255,.12)" stroke-width="2"/>
<text x="140" y="250" font-family="Anton" font-size="56" fill="#fff">EUR/USD</text>
<text id="{sid}px" x="1120" y="250" text-anchor="end" font-family="Anton" font-size="56" fill="{GRN}">1.0850</text>
{candle_svg(sid, "k", cs)}
<path id="{sid}au" d="M{ux0:.0f} {uy0 + 40:.0f} Q {(ux0 + hx) / 2:.0f} {uy0 + 60:.0f} {hx - 30:.0f} {hy - 20:.0f}" fill="none" stroke="{GRN}"
 stroke-width="10" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>
<path id="{sid}ad" d="M{hx + 30:.0f} {hy - 30:.0f} Q {(hx + lx) / 2 + 40:.0f} {hy - 40:.0f} {lx + 30:.0f} {ly + 10:.0f}" fill="none" stroke="{RED}"
 stroke-width="10" stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900"/>
</svg>''')
    p.a(f'<div class="call" id="{sid}cu" style="left:200px;top:700px;background:{GRN}">BUYERS NE UPAR DHAKELA</div>')
    p.a(f'<div class="call" id="{sid}cd" style="left:660px;top:330px;background:{RED};color:#fff">SELLERS NE NEECHE</div>')
    rows = [("EUR", "#f7c51e", "EUR = Base currency"), ("USD", "#f7c51e", "USD = Quote currency"),
            ("▲", GRN, "Euro mazboot = price upar"), ("▼", RED, "Euro kamzor = price neeche")]
    p.a(f'<div class="icard" id="{sid}ic"><h3>CURRENCY PAIR</h3>' + "".join(
        f'<div class="irow" id="{sid}r{i}"><div class="dot" style="background:{c};font-size:{18 if len(s) > 1 else 24}px">{esc(s)}</div>{esc(x)}</div>'
        for i, (s, c, x) in enumerate(rows)) + '</div>')
    p.j(f'tl.fromTo("#{sid}ch",{{opacity:0,y:80}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{T(t + .1)});')
    p.j(f'tl.fromTo("#{sid}ic",{{opacity:0,x:120}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{T(t + .4)});')
    for i, at in enumerate([st[2], st[2] + .35, up_t + .2, dn_t + .2]):
        p.j(f'tl.fromTo("#{sid}r{i}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.3,ease:"back.out(2)"}},{T(at)});')
        p.sfx.append((at, "pop"))
    for i in range(len(cs)):
        at = (t + .6 + i * (up_t + .8 - t - .6) / 8) if i < 8 else (dn_t + (i - 8) * .18)
        p.j(f'tl.fromTo("#{sid}k{i}",{{opacity:0,scaleY:0,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,duration:.2,ease:"back.out(2)"}},{T(at)});')
    peak, last = raw[7][3], raw[-1][3]
    p.j(f'''(function(){{var o={{v:1.0850}},el=document.getElementById("{sid}px");
tl.to(o,{{v:{peak:.5f},duration:{T(up_t + .8 - t - .6)},ease:"none",onUpdate:function(){{el.textContent=o.v.toFixed(4)}}}},{T(t + .6)});
tl.to(o,{{v:{last:.5f},duration:1.1,ease:"none",onUpdate:function(){{el.textContent=o.v.toFixed(4)}}}},{T(dn_t)});}})();''')
    p.j(f'tl.set("#{sid}px",{{attr:{{fill:"{RED}"}}}},{T(dn_t)});')
    p.j(f'tl.to("#{sid}au",{{attr:{{"stroke-dashoffset":0}},duration:.6,ease:"power2.out"}},{T(up_t + .1)});')
    p.j(f'tl.fromTo("#{sid}cu",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T(up_t + .5)});')
    p.j(f'tl.to("#{sid}ad",{{attr:{{"stroke-dashoffset":0}},duration:.6,ease:"power2.out"}},{T(dn_t + .25)});')
    p.j(f'tl.fromTo("#{sid}cd",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T(dn_t + .6)});')
    p.sfx += [(up_t + .5, "ding"), (dn_t + .6, "boom")]
    return [up_t + .5, dn_t + .6]


def scene_warning(p, sid, sc, t, d, st):
    p.a('<div class="redbg"></div>')
    p.a(f'''<svg id="{sid}w" style="position:absolute;left:150px;top:190px" width="560" height="500" viewBox="0 0 560 500">
<path d="M280 20 L540 470 L20 470 Z" fill="#f7c51e" stroke="#111" stroke-width="22" stroke-linejoin="round"/>
<rect x="258" y="160" width="44" height="190" rx="20" fill="#111"/><circle cx="280" cy="405" r="27" fill="#111"/></svg>''')
    p.a(f'<div class="t3d" id="{sid}rk" style="left:800px;top:220px;font-size:200px;line-height:1;color:#fff">HIGH RISK</div>')
    p.a(f'<div class="fcard" id="{sid}f1" style="left:820px;top:500px"><div class="chk">1</div>PEHLE SEEKHO</div>')
    p.a(f'<div class="fcard" id="{sid}f2" style="left:1120px;top:660px"><div class="chk">✓</div>PHIR TRADE</div>')
    p.j(f'tl.fromTo("#{sid}w",{{scale:0,rotation:-20,transformOrigin:"50% 60%"}},{{scale:1,rotation:0,duration:.45,ease:"back.out(2.5)"}},{T(t + .15)});')
    p.j(f'tl.to("#{sid}w",{{rotation:6,duration:.08,yoyo:true,repeat:5,ease:"sine.inOut"}},{T(st[1])});')
    p.j(f'tl.fromTo("#{sid}rk",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},{T(st[1])});')
    p.j(f'tl.fromTo("#{sid}f1",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},{T(st[2])});')
    p.j(f'tl.fromTo("#{sid}f2",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},{T(st[3])});')
    p.sfx += [(t + .2, "boom"), (st[1] + .25, "boom"), (st[2], "pop"), (st[3], "ding")]
    return [st[1] + .28]


def scene_notebook(p, sid, sc, t, d, st):
    paper_bg(p, sid, 33)
    rows = sc.get("rows", ["Basics: Forex, pip, lot, leverage", "Chart reading: candles, trend, S/R",
                           "Indicators: MA, RSI, MACD, Fibonacci", "Advanced: structure, SMC, news",
                           "Risk management + psychology"])
    p.a(f'<div class="sheet" id="{sid}sh"><h3>{esc(sc.get("sheet", "POORI MASTERCLASS · 5 LEVELS"))}</h3>' + "".join(
        f'<div class="srow" id="{sid}r{i}" style="top:{165 + i * 92}px"><div class="tick">✓</div>{esc(r)}</div>' for i, r in enumerate(rows))
        + '</div>')
    p.a(f'<div class="t3d" id="{sid}big" style="left:1380px;top:700px;font-size:120px;line-height:1">LESSON 1</div>')
    p.j(f'tl.fromTo("#{sid}sh",{{opacity:0,y:600,rotation:-8}},{{opacity:1,y:0,rotation:-1.2,duration:.6,ease:"back.out(1.2)"}},{T(t + .1)});')
    for i in range(len(rows)):
        at = st[1] + i * .3
        p.j(f'tl.fromTo("#{sid}r{i}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.25,ease:"power3.out"}},{T(at)});')
        p.j(f'tl.fromTo("#{sid}r{i} .tick",{{scale:0}},{{scale:1,duration:.25,ease:"back.out(3)"}},{T(at + .1)});')
        p.sfx.append((at + .1, "pop"))
    p.j(f'tl.fromTo("#{sid}big",{{opacity:0,scale:2,rotation:-12}},{{opacity:1,scale:1,rotation:-6,duration:.35,ease:"power4.in"}},{T(st[-1])});')
    p.sfx.append((st[-1] + .3, "boom"))
    return [st[-1] + .32]


def scene_exchange_paper(p, sid, sc, t, d, st):
    """Same phone beat as scene_exchange, on paper."""
    hold, start = [], len(p.h)
    scene_exchange(p, sid, sc, t, d, st)
    # swap the green background for paper: the first block appended by green_bg is replaced
    i = next(k for k in range(start, len(p.h)) if p.h[k] == '<div class="gbg"></div>')
    j = i + 1
    while j < len(p.h) and 'class="gdol"' in p.h[j]:
        j += 1
    sub = P()
    paper_bg(sub, sid, 11)
    p.h[i:j] = sub.h
    p.js = [x for x in p.js if f'#{sid}d' not in x]
    return [st[3]] + hold


BUILD = {"hook": scene_hook, "exchange": scene_exchange, "pair": scene_pair, "roadmap": scene_roadmap,
         "money": scene_money, "chart": scene_chart, "warning": scene_warning, "notebook": scene_notebook,
         "exchange_paper": scene_exchange_paper}
CSS += EXTRA_CSS


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    hf = os.path.join(folder, "hf")
    os.makedirs(os.path.join(hf, "assets", "fonts"), exist_ok=True)
    import shutil
    shutil.copy(os.path.join(HERE, "fonts", "Poppins-ExtraBold.ttf"), os.path.join(hf, "assets", "fonts"))
    p, t, voices, cuts = P(), 0.0, [], []
    for sc in s["scenes"]:
        sid = sc["id"]
        v = trim(load_wav(os.path.join(folder, "voice", sid + ".wav")))
        vd = len(v) / SR
        d = LEAD + vd + GAP
        p.a(f'<div class="sc" id="{sid}"><div class="cam" id="{sid}cam"><div class="cam" id="{sid}pun">')
        # banner + captions are built inside the scene so the wipe covers them
        mark = len(p.h)
        st_cap = P()
        starts = caps(st_cap, sid, sc["caps"], t + LEAD, t + LEAD + vd)
        punches = BUILD[sc["kind"]](p, sid, sc, t, d, starts)
        p.a(f'<div class="banner" id="{sid}ban">{esc(sc["banner"])}</div>')
        p.a('</div></div>')  # pun + cam
        p.h += st_cap.h
        p.js += st_cap.js
        p.a('</div>')  # scene
        p.j(f'tl.set("#{sid}",{{opacity:1}},{T(t)});tl.set("#{sid}",{{opacity:0}},{T(t + d)});')
        p.j(f'tl.fromTo("#{sid}ban",{{opacity:0,scaleX:0,transformOrigin:"0% 50%"}},{{opacity:1,scaleX:1,duration:.35,ease:"power3.out"}},{T(t + .25)});')
        p.j(f'tl.fromTo("#{sid}cam",{{scale:1}},{{scale:1.05,duration:{T(d)},ease:"none"}},{T(t)});')
        for pt in punches:
            p.j(f'tl.fromTo("#{sid}pun",{{scale:1}},{{scale:1.06,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{T(pt)});')
        p.sfx.append((t + .25, "pop"))
        voices.append((t + LEAD, v))
        cuts.append(t)
        _ = mark
        t += d
    end_card(p, t)
    cuts.append(t)
    total = round(t + END, 2)
    # torn yellow wipe at each cut (except the first)
    for i, c in enumerate(cuts[1:]):
        wid = f"wp{i}"
        pts = " ".join(f"{y:.0f},{x:.0f}" for x, y in (map(float, q.split(",")) for q in torn(1200, 1100, 70 + i, jag=70, step=50).split()))
        p.a(f'<svg class="wipe" id="{wid}" viewBox="0 0 1100 1200"><polygon points="{pts}" fill="{YEL}"/>'
            f'<polygon points="{pts}" fill="#fffdf8" transform="translate(-60 0)" opacity=".0"/></svg>')
        p.j(f'tl.fromTo("#{wid}",{{x:-1200}},{{x:2000,duration:.75,ease:"power2.inOut"}},{T(c - .38)});')
        p.sfx.append((c - .3, "whoosh"))

    # ---- audio
    n = int(total * SR) + SR
    vo, fx = np.zeros(n, np.float32), np.zeros(n, np.float32)
    for at, v in voices:
        i = int(at * SR)
        vo[i:i + len(v)] += v[: n - i]
    bank = {"whoosh": whoosh(), "pop": pop(), "ding": ding(), "boom": boom()}
    for at, k in p.sfx:
        x, i = bank[k] * .45, int(at * SR)
        fx[i:i + len(x)] += x[: n - i]
    m = s.get("music", {})
    mp = os.path.join(hf, "music.wav")
    if not os.path.exists(mp):
        subprocess.run([sys.executable, os.path.join(HERE, "masterclass_music.py"), mp, str(int(total) + 2),
                        "--style", m.get("style", "corporate"), "--key", str(m.get("key", 0)),
                        "--seed", str(m.get("seed", 1))], check=True)
    mu = load_wav(mp)[:n]
    mu = np.pad(mu, (0, n - len(mu)))
    duck = np.convolve((np.abs(vo) > .02).astype(np.float32), np.ones(int(.3 * SR)) / (.3 * SR), "same")
    mix = vo + fx + mu * (0.30 - 0.19 * np.clip(duck * 3, 0, 1))
    mix = (mix / max(1, np.abs(mix).max() / .95) * 32767).astype(np.int16)
    with wave.open(os.path.join(hf, "assets", "mix.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(mix.tobytes())  # noqa: E702

    doc = f'''<!doctype html>
<html lang="hi"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
{chr(10).join(p.h)}
<div id="lesson">{esc(s.get("lesson", ""))}</div><div id="brandp"><i>/</i>CAPTAIN PRAVIN</div><div id="ai">AI generated visuals &amp; voice</div>
</div>
<audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{total}" data-track-index="1" data-volume="1"></audio>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(p.js)}
tl.set({{}},{{}},{total});
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body></html>'''
    open(os.path.join(hf, "index.html"), "w", encoding="utf-8").write(doc)
    print("total", total)


if __name__ == "__main__":
    main()
