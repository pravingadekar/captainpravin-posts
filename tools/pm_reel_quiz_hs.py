"""Quiz reel 'BUY ya SELL?' (Head & Shoulders neckline break) in the light 'pm' design of tools/pm_reel_pdf100.py
(16 Dec 2026). Same prompt-motion showreel method: one concept, every shot made out of the last (opening candle ->
chart -> neckline -> question buttons -> countdown ring -> answer -> SL/target -> WAIT variant -> comment CTA ->
end title), every style computed from time in window.seek(t), soundtrack written in code, motion-blur render.

  python tools/pm_reel_quiz_hs.py reels/<folder> [--check]

Needs <folder>/script.json c1..c8 and voice/c1..c8.wav (tools/reel_voice_sarvam.py).
"""
import json, os, subprocess, sys, wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pm_reel_pdf100 import (SR, FPS, SUB, load_wav, word_times, kick, noise, hit, riser, click, pad,  # noqa: E402
                            place)

GAPS = [0.3, 0.3, 0.3, 0.2, 0.55, 0.3, 0.3]      # after c1..c7 (a breath after the countdown)
LEAD, TAIL = 0.35, 2.3

# ---- chart: 25 candles, H&S top, neckline 115, breakdown candle 24
KEYS = [(0, 96), (5, 131), (8, 116), (13, 151), (16, 116), (20, 133), (23, 117)]
NECK, SLP, P0, P1 = 115.0, 136.0, 72.0, 156.0
Y0, Y1 = 1180.0, 560.0                            # price P0 -> y Y0, P1 -> Y1


