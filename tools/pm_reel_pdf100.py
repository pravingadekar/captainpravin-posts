"""'Candle se PDF tak' 9:16 reel for the DAY 1-100 notebook PDF (15 Dec 2026 repeat promo, new design + script).

Built with the prompt-motion.com "showreel prompt" method (Pravin wants prompt-motion used in every video):
one concept where every shot is made out of the previous one (candle -> page -> 100-day grid -> dots morph into
pattern shapes -> risk cards -> 3D page fan -> PDF -> comment box -> warning line -> end title), one typeface,
green/red/yellow + black/white, every style computed from time inside window.seek(t), soundtrack written in code
(kick per beat, riser into the strongest bar, a hit on each scene change), frame-by-frame render with motion blur.

  python tools/pm_reel_pdf100.py reels/<folder>            # full render -> <folder>/reel.mp4
  python tools/pm_reel_pdf100.py reels/<folder> --check    # one frame per beat -> <folder>/pm/check/*.jpg

Needs <folder>/script.json chapters c1..c7 and voice/c1..c7.wav (tools/reel_voice_sarvam.py).
"""
import json, os, subprocess, sys, wave

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SR = 48000
FPS, SUB = 30, 2
CH_GAP, LEAD, TAIL = 0.3, 0.35, 2.4


def load_wav(p):
    with wave.open(p) as w:
        sr, n, ch, sw = w.getframerate(), w.getnframes(), w.getnchannels(), w.getsampwidth()
        a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if ch > 1:
        a = a.reshape(-1, ch).mean(1)
    if sr != SR:
        a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
    idx = np.where(np.abs(a) > 0.02)[0]                     # trim silence
    return a[max(idx[0] - 600, 0): idx[-1] + 1200] if len(idx) else a


def word_times(line, a, b):
    ws = line.split()
    lens = [len(w) + 1 for w in ws]
    acc, out = a, []
    for w, L in zip(ws, lens):
        d = (b - a) * L / sum(lens)
        out.append([w, round(acc, 3), round(acc + d, 3)])
        acc += d
    return out


# ---------------------------------------------------------------- soundtrack (written in code)
def env(n, att, dec):
    t = np.arange(n) / SR
    return np.minimum(t / max(att, 1e-4), 1) * np.exp(-t / dec)


def kick(d=0.22):
    t = np.arange(int(d * SR)) / SR
    f = 45 + 95 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.002, 0.09)


def noise(d, dec, hp=True):
    n = np.random.default_rng(7).standard_normal(int(d * SR))
    if hp:
        n = np.diff(n, prepend=0)
    return n * env(len(n), 0.001, dec) * 0.5


def hit(d=0.6):
    t = np.arange(int(d * SR)) / SR
    boom = np.sin(2 * np.pi * np.cumsum(60 + 80 * np.exp(-t * 18)) / SR) * env(len(t), 0.002, 0.25)
    return boom * 0.9 + noise(d, 0.08) * 0.6


def riser(d):
    t = np.arange(int(d * SR)) / SR
    n = np.random.default_rng(3).standard_normal(len(t))
    out, y, k = np.zeros_like(n), 0.0, 0
    for i in range(len(n)):                                   # one-pole low-pass sweeping open
        a = 0.02 + 0.5 * (i / len(n)) ** 2
        y += a * (n[i] - y)
        out[i] = y
    tone = np.sin(2 * np.pi * np.cumsum(200 + 900 * (t / d) ** 2) / SR) * 0.25
    return (out * 1.4 + tone) * (t / d) ** 1.5


def click():
    return noise(0.03, 0.006) * 0.8