def candles():
    rng = np.random.default_rng(16)
    closes = []
    for i in range(24):
        for (a, pa), (b, pb) in zip(KEYS, KEYS[1:]):
            if a <= i <= b:
                closes.append(pa + (pb - pa) * (i - a) / (b - a) + rng.uniform(-2.2, 2.2))
                break
    out, prev = [], 94.0
    for c in closes:
        o = prev
        h = max(o, c) + rng.uniform(1.0, 3.5)
        l = min(o, c) - rng.uniform(1.0, 3.5)
        out.append([round(o, 2), round(h, 2), round(l, 2), round(c, 2)])
        prev = c
    o = prev
    out.append([round(o, 2), round(o + 1.5, 2), 101.0, 103.5])          # breakdown: closes well below the neckline
    return out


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
 linear-gradient(90deg,#16a35a14 2px,transparent 2px);background-size:120px 120px}
.a{position:absolute;will-change:transform,opacity}
.c{left:0;width:1080px;text-align:center}
#brand{top:150px;font:600 30px P;letter-spacing:8px;color:#5f6f66}
#foot{top:1845px;font:500 27px P;color:#6b7a72}
.big{font-weight:800;line-height:1;letter-spacing:-2px}
.tag{font:600 34px P;letter-spacing:6px;color:#5f6f66}
#ch{left:0;top:0;width:1080px;height:1920px}
.wk{width:4px;border-radius:2px}
.bd{border-radius:4px}
.hl{left:0;height:0;border-top:6px dashed #14201a}
.lb{font:800 34px P;letter-spacing:1px;white-space:nowrap;text-shadow:0 0 6px #fff,0 0 12px #fff}
.btn{top:1236px;width:400px;height:120px;border-radius:60px;font:800 70px P;line-height:108px;text-align:center;
 border:6px solid;background:#ffffff;box-shadow:0 14px 34px #0f3a2418}
#ring{left:390px;top:620px;width:300px;height:300px;border-radius:50%;background:#ffffff;
 box-shadow:0 20px 50px #0f3a2430;font:800 190px P;line-height:300px;text-align:center;color:#f08c00}
#ring svg{position:absolute;left:0;top:0}
.ar{width:8px;background:#f08c00;border-radius:4px}
#pill{top:1236px;left:110px;width:860px;height:120px;border-radius:60px;background:#ffffff;border:3px solid #d3e6da;
 box-shadow:0 14px 34px #0f3a2418;font:700 52px P;line-height:114px;padding-left:44px;white-space:nowrap}
#pill i{display:inline-block;width:5px;height:56px;background:#16a35a;vertical-align:-10px;margin-left:4px}
#cap{top:1440px;font:700 64px 'Nirmala UI',P;text-shadow:0 0 6px #fff,0 0 16px #fff,0 0 3px #fff}
#cap span{margin:0 8px}
"""

BODY = """
<div id="st"><div id="grid"></div>
<div id="brand" class="a c">TRADE WITH CAPTAIN PRAVIN</div>
<div id="ch" class="a">
 <div id="neck" class="a hl"></div><div id="neckl" class="a lb">NECKLINE</div>
 <div id="sl" class="a hl" style="border-top-color:#e03131"></div><div id="sll" class="a lb" style="color:#e03131">SL</div>
 %%CANDLES%%
 <div id="a1" class="a ar"></div><div id="a2" class="a ar"></div>
 <div id="a1l" class="a lb" style="color:#f08c00">H</div><div id="a2l" class="a lb" style="color:#f08c00">TARGET</div>
 <div id="lls" class="a lb">LEFT<br>SHOULDER</div><div id="lhd" class="a lb">HEAD</div><div id="lrs" class="a lb">RIGHT<br>SHOULDER</div>
 <div id="ring0" class="a" style="left:0;top:0"></div>
</div>
<div id="t1" class="a c tag" style="top:235px">YE CHART DEKHO</div>
<div id="q" class="a c big" style="top:290px;font-size:150px"><span style="color:#16a35a">BUY</span> <span style="font-size:90px">ya</span> <span style="color:#e03131">SELL?</span></div>
<div id="t3" class="a c tag" style="top:235px">NECKLINE KE NEECHE CLOSE</div>
<div id="q3" class="a c big" style="top:290px;font-size:130px;color:#f08c00">SOCHO!</div>
<div id="t5" class="a c tag" style="top:235px">HEAD &amp; SHOULDERS</div>
<div id="ans" class="a c big" style="top:280px;font-size:200px;color:#e03131">SELL</div>
<div id="t6" class="a c big" style="top:300px;font-size:110px"><span style="color:#e03131">SL</span> + <span style="color:#f08c00">TARGET</span></div>
<div id="t7" class="a c tag" style="top:235px">CLOSE NECKLINE KE UPAR?</div>
<div id="wt" class="a c big" style="top:280px;font-size:200px;color:#f08c00">WAIT</div>
<div id="t8" class="a c big" style="top:300px;font-size:120px">TUMHARA JAWAB?</div>
<div id="bb" class="a btn" style="left:110px;border-color:#16a35a;color:#16a35a">BUY</div>
<div id="bs" class="a btn" style="left:570px;border-color:#e03131;color:#e03131">SELL</div>
<div id="ring" class="a"><svg width="300" height="300"><circle cx="150" cy="150" r="138" fill="none" stroke="#e6efe9" stroke-width="16"/>
 <circle id="arc" cx="150" cy="150" r="138" fill="none" stroke="#f08c00" stroke-width="16" stroke-linecap="round"
 stroke-dasharray="867" stroke-dashoffset="0" transform="rotate(-90 150 150)"/></svg><span id="rn">3</span></div>
<div id="pill" class="a">&#128172; <span id="pt"></span><i id="pc"></i></div>
<div id="e1" class="a c big" style="top:640px;font-size:84px;letter-spacing:6px">TRADE WITH</div>
<div id="e2" class="a c big" style="top:745px;font-size:108px;color:#f08c00">CAPTAIN PRAVIN</div>
<div id="e3" class="a c" style="top:950px"><span style="font:800 54px P;color:#fff;background:#16a35a;padding:14px 34px;border-radius:18px">ROZ EK NAYA QUIZ</span></div>
<div id="e4" class="a c" style="top:1090px;font:600 40px P;color:#5f6f66">Follow karo &middot; save karo</div>
<div id="cap" class="a c"></div>
<div id="foot" class="a c">Sirf education &middot; Financial advice nahi &middot; AI voice &middot; Example chart</div>
</div>
"""

JS = r"""
const D = DATA, SEG = D.seg, WT = D.wt, CD = D.candles;
const $ = id => document.getElementById(id);
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, m) => a + (b - a) * m;
const eo = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.pow(2, -10 * x);
const eio = x => x <= 0 ? 0 : x >= 1 ? 1 : x < .5 ? Math.pow(2, 20 * x - 10) / 2 : (2 - Math.pow(2, -20 * x + 10)) / 2;
const sp = x => x <= 0 ? 0 : 1 - (1 + 9 * x) * Math.exp(-9 * x);
const P = (t, a, d) => cl((t - a) / d);
const A = k => SEG[k - 1][0], B = k => SEG[k - 1][1];
const wa = (k, s) => { for (const w of WT[k - 1]) if (w[0].includes(s)) return w[1]; return A(k); };
const S = (id, o) => { const s = $(id).style; for (const k in o) s[k] = o[k]; };
const vis = (id, on) => { $(id).style.visibility = on ? 'visible' : 'hidden'; };
const G = '#16a35a', R = '#e03131', Y = '#f08c00', INK = '#14201a';
const py = p => D.Y0 + (p - D.P0) / (D.P1 - D.P0) * (D.Y1 - D.Y0);
const cx = i => 128 + i * 34.5;
const N = CD.length;

function word(id, t, a, b, dy = 70) {
  const i = eo(P(t, a, .3)), o = eio(P(t, b - .22, .22));
  if (t < a || t > b) { vis(id, false); return; }
  vis(id, true);
  S(id, {opacity: i * (1 - o), transform: `translateY(${(1 - i) * dy - o * dy}px) scale(${lerp(1.25, 1, i)})`,
         filter: `blur(${(1 - i) * 14 + o * 10}px)`});
}
function hline(id, t, a, x0, x1, p, out) {
  if (t < a || t > out) { vis(id, false); return 0; }
  vis(id, true);
  const m = eo(P(t, a, .45)), o = 1 - P(t, out - .2, .2);
  S(id, {left: x0 + 'px', top: py(p) - 3 + 'px', width: (x1 - x0) * m + 'px', opacity: o});
  return m * o;
}
function label(id, t, a, out, x, y, dy = 20) {
  if (t < a || t > out) { vis(id, false); return; }
  vis(id, true);
  const m = eo(P(t, a, .3)), o = 1 - P(t, out - .2, .2);
  S(id, {left: x + 'px', top: y + 'px', opacity: m * o, transform: `translateY(${(1 - m) * dy}px)`});
}

function seek(t) {
  const A2 = A(2), A3 = A(3), A4 = A(4), A5 = A(5), A6 = A(6), A7 = A(7), A8 = A(8), END = B(8) + .15;
  const tRed = wa(3, 'लाल') - .1, tWait = wa(7, 'ऊपर') - .1;
  const chartOut = END;

  // ---- candle appear times: 0 is the opener, 1-4 during c1, 5-23 during c2, 24 on "लाल"
  const app = i => i == 0 ? 0 : i <= 4 ? A(1) + .5 + (i - 1) * .3 : i <= 23 ? A2 + (i - 5) / 18 * (B(2) - A2 + .1) : tRed;
  const dim = 1 - .7 * eio(P(t, A4 - .1, .25)) * (1 - eio(P(t, A5 - .1, .25)));
  const gone = eio(P(t, chartOut, .35));
  S('ch', {opacity: dim * (1 - gone), transform: `translateY(${-gone * 60}px)`});
  const mw = eio(P(t, tWait, .45)) * (1 - eio(P(t, A8, .35)));      // WAIT variant of candle 24
  for (let i = 0; i < N; i++) {
    let [o, h, l, c] = CD[i];
    if (i == N - 1) { c = lerp(c, 117.6, mw); l = lerp(l, 111.5, mw); h = lerp(h, 120.5, mw); }
    const bi = 'b' + i, wi = 'w' + i;
    if (t < app(i)) { vis(bi, false); vis(wi, false); continue; }
    vis(bi, true); vis(wi, true);
    const g = i == 0 ? 1 : eo(P(t, app(i), .28));
    const cc = lerp(o, c, g), hh = lerp(Math.max(o, cc), h, g), ll = lerp(Math.min(o, cc), l, g);
    const col = c >= o ? G : R;
    let x = cx(i), w = 24, top = py(Math.max(o, cc)), hb = Math.max(4, Math.abs(py(o) - py(cc)));
    let wtop = py(hh), wh = py(ll) - py(hh);
    if (i == 0) {                                                   // opener: big centre candle shrinks into candle 0
      const m = eio(P(t, A(1) + .05, .5)), gg = sp(P(t, 0, .45));
      x = lerp(540, x, m); w = lerp(90, 24, m);
      const bc = lerp(900, (py(o) + py(c)) / 2, m), bh = lerp(330 * gg, hb, m);
      top = bc - bh / 2; hb = bh;
      const wc = lerp(900, (py(h) + py(l)) / 2, m), whh = lerp(520 * gg, py(l) - py(h), m);
      wtop = wc - whh / 2; wh = whh;
    }
    S(bi, {left: x - w / 2 + 'px', top: top + 'px', width: w + 'px', height: hb + 'px', background: col});
    S(wi, {left: x - 2 + 'px', top: wtop + 'px', height: wh + 'px', background: col});
  }
  // neckline, SL, target
  const nk = hline('neck', t, A3 - .05, cx(5), cx(N - 1) + 70, D.NECK, chartOut);
  label('neckl', t, A3 + .25, chartOut, cx(5), py(D.NECK) + 14, 14);
  hline('sl', t, wa(6, 'स्टॉप') - .05, cx(17), cx(N - 1) + 70, D.SLP, A7 - .05);
  label('sll', t, wa(6, 'स्टॉप') + .25, A7 - .05, cx(N - 1) + 22, py(D.SLP) + 10, 14);
  const ta = wa(6, 'टारगेट') - .05, x1 = cx(13) + 36, x2 = cx(N - 1) + 52;
  const tg = D.NECK - (CD[13][1] - D.NECK);
  const a1 = eo(P(t, ta, .4)), a2 = eo(P(t, ta + .6, .45));
  const ao = 1 - P(t, A7 - .25, .2);
  if (t > ta && t < A7 - .05) { vis('a1', true); vis('a1l', true);
    S('a1', {left: x1 + 'px', top: py(CD[13][1]) + 'px', height: (py(D.NECK) - py(CD[13][1])) * a1 + 'px', opacity: ao});
    S('a1l', {left: x1 + 16 + 'px', top: (py(CD[13][1]) + py(D.NECK)) / 2 - 20 + 'px', opacity: a1 * ao});
  } else { vis('a1', false); vis('a1l', false); }
  if (t > ta + .6 && t < A7 - .05) { vis('a2', true); vis('a2l', true);
    S('a2', {left: x2 + 'px', top: py(D.NECK) + 'px', height: (py(tg) - py(D.NECK)) * a2 + 'px', opacity: ao});
    S('a2l', {left: x2 - 150 + 'px', top: py(tg) + 8 + 'px', opacity: a2 * ao});
  } else { vis('a2', false); vis('a2l', false); }
  const lp = wa(5, 'हेड') - .1;
  label('lls', t, lp, A7 - .05, cx(5) - 90, py(CD[5][1]) - 92);
  label('lhd', t, lp + .15, A7 - .05, cx(13) - 52, py(CD[13][1]) - 56);
  label('lrs', t, lp + .3, A7 - .05, cx(20) - 70, py(CD[20][1]) - 92);

  // ---- headings
  word('t1', t, A(1) + .05, A2 + 1.2, 30); word('q', t, A(1) + .1, A3 - .05);
  word('t3', t, A3 + .1, A4 - .05, 30); word('q3', t, wa(3, 'सोचो') - .1, A4 - .05);
  word('t5', t, A5 + .2, A6 - .05, 30); word('ans', t, wa(5, 'सेल') - .1, A6 - .05, 50);
  word('t6', t, A6, A7 - .05);
  word('t7', t, A7 + .1, A8 - .05, 30); word('wt', t, tWait + .1, A8 - .05, 50);
  word('t8', t, A8, END);

  // ---- buttons
  const bIn = eo(P(t, A(1) + .35, .35)), bOut = eio(P(t, A6 - .1, .3));
  const sOn = eo(P(t, wa(5, 'सेल') - .1, .25));
  if (t > A(1) + .35 && bOut < 1) {
    vis('bb', true); vis('bs', true);
    S('bb', {opacity: bIn * (1 - bOut) * lerp(1, .3, sOn), transform: `translateY(${(1 - bIn) * 160}px) scale(${1 - .3 * bOut})`});
    S('bs', {opacity: bIn * (1 - bOut), transform: `translateY(${(1 - bIn) * 160}px) scale(${lerp(1, 1.08, sOn) * (1 - .3 * bOut)})`,
             background: sOn > .5 ? R : '#ffffff', color: sOn > .5 ? '#ffffff' : R});
  } else { vis('bb', false); vis('bs', false); }

  // ---- countdown ring (3-2-1 on the spoken words)
  const nums = [wa(4, 'तीन'), wa(4, 'दो'), wa(4, 'एक')];
  const rOn = t > nums[0] - .15 && t < A5 - .05;
  vis('ring', rOn);
  if (rOn) {
    const ri = eo(P(t, nums[0] - .15, .3)), ro = eio(P(t, A5 - .3, .25));
    let k = 0; for (let j = 0; j < 3; j++) if (t >= nums[j]) k = j;
    $('rn').textContent = 3 - k;
    const pulse = 1 + .12 * (1 - eo(P(t, nums[k], .3)));
    S('ring', {opacity: ri * (1 - ro), transform: `scale(${lerp(.6, 1, ri) * pulse * lerp(1, .6, ro)})`});
    $('arc').setAttribute('stroke-dashoffset', 867 * cl((t - nums[0]) / (A5 - .1 - nums[0])));
  }

  // ---- comment pill (CTA)
  const pi = eo(P(t, A8 + .2, .35)), po = eio(P(t, END, .3));
  if (t > A8 + .2 && po < 1) { vis('pill', true);
    S('pill', {opacity: pi * (1 - po), transform: `translateY(${(1 - pi) * 160}px)`});
    const msg = 'BUY ya SELL? ...', tt = wa(8, 'लिखो');
    const n = t < tt ? 0 : Math.min(msg.length, Math.floor((t - tt) / .07));
    $('pt').textContent = msg.slice(0, n); $('pc').style.opacity = Math.floor(t * 2.5) % 2 ? 0 : 1;
  } else vis('pill', false);

  word('e1', t, END + .25, 99, 60); word('e2', t, END + .4, 99, 60); word('e3', t, END + .7, 99, 40); word('e4', t, END + .9, 99, 30);

  let html = '';
  for (let c = 0; c < WT.length; c++) for (const gr of D.groups[c])
    if (t >= gr.a && t < gr.b) html = gr.w.map(w => `<span style="color:${t >= w[1] ? Y : INK}">${w[0]}</span>`).join('');
  $('cap').innerHTML = html;
}
window.seek = seek;
seek(0);
"""


def build(folder):
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    voices = [load_wav(os.path.join(folder, "voice", f"{c['id']}.wav")) for c in s["chapters"]]
    seg, t = [], LEAD
    for i, v in enumerate(voices):
        seg.append([round(t, 3), round(t + len(v) / SR, 3)])
        t += len(v) / SR + (GAPS[i] if i < len(GAPS) else 0)
    total = round(seg[-1][1] + TAIL, 2)
    wt = [word_times(c["text"], *seg[i]) for i, c in enumerate(s["chapters"])]
    groups = []
    for ws in wt:
        gs, cur = [], []
        for w in ws:
            cur.append(w)
            if len(cur) >= 3 or w[0].endswith((",", "।", "?", "!")):
                gs.append(cur); cur = []
        if cur:
            gs.append(cur)
        groups.append([{"a": g[0][1] - .03, "b": (gs[k + 1][0][1] - .03 if k + 1 < len(gs) else g[-1][2] + .25), "w": g}
                       for k, g in enumerate(gs)])
    cd = candles()
    pm = os.path.join(folder, "pm")
    os.makedirs(pm, exist_ok=True)
    cnd = "".join(f'<div id="w{i}" class="a wk"></div><div id="b{i}" class="a bd"></div>' for i in range(len(cd)))
    data = {"seg": seg, "wt": wt, "groups": groups, "candles": cd, "NECK": NECK, "SLP": SLP,
            "P0": P0, "P1": P1, "Y0": Y0, "Y1": Y1}
    fontdir = "file:///" + os.path.join(HERE, "fonts").replace("\\", "/")
    html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS.replace("FONTDIR", fontdir) +
            "</style></head><body>" + BODY.replace("%%CANDLES%%", cnd) +
            "<script>" + JS.replace("const D = DATA", "const D = " + json.dumps(data, ensure_ascii=False)) +
            "</script></body></html>")
    open(os.path.join(pm, "index.html"), "w", encoding="utf-8").write(html)

    # ---- audio
    n = int(total * SR)
    mus, vo = np.zeros(n), np.zeros(n)
    for v, (a, b) in zip(voices, seg):
        place(vo, v, a, 1.0)
    mus += pad(total)
    rise_at = seg[4][0] - 1.4
    quiet = (seg[3][0] - .2, seg[4][0] - .05)                         # no kick under countdown + riser
    for i in range(int(total / .5)):
        bt = i * .5
        if quiet[0] < bt < quiet[1]:
            continue
        place(mus, kick(), bt, 0.55)
        place(mus, noise(0.05, 0.012), bt + .25, 0.18)
    place(mus, riser(1.4), rise_at, 0.3)
    for k in (1, 2, 4, 5, 6, 7):
        place(mus, hit(), seg[k][0] - 0.12, 0.45)
    for nm in ("तीन", "दो", "एक"):
        a = [w for w in wt[3] if nm in w[0]][0][1]
        place(mus, click(), a - .02, 1.6)
        place(mus, kick(), a - .02, 0.5)
    ans = [w for w in wt[4] if "सेल" in w[0]][0][1]
    place(mus, hit(0.8), ans - .08, 0.9)
    red = [w for w in wt[2] if "लाल" in w[0]][0][1]
    place(mus, hit(0.5), red - .05, 0.5)
    venv = np.convolve(np.abs(vo), np.ones(4800) / 4800, mode="same")
    duck = 1 - 0.45 * np.clip(venv / 0.03, 0, 1)
    fade = np.ones(n); fade[-int(0.6 * SR):] = np.linspace(1, 0, int(0.6 * SR))
    mixd = (mus * duck * 0.8 + vo) * fade
    mixd /= max(1e-6, np.abs(mixd).max() / 0.92)
    with wave.open(os.path.join(pm, "audio.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mixd * 32767).astype(np.int16).tobytes())
    return pm, total


def render(folder, check=False, out_name="reel.mp4"):
    from playwright.sync_api import sync_playwright
    pm, total = build(folder)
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
            print("check frames in", cd, "total", total)
            return
        rate = FPS * SUB
        out = os.path.join(folder, out_name)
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
        ff.stdin.close(); ff.wait()
        br.close()
        print("wrote", out, total, "s")


if __name__ == "__main__":
    render(sys.argv[1], check="--check" in sys.argv)