def pad(total):
    t = np.arange(int(total * SR)) / SR
    out = np.zeros_like(t)
    chords = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66), (164.81, 196.0, 246.94)]
    bar = 2.0                                                 # 120 BPM, 4 beats
    for i, ch in enumerate(chords * 10):
        a, b = int(i * bar * SR), int((i + 1) * bar * SR)
        if a >= len(t):
            break
        b = min(b, len(t))
        tt = t[a:b] - t[a]
        e = np.minimum(tt / 0.3, 1) * np.minimum((bar - tt) / 0.3, 1)
        for f in ch:
            out[a:b] += (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * e
    return out * 0.035


def place(buf, clip, at, g):
    a = int(at * SR)
    if a >= len(buf) or a + len(clip) <= 0:
        return
    c = clip[: len(buf) - a] if a >= 0 else clip[-a:][: len(buf)]
    a = max(a, 0)
    buf[a: a + len(c)] += c * g


# ---------------------------------------------------------------- page html
CSS = r"""
@font-face{font-family:P;src:url("FONTDIR/Poppins-ExtraBold.ttf");font-weight:800}
@font-face{font-family:P;src:url("FONTDIR/Poppins-Bold.ttf");font-weight:700}
@font-face{font-family:P;src:url("FONTDIR/Poppins-SemiBold.ttf");font-weight:600}
@font-face{font-family:P;src:url("FONTDIR/Poppins-Medium.ttf");font-weight:500}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#f3faf5}
#st{position:absolute;inset:0;overflow:hidden;font-family:P,'Nirmala UI',sans-serif;color:#14201a;
 background:radial-gradient(ellipse 1000px 1300px at 50% 42%,#ffffff 0%,#eef9f2 55%,#dcf1e5 100%)}
#grid{position:absolute;inset:0;background-image:linear-gradient(#16a35a14 2px,transparent 2px),
 linear-gradient(90deg,#16a35a14 2px,transparent 2px);background-size:120px 120px;background-position:0 0}
.a{position:absolute;will-change:transform,opacity}
.c{left:0;width:1080px;text-align:center}
#brand{top:150px;font:600 30px P;letter-spacing:8px;color:#5f6f66}
#foot{top:1845px;font:500 27px P;color:#6b7a72}
#cb{background:#16a35a;overflow:hidden;box-shadow:0 18px 40px #0f3a2430}
#cb img{position:absolute;inset:0;width:100%;height:100%}
#cw{background:#16a35a;width:10px}
.dot{width:58px;height:58px;border-radius:8px;background:#16a35a;left:0;top:0;opacity:0}
.big{font-weight:800;line-height:1;letter-spacing:-2px}
.tag{font:600 34px P;letter-spacing:6px;color:#5f6f66}
.card{left:160px;height:150px;width:0;background:#ffffff;border:2px solid #d3e6da;border-radius:22px;overflow:hidden;box-shadow:0 14px 34px #0f3a2418;
 white-space:nowrap}
.card i{position:absolute;left:0;top:0;bottom:0;width:22px}
.card b{position:absolute;left:62px;top:24px;font:800 64px P;letter-spacing:-1px}
.card s{position:absolute;left:64px;top:96px;font:500 32px P;color:#5f6f66;text-decoration:none}
.card em{position:absolute;right:34px;top:38px;font:800 60px P;font-style:normal}
#fan{left:0;top:0;width:1080px;height:1920px;perspective:1700px}
.pg{left:330px;top:600px;width:420px;height:747px;border-radius:16px;overflow:hidden;
 box-shadow:0 24px 50px #0f3a2440;background:#f5efe2}
.pg img{width:100%;height:100%;display:block}
#pdfg{left:0;top:0;width:1080px;height:1920px;filter:drop-shadow(0 22px 34px #0f3a2440)}
#pdf{left:300px;top:610px;width:480px;height:640px;background:#ffffff;border-radius:18px;
 clip-path:polygon(0 0,78% 0,100% 16%,100% 100%,0 100%)}
#pdf .fold{position:absolute;right:0;top:0;width:22%;height:16%;background:#d9d2c3;border-bottom-left-radius:18px}
#pdf .band{position:absolute;left:0;top:150px;height:120px;background:#e23b3b;color:#fff;font:800 92px P;
 line-height:120px;padding-left:40px;letter-spacing:2px}
#pdf .t1{position:absolute;left:40px;top:320px;font:800 64px P;color:#121514;letter-spacing:-1px}
#pdf .t2{position:absolute;left:40px;top:404px;font:700 34px P;color:#3b423e;line-height:1.3}
#pdf .t3{position:absolute;left:40px;top:540px;font:600 30px P;color:#1b9e5e}
#free{left:600px;top:1080px;padding:6px 34px;border:10px solid #f08c00;color:#f08c00;font:800 120px P;
 border-radius:20px;background:#ffffffee;letter-spacing:4px}
#pan{left:80px;top:700px;width:920px;height:680px;background:#ffffff;border:2px solid #d3e6da;border-radius:40px;box-shadow:0 24px 60px #0f3a2425;
 overflow:hidden;transform-origin:50% 50%}
#pan .hd{position:absolute;left:44px;top:34px;font:700 40px P}
#pan .hd span{color:#6b7a72;font-weight:500;margin-left:14px}
.row{position:absolute;left:30px;width:860px;border-radius:24px;padding:22px 24px 22px 130px}
.av{position:absolute;left:26px;top:24px;width:80px;height:80px;border-radius:50%;font:800 34px P;
 line-height:80px;text-align:center}
.row .nm{font:700 32px P}
.row .nm span{font:600 24px P;color:#f08c00;margin-left:12px;border:2px solid #f08c00;border-radius:10px;
 padding:2px 10px;vertical-align:4px}
.row .tx{font:500 34px P;color:#33413a;margin-top:6px;line-height:1.3}
#r1{top:110px;border:4px solid transparent}
#r2{top:330px}
#inp{position:absolute;left:30px;top:560px;width:740px;height:90px;border-radius:45px;background:#eef3f0;
 font:700 44px P;line-height:90px;padding-left:40px;color:#14201a}
#inp i{display:inline-block;width:4px;height:50px;background:#16a35a;vertical-align:-8px;margin-left:4px}
#snd{position:absolute;left:790px;top:560px;width:100px;height:90px;border-radius:45px;background:#d5ddd8;
 font:800 50px P;line-height:90px;text-align:center;color:#ffffff}
#lk{left:0;top:736px;width:960px;text-align:right;font:800 40px P;color:#f08c00}
#ln{left:80px;top:1036px;width:920px;height:8px;background:#f08c00;border-radius:4px}
#cap{top:1440px;font:700 64px 'Nirmala UI',P;text-shadow:0 0 6px #fff,0 0 16px #fff,0 0 3px #fff}
#cap span{margin:0 8px}
"""

BODY = """
<div id="st"><div id="grid"></div>
<div id="brand" class="a c">TRADE WITH CAPTAIN PRAVIN</div>
<!-- scene 1 -->
<div id="cw" class="a"></div><div id="cb" class="a"><img id="pgimg" src="assets/p_day001.jpg"></div>
<div id="h1" class="a c big" style="top:330px;font-size:170px">MEHENGA</div>
<div id="h2" class="a c big" style="top:500px;font-size:170px">COURSE?</div>
<div id="strike" class="a" style="left:90px;top:575px;height:26px;width:0;background:#e03131;border-radius:13px"></div>
<div id="ruko" class="a c big" style="top:1150px;font-size:210px;color:#f08c00">RUKO!</div>
<!-- scene 2 -->
<div id="day" class="a c big" style="top:290px;font-size:140px"><span style="color:#f08c00">DAY</span> <span id="dayn">1</span></div>
<div id="dtag" class="a c tag" style="top:235px">ROZ EK LESSON</div>
%%DOTS%%
<!-- scene 3 -->
<div id="ptag" class="a c tag" style="top:250px">CANDLESTICK + CHART PATTERNS</div>
<div id="pw0" class="a c big" style="top:330px;font-size:150px;color:#16a35a">HAMMER</div>
<div id="pw1" class="a c big" style="top:330px;font-size:150px">DOJI</div>
<div id="pw2" class="a c big" style="top:330px;font-size:150px;color:#16a35a">ENGULFING</div>
<div id="pw3" class="a c big" style="top:300px;font-size:118px">HEAD &amp;<br>SHOULDERS</div>
<div id="pw4" class="a c big" style="top:330px;font-size:150px;color:#f08c00">TRIANGLE</div>
<!-- scene 4 -->
<div id="rm" class="a c big" style="top:470px;font-size:96px;color:#f08c00">RISK MANAGEMENT</div>
<div id="k0" class="a card" style="top:685px"><i style="background:#e03131"></i><b>STOP-LOSS</b><s>har trade mein, pehle se</s><em style="color:#e03131">SL</em></div>
<div id="k1" class="a card" style="top:885px"><i style="background:#f08c00"></i><b>LOT SIZE</b><s>1% risk rule</s><em style="color:#f08c00">1%</em></div>
<div id="k2" class="a card" style="top:1085px"><i style="background:#16a35a"></i><b>RISK : REWARD</b><s>kam risk, zyada reward</s><em style="color:#16a35a">1:2</em></div>
<!-- scene 5 -->
<div id="fan" class="a">%%PAGES%%</div>
<div id="cnt" class="a c big" style="top:250px;font-size:200px;color:#f08c00;white-space:nowrap"><span id="cntn">0</span><span style="font-size:80px;color:#14201a;letter-spacing:4px"> PAGES</span></div>
<div id="pdfg" class="a">
 <div id="pdf" class="a"><div class="fold"></div><div class="band" style="width:100%">PDF</div>
  <div class="t1">100 DIN</div><div class="t2">Candlestick + Chart<br>Pattern Notebook</div><div class="t3">500 PAGES &middot; HINDI</div></div>
 <div id="free" class="a">FREE</div>
</div>
<!-- scene 6 -->
<div id="pan" class="a"><div class="hd">Comments<span>&middot; Reel</span></div>
 <div id="r1" class="row"><div class="av" style="background:#16a35a;color:#fff">CP</div>
  <div class="nm">tradewithcaptainpravin<span>PINNED</span></div><div class="tx">FREE PDF: 100 Days Candlestick Notebook<br>&#128073; link yahin hai</div></div>
 <div id="r2" class="row"><div class="av" style="background:#c9d6ce">AAP</div>
  <div class="nm">aap</div><div class="tx" style="font-weight:800;font-size:44px;color:#14201a">PDF <span style="color:#16a35a">&#10004;</span></div></div>
 <div id="inp"><span id="typ"></span><i id="cur"></i></div><div id="snd">&#10148;</div>
</div>
<div id="lk" class="a c">&#9759; LINK YAHAN HAI</div>
<!-- scene 7 -->
<div id="ln" class="a"></div>
<div id="w1" class="a c big" style="top:760px;font-size:110px">KOI PATTERN</div>
<div id="w2" class="a c big" style="top:885px;font-size:110px"><span style="color:#e03131">100%</span> NAHI</div>
<div id="w3" class="a c big" style="top:1100px;font-size:120px;color:#16a35a">STOP-LOSS</div>
<div id="w4" class="a c big" style="top:1235px;font-size:80px">HAMESHA LAGAO</div>
<div id="e1" class="a c big" style="top:640px;font-size:84px;letter-spacing:6px">TRADE WITH</div>
<div id="e2" class="a c big" style="top:745px;font-size:108px;color:#f08c00">CAPTAIN PRAVIN</div>
<div id="e3" class="a c" style="top:950px"><span style="font:800 54px P;color:#ffffff;background:#16a35a;padding:14px 34px;border-radius:18px">FREE PDF: PEHLA COMMENT</span></div>
<div id="e4" class="a c" style="top:1090px;font:600 40px P;color:#5f6f66">Follow karo &middot; roz naya lesson</div>
<div id="cap" class="a c"></div>
<div id="foot" class="a c">Sirf education &middot; Financial advice nahi &middot; AI voice &middot; Koi pattern 100% nahi</div>
</div>
"""

JS = r"""
const D = DATA, SEG = D.seg, WT = D.wt;
const $ = id => document.getElementById(id);
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, m) => a + (b - a) * m;
const eo = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.pow(2, -10 * x);
const eio = x => x <= 0 ? 0 : x >= 1 ? 1 : x < .5 ? Math.pow(2, 20 * x - 10) / 2 : (2 - Math.pow(2, -20 * x + 10)) / 2;
const sp = x => x <= 0 ? 0 : 1 - (1 + 9 * x) * Math.exp(-9 * x);       // critically damped spring, no overshoot
const P = (t, a, d) => cl((t - a) / d);
const A = k => SEG[k - 1][0], B = k => SEG[k - 1][1];
const wa = (k, s) => { for (const w of WT[k - 1]) if (w[0].includes(s)) return w[1]; return A(k); };
const S = (id, o) => { const s = $(id).style; for (const k in o) s[k] = o[k]; };
const vis = (id, on) => { $(id).style.visibility = on ? 'visible' : 'hidden'; };
const mix = (c1, c2, m) => { const h = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
  const a = h(c1), b = h(c2); return 'rgb(' + a.map((v, i) => Math.round(lerp(v, b[i], m))).join(',') + ')'; };
const G = '#16a35a', R = '#e03131', Y = '#f08c00', WH = '#14201a', PAPER = '#f5efe2';

// slam-in / slide-out for a kinetic word
function word(id, t, a, b, dy = 70) {
  const i = eo(P(t, a, .3)), o = eio(P(t, b - .22, .22));
  if (t < a || t > b) { vis(id, false); return; }
  vis(id, true);
  S(id, {opacity: i * (1 - o), transform: `translateY(${(1 - i) * dy - o * dy}px) scale(${lerp(1.25, 1, i)})`,
         filter: `blur(${(1 - i) * 14 + o * 10}px)`});
}

// ------------- dot shapes (100 dots)
function along(pts, n, i) {
  const L = []; let tot = 0;
  for (let k = 0; k < pts.length - 1; k++) { const d = Math.hypot(pts[k+1][0]-pts[k][0], pts[k+1][1]-pts[k][1]); L.push(d); tot += d; }
  let s = tot * i / (n - 1);
  for (let k = 0; k < L.length; k++) { if (s <= L[k] || k == L.length - 1) { const m = L[k] ? s / L[k] : 0;
    return [lerp(pts[k][0], pts[k+1][0], m), lerp(pts[k][1], pts[k+1][1], m)]; } s -= L[k]; }
}
function rect(x0, y0, x1, y1, cols, rows, i) { return [lerp(x0, x1, (i % cols) / (cols - 1)), lerp(y0, y1, Math.floor(i / cols) / (rows - 1))]; }
const SH = {
  grid: i => [214 + 29 + (i % 10) * 66, 560 + 29 + Math.floor(i / 10) * 66],
  hammer: i => i < 36 ? rect(470, 730, 610, 850, 6, 6, i) : i < 44 ? [540, lerp(640, 715, (i - 36) / 7)] : [540, lerp(865, 1250, (i - 44) / 55)],
  doji: i => i < 40 ? [lerp(330, 750, i / 39), 960] : [540, lerp(700, 1260, (i - 40) / 59)],
  engulf: i => i < 30 ? rect(330, 860, 440, 1020, 5, 6, i) : i < 34 ? [385, lerp(800, 850, (i - 30) / 3)] :
               i < 96 ? rect(560, 760, 740, 1150, 6, 10, i - 34 + 0) : [650, lerp(1160, 1250, (i - 96) / 3)],
  hs: i => along([[90, 1240], [260, 920], [380, 1060], [540, 700], [700, 1060], [820, 920], [990, 1260]], 100, i),
  tri: i => i < 50 ? along([[140, 700], [940, 950]], 50, i) : along([[140, 1250], [940, 1000]], 50, i - 50),
  bars: i => { const g = Math.min(2, Math.floor(i / 34)), k = i - g * 34, n = g < 2 ? 34 : 32;
               return [171, 760 + g * 200 + (k / (n - 1) - .5) * 128]; },
};
const COL = {grid: i => G, hammer: i => G, doji: i => WH, engulf: i => i < 34 ? R : G, hs: i => WH, tri: i => Y,
             bars: i => [R, Y, G][Math.min(2, Math.floor(i / 34))]};

function seek(t) {
  const A2 = A(2), A3 = A(3), A4 = A(4), A5 = A(5), A6 = A(6), A7 = A(7), END = B(7) + .15;

  // ---------------- scene 1 + 2: candle -> page -> tile
  const g = sp(P(t, .05, .7)), m = eo(P(t, A2 - .05, .45)), k = eo(P(t, A2 + 1.15, .4));
  const cell = SH.grid(0);
  let w = lerp(lerp(90, 540, m), 58, k), h = lerp(lerp(360 * g, 960, m), 58, k);
  let cx = lerp(540, cell[0], k), cy = lerp(lerp(900, 930, m), cell[1], k);
  const col = k > 0 ? mix(PAPER, G, k) : mix(G, PAPER, m);
  if (t < A2 + 1.56) {
    vis('cb', true);
    S('cb', {left: cx - w / 2 + 'px', top: cy - h / 2 + 'px', width: w + 'px', height: h + 'px', background: col,
             borderRadius: lerp(lerp(6, 18, m), 8, k) + 'px'});
    const r = eo(P(t, A2 + .3, .45));
    S('pgimg', {clipPath: `inset(${(1 - r) * 100}% 0 0 0)`, opacity: cl(1 - k * 2.5)});
  } else vis('cb', false);
  const wk = (1 - m) * g;
  if (wk > .01) { vis('cw', true); S('cw', {left: '535px', top: 900 - 260 * wk + 'px', height: 520 * wk + 'px'}); } else vis('cw', false);

  word('h1', t, A(1) + .55, A2 - .05); word('h2', t, A(1) + .8, A2 - .05);
  const rk = wa(1, 'रुको');
  const sk = eo(P(t, rk - .08, .18));
  if (t > rk - .1 && t < A2 - .05) { vis('strike', true); S('strike', {width: 900 * sk + 'px', opacity: 1 - eio(P(t, A2 - .27, .22))}); } else vis('strike', false);
  $('h1').style.color = $('h2').style.color = t > rk - .05 ? R : WH;
  word('ruko', t, rk, A2 - .05, 50);

  // DAY counter + grid fill
  const g0 = A2 + 1.5, g1 = B(2) - .05;
  const fillT = i => g0 + (i / 99) * (g1 - g0) * Math.pow(i / 99, .35);
  let n = 1; for (let i = 0; i < 100; i++) if (t >= fillT(i)) n = i + 1;
  word('day', t, A2 + .2, A3 - .05); $('dayn').textContent = t < g0 ? 1 : n;
  word('dtag', t, A2 + .3, A3 - .05, 30);

  // ---------------- dots: grid -> pattern shapes -> bars
  const SW = [['grid', 0], ['hammer', wa(3, 'हैमर') - .1], ['doji', wa(3, 'डोजी') - .05], ['engulf', wa(3, 'एंगल्फिंग') - .05],
              ['hs', wa(3, 'हेड') - .05], ['tri', wa(3, 'ट्रायंगल') - .05], ['bars', A4 - .1]];
  let si = 0; for (let j = 0; j < SW.length; j++) if (t >= SW[j][1]) si = j;
  for (let i = 0; i < 100; i++) {
    const id = 'd' + i;
    if (t < fillT(i) || t > A5 + .2 || (i == 0 && t < A2 + 1.55)) { vis(id, false); continue; }
    vis(id, true);
    const cur = SW[si][0], prev = SW[Math.max(si - 1, 0)][0];
    const mm = si == 0 ? 1 : eio(P(t, SW[si][1] + (i % 25) * .004, .42));
    const p0 = SH[prev](i), p1 = SH[cur](i);
    const x = lerp(p0[0], p1[0], mm), y = lerp(p0[1], p1[1], mm);
    const sz = si == 0 ? 58 * eo(P(t, fillT(i), .14)) : (si == 1 ? lerp(58, 24, mm) : 24);
    let op = 1;
    const kc = [wa(4, 'स्टॉप'), wa(4, 'लॉट'), wa(4, 'रिस्क')];
    const gi = Math.min(2, Math.floor(i / 34));
    if (cur == 'bars' && t > kc[gi] + .05) op = 1 - P(t, kc[gi] + .05, .12);
    S(id, {opacity: op, width: sz + 'px', height: sz + 'px', borderRadius: (sz < 40 ? sz / 2 : 8) + 'px',
           transform: `translate(${x - sz / 2}px,${y - sz / 2}px)`, background: mm > .3 ? COL[cur](i) : COL[prev](i)});
  }
  word('ptag', t, A3 - .05, A4 - .1, 30);
  for (let j = 0; j < 5; j++) word('pw' + j, t, SW[j + 1][1], SW[j + 2][1], 80);

  // ---------------- scene 4: risk cards
  word('rm', t, A4 - .05, A5 - .05, 40);
  const kc = [wa(4, 'स्टॉप'), wa(4, 'लॉट'), wa(4, 'रिस्क')];
  for (let j = 0; j < 3; j++) {
    const id = 'k' + j, r = eo(P(t, kc[j] - .02, .35)), o = eio(P(t, A5 - .15 + j * .04, .35));
    if (t < kc[j] - .02 || o >= 1) { vis(id, false); continue; }
    vis(id, true);
    S(id, {width: 760 * r + 'px', opacity: 1 - o,
           transform: `translate(${o * (540 - 540)}px,${o * (900 - (760 + j * 200))}px) scale(${lerp(1, .35, o)})`});
  }

  // ---------------- scene 5: 3D page fan -> PDF
  const tp = wa(5, 'पीडीएफ') - .1, tf = wa(5, 'फ्री') - .05;
  const fin = eo(P(t, A5 - .1, .6)), cmp = eio(P(t, tp, .35));
  const fanOn = t > A5 - .1 && t < tp + .36;
  vis('fan', fanOn);
  if (fanOn) for (let j = 0; j < 9; j++) {
    const o = j - 4, s = fin * (1 - cmp);
    S('pg' + j, {zIndex: 10 - Math.abs(o), opacity: cl(fin * 1.5),
      transform: `translateX(${o * 86 * s}px) translateY(${(1 - fin) * 120}px) translateZ(${-Math.abs(o) * 90 * s}px) rotateY(${-o * 11 * s}deg) scale(${lerp(.4, 1, fin)}, ${lerp(1, .75, cmp) * lerp(.4, 1, fin)})`});
  }
  const ct = wa(5, 'पांच') - .05;
  if (t > A5 - .1 && t < tp + .3) { vis('cnt', true);
    const ci = eo(P(t, A5 - .1, .3)), co = eio(P(t, tp, .3));
    S('cnt', {opacity: ci * (1 - co), transform: `translateY(${(1 - ci) * 60 - co * 80}px)`, filter: `blur(${co * 10}px)`});
    $('cntn').textContent = Math.round(500 * eo(P(t, ct, 1.1)));
  } else vis('cnt', false);
  const pdOn = t >= tp + .35;
  vis('pdf', pdOn && t < A7 + .3);
  const fr = eo(P(t, tf, .2));
  vis('free', t >= tf && t < A7 + .3);
  S('free', {transform: `rotate(-12deg) scale(${lerp(2.4, 1, fr)})`, opacity: fr});
  const up = eio(P(t, A6 - .15, .5)), gone = eio(P(t, A7 - .15, .4));
  S('pdfg', {transform: `translateY(${lerp(0, -500, up) - gone * 500}px) scale(${lerp(1, .45, up)})`, opacity: 1 - gone,
             transformOrigin: '540px 930px'});
  if (pdOn && t < tp + .7) S('pdf', {transform: `scale(${lerp(1.04, 1, eo(P(t, tp + .35, .3)))})`});

  // ---------------- scene 6: comment box
  const pin = eo(P(t, A6 - .15, .5)), pcol = eio(P(t, A7 - .12, .35));
  if (t > A6 - .15 && pcol < 1) { vis('pan', true);
    S('pan', {transform: `translateY(${(1 - pin) * 1300}px) scaleY(${lerp(1, .012, pcol)})`,
              background: pcol > 0 ? mix('#ffffff', Y, pcol) : '#ffffff'});
  } else vis('pan', false);
  const ty = wa(6, 'लिखो') + .05, nt = t < ty ? 0 : Math.min(3, 1 + Math.floor((t - ty) / .17));
  const sent = ty + .75;
  $('typ').textContent = t < sent ? 'PDF'.slice(0, nt) : '';
  $('cur').style.opacity = (Math.floor(t * 2.5) % 2 == 0) ? 1 : 0;
  const sf = P(t, sent - .1, .3);
  S('snd', {background: nt == 3 && t < sent + .5 ? G : '#d5ddd8', transform: `scale(${1 - .12 * Math.sin(Math.PI * sf)})`});
  const r2 = eo(P(t, sent, .35));
  S('r2', {opacity: r2, transform: `translateY(${(1 - r2) * 40}px)`});
  const lk = wa(6, 'लिंक') - .05;
  S('r1', {borderColor: t > lk ? Y : 'transparent', background: t > lk ? '#f08c0018' : 'transparent'});
  word('lk', t, lk, A7 - .15, 20);

  // ---------------- scene 7: warning line + end title
  const lnOn = t > A7 + .2;
  vis('ln', lnOn && t < END + .5);
  if (lnOn) S('ln', {transform: `scaleX(${1 - eio(P(t, END, .4))})`});
  word('w1', t, A7 + .25, END, 50); word('w2', t, A7 + .5, END, 50);
  const stl = wa(7, 'स्टॉप') - .05;
  word('w3', t, stl, END, 50); word('w4', t, stl + .25, END, 50);
  word('e1', t, END + .25, 99, 60); word('e2', t, END + .4, 99, 60); word('e3', t, END + .7, 99, 40); word('e4', t, END + .9, 99, 30);

  // ---------------- captions (karaoke)
  let html = '';
  for (let c = 0; c < WT.length; c++) for (const gr of D.groups[c]) {
    if (t >= gr.a && t < gr.b) html = gr.w.map(w => `<span style="color:${t >= w[1] ? Y : WH}">${w[0]}</span>`).join('');
  }
  $('cap').innerHTML = html;
}
window.seek = seek;
seek(0);
"""


def build(folder):
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    voices = [load_wav(os.path.join(folder, "voice", f"{c['id']}.wav")) for c in s["chapters"]]
    seg, t = [], LEAD
    for v in voices:
        seg.append([round(t, 3), round(t + len(v) / SR, 3)])
        t += len(v) / SR + CH_GAP
    total = round(seg[-1][1] + TAIL, 2)
    wt = [word_times(c["text"], *seg[i]) for i, c in enumerate(s["chapters"])]
    groups = []
    for i, ws in enumerate(wt):
        gs, cur = [], []
        for w in ws:
            cur.append(w)
            if len(cur) >= 3 or w[0].endswith((",", "।", "?", "!")):
                gs.append(cur); cur = []
        if cur:
            gs.append(cur)
        out = []
        for g, grp in enumerate(gs):
            b = gs[g + 1][0][1] - .03 if g + 1 < len(gs) else grp[-1][2] + .25
            out.append({"a": grp[0][1] - .03, "b": b, "w": grp})
        groups.append(out)

    pm = os.path.join(folder, "pm")
    os.makedirs(os.path.join(pm, "assets"), exist_ok=True)
    days = ["DAY001/page1", "DAY012/page2", "DAY027/page3", "DAY045/page2", "DAY071/page2",
            "DAY058/page3", "DAY083/page2", "DAY094/page3", "DAY100/page1"]
    for d in days:
        dst = os.path.join(pm, "assets", "p_" + d.split("/")[0].lower() + ".jpg")
        if not os.path.exists(dst):
            Image.open(os.path.join(ROOT, "candlestick", "days", d + ".png")).convert("RGB").resize((540, 960)).save(dst, quality=90)
    pages = "".join(f'<div id="pg{j}" class="a pg"><img src="assets/p_{d.split("/")[0].lower()}.jpg"></div>'
                    for j, d in enumerate(days))
    dots = "".join(f'<div id="d{i}" class="a dot"></div>' for i in range(100))
    data = {"seg": seg, "wt": wt, "groups": groups, "total": total}
    fontdir = "file:///" + os.path.join(HERE, "fonts").replace("\\", "/")
    html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS.replace("FONTDIR", fontdir) +
            "</style></head><body>" + BODY.replace("%%DOTS%%", dots).replace("%%PAGES%%", pages) +
            "<script>" + JS.replace("const D = DATA", "const D = " + json.dumps(data, ensure_ascii=False)) + "</script></body></html>")
    open(os.path.join(pm, "index.html"), "w", encoding="utf-8").write(html)

    # ---- soundtrack + voice
    n = int(total * SR)
    mus, vo = np.zeros(n), np.zeros(n)
    for v, (a, b) in zip(voices, seg):
        place(vo, v, a, 1.0)
    mus += pad(total)
    beat = 0.5
    rise_at = seg[4][0] - 1.6
    for i in range(int(total / beat)):
        bt = i * beat
        if rise_at - .1 < bt < seg[4][0] - .05:
            continue                                         # drop the kick under the riser
        place(mus, kick(), bt, 0.55)
        place(mus, noise(0.05, 0.012), bt + beat / 2, 0.18)
    place(mus, riser(1.6), rise_at, 0.35)
    for k in range(1, 7):
        place(mus, hit(), seg[k][0] - 0.12, 0.5)
    tp = [w for w in wt[4] if "पीडीएफ" in w[0]][0][1]
    tf = [w for w in wt[4] if "फ्री" in w[0]][0][1]
    place(mus, hit(0.8), tf - 0.05, 0.8)
    ty = [w for w in wt[5] if "लिखो" in w[0]][0][1] + .05
    for j in range(3):
        place(mus, click(), ty + j * .17, 0.9)
    place(mus, click(), ty + .65, 1.2)
    for nm in ["डोजी", "एंगल्फिंग", "हेड", "ट्रायंगल"]:
        a = [w for w in wt[2] if nm in w[0]][0][1]
        place(mus, noise(0.25, 0.08, hp=False) * 0.6, a - .1, 0.35)
    # duck music under voice
    venv = np.convolve(np.abs(vo), np.ones(4800) / 4800, mode="same")
    duck = 1 - 0.45 * np.clip(venv / 0.03, 0, 1)
    fade = np.ones(n); fade[-int(0.6 * SR):] = np.linspace(1, 0, int(0.6 * SR))
    mixd = (mus * duck * 0.8 + vo * 1.0) * fade
    mixd /= max(1e-6, np.abs(mixd).max() / 0.92)
    with wave.open(os.path.join(pm, "audio.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mixd * 32767).astype(np.int16).tobytes())
    return pm, total, seg


def render(folder, check=False):
    from playwright.sync_api import sync_playwright
    pm, total, seg = build(folder)
    url = "file:///" + os.path.abspath(os.path.join(pm, "index.html")).replace("\\", "/")
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(url)
        pg.wait_for_timeout(800)
        if check:
            cd = os.path.join(pm, "check"); os.makedirs(cd, exist_ok=True)
            for f in os.listdir(cd):
                os.remove(os.path.join(cd, f))
            t = 0.25
            while t < total:
                pg.evaluate(f"seek({t:.3f})")
                pg.screenshot(path=os.path.join(cd, f"t{t:05.2f}.jpg"), type="jpeg", quality=70)
                t += 0.5
            br.close()
            print("check frames in", cd)
            return
        rate = FPS * SUB
        out = os.path.join(folder, "reel.mp4")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(rate),
                               "-i", "-", "-i", os.path.join(pm, "audio.wav"),
                               "-vf", f"tmix=frames={SUB},framestep={SUB},format=yuv420p",
                               "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                               "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
                              stdin=subprocess.PIPE)
        nf = int(total * rate)
        for i in range(nf):
            pg.evaluate(f"seek({i / rate:.4f})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=93))
            if i % 120 == 0:
                print(f"{i}/{nf}", flush=True)
        ff.stdin.close(); ff.wait()
        br.close()
        print("wrote", out, round(total, 2), "s")


if __name__ == "__main__":
    render(sys.argv[1], check="--check" in sys.argv)
