"""'Rassi bhi upar' reel: break-even stop loss (20 Dec 2026), light 'pm' design, line chart + mountain climber.
One line carries the whole film: price line -> mountain -> price line with SL at entry -> too-early SL -> comment pill.
Render helpers (parallel frames, ffmpeg) come from pm_reel_battery.py; music is a new plucked climb, 100 BPM.

  python tools/pm_reel_breakeven.py reels/<folder> [--check]     # full run also writes thumb.jpg
"""
import json, os, sys, wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pm_reel_battery as base  # noqa: E402
from pm_reel_pdf100 import SR, load_wav, word_times, kick, noise, hit, riser, click, place  # noqa: E402

GAPS = [0.3, 0.5, 0.45, 0.4, 0.45, 0.45]
LEAD, TAIL, BEAT = 0.3, 2.2, 0.6

CSS = base.BASE_CSS + r"""
#sv{left:0;top:0}
#sv text{font-family:P;font-weight:800;paint-order:stroke;stroke:#f7fcf9;stroke-width:12px;stroke-linejoin:round}
.op{left:150px;width:780px;height:112px;border-radius:30px;background:#fff;border:4px solid #d3e6da;font:800 42px P;
 line-height:104px;padding-left:34px;box-shadow:0 14px 34px #0f3a2418}
.op b{color:#16a35a;margin-right:24px}
"""

BODY = """
<div id="st"><div id="grid"></div>
<div id="brand" class="a c">TRADE WITH CAPTAIN PRAVIN</div>
<svg id="sv" class="a" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>
<div id="h1" class="a c big" style="top:270px;font-size:150px;color:#16a35a">PROFIT THA</div>
<div id="h1b" class="a c big" style="top:440px;font-size:100px;color:#e03131">PHIR BHI LOSS?</div>
<div id="t2" class="a c tag" style="top:245px">PRICE UPAR, SL NEECHE</div>
<div id="cnt" class="a c big" style="top:310px;font-size:190px"></div>
<div id="t3" class="a c tag" style="top:245px">PAHAD CHADHNE WALA</div>
<div id="h3" class="a c big" style="top:310px;font-size:118px">RASSI BHI<br><span style="color:#16a35a">UPAR</span></div>
<div id="t4" class="a c tag" style="top:245px">AB WAHI BAAT TRADE MEIN</div>
<div id="h4" class="a c big" style="top:330px;font-size:112px">SL <span style="color:#16a35a">ENTRY</span> PAR</div>
<div id="h4b" class="a c big" style="top:330px;font-size:138px;color:#16a35a">BREAK-EVEN</div>
<div id="t5" class="a c tag" style="top:245px">PRICE PALTA, TO BHI</div>
<div id="h5" class="a c big" style="top:320px;font-size:150px">LOSS &asymp; $0</div>
<div id="h5b" class="a c" style="top:1060px"><span style="font:800 42px P;color:#fff;background:#f08c00;padding:14px 32px;border-radius:18px">SPREAD + COMMISSION ALAG</span></div>
<div id="h6" class="a c big" style="top:310px;font-size:118px;color:#e03131">JALDI MAT<br>KARO</div>
<div id="t6" class="a c tag" style="top:245px">SIRF +$2 PAR SL KHISKAYA</div>
<div id="h7" class="a c big" style="top:300px;font-size:112px">TUM SL KAB<br><span style="color:#16a35a">KHISKATE</span> HO?</div>
<div id="o0" class="a op" style="top:660px"><b>A</b>Risk jitna profit hone par</div>
<div id="o1" class="a op" style="top:800px"><b>B</b>Naya higher low banne par</div>
<div id="o2" class="a op" style="top:940px"><b>C</b>Kabhi nahi</div>
<div id="pill" class="a">&#128172; <span id="pt"></span><i id="pc"></i></div>
<div id="e1" class="a c big" style="top:640px;font-size:84px;letter-spacing:6px">TRADE WITH</div>
<div id="e2" class="a c big" style="top:745px;font-size:108px;color:#f08c00">CAPTAIN PRAVIN</div>
<div id="e3" class="a c" style="top:950px"><span style="font:800 50px P;color:#fff;background:#16a35a;padding:14px 34px;border-radius:18px">PEHLE SAFETY, PHIR CHADHAI</span></div>
<div id="e4" class="a c" style="top:1090px;font:600 40px P;color:#5f6f66">Follow karo &middot; save karo</div>
<div id="cap" class="a c"></div>
<div id="foot" class="a c">Sirf education &middot; Financial advice nahi &middot; AI voice &middot; Example BUY trade</div>
</div>
"""

# easing + word() helpers are shared with the battery reel: everything before its "const L ="
JS = base.JS.split("const L = ")[0] + r"""
const N = 240;
const mk = w => { const o = []; for (let i = 0; i <= N; i++) { const u = i / N; let k = 0; while (k < w.length - 2 && u > w[k + 1][0]) k++;
  o.push(lerp(w[k][1], w[k + 1][1], cl((u - w[k][0]) / (w[k + 1][0] - w[k][0])))); } return o; };
const PA = mk([[0,0],[.07,1.6],[.12,.7],[.24,5],[.3,3.7],[.44,9],[.49,7.9],[.58,11],[.64,8.4],[.68,9.2],[.78,2],[.82,3.2],[.92,-7],[.95,-6],[1,-10]]);
const PM = mk([[0,-10],[.12,-5],[.18,-5.6],[.34,2],[.4,1.2],[.64,14],[.74,8.6],[.79,9.4],[1,-10]]);
const PB = mk([[0,0],[.07,1.4],[.12,.6],[.2,2.6],[.25,1.8],[.34,5.4],[.38,3.8],[.55,10],[.64,6],[.69,7],[.9,0],[1,0]]);
const PC = mk([[0,0],[.08,1],[.13,.3],[.24,2],[.34,0],[.44,3.4],[.5,2.4],[.68,9],[.74,7.6],[1,15]]);
const PF = mk([[0,0],[1,0]]);
const at = (p, u) => { const f = cl(u) * N, i = Math.min(N - 1, Math.floor(f)); return lerp(p[i], p[i + 1], f - i); };
const X = u => 90 + 900 * u;
let EY = 960, U = 22; const Yv = v => EY - v * U;
const poly = (p, a, b) => { let s = ''; const n = Math.max(2, Math.ceil((b - a) * N)); for (let i = 0; i <= n; i++) { const u = lerp(a, b, i / n); s += `${X(u).toFixed(1)},${Yv(at(p, u)).toFixed(1)} `; } return s; };
const line = (p, a, b, c, o = 1, x = '') => `<polyline points="${poly(p, a, b)}" fill="none" stroke="${c}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round" opacity="${o}" ${x}/>`;
const txt = (x, y, s, c, z, an = 'start', o = 1) => `<text x="${x}" y="${y}" fill="${c}" font-size="${z}" text-anchor="${an}" opacity="${o}">${s}</text>`;
const dash = (v, c, o, w = 6) => `<line x1="70" x2="1010" y1="${Yv(v)}" y2="${Yv(v)}" stroke="${c}" stroke-width="${w}" stroke-dasharray="22 14" opacity="${o}"/>`;
const dot = (u, p, c) => `<circle cx="${X(u)}" cy="${Yv(at(p, u))}" r="30" fill="${c}" opacity=".2"/><circle cx="${X(u)}" cy="${Yv(at(p, u))}" r="17" fill="${c}" stroke="#fff" stroke-width="5"/>`;
function man(x, y, s, k, o) {                                         // climber, k = step phase
  const a = Math.sin(k) * 10;
  return `<g transform="translate(${x} ${y}) scale(${s})" opacity="${o}" stroke="${INK}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none">
  <path d="M-8 -48 L${-18 - a} -24 L${-26 + a} 2 M-8 -48 L${12 + a} -30 L${14 - a} -2"/><path d="M-8 -48 L4 -92" stroke="${Y}" stroke-width="20"/>
  <path d="M4 -86 L${30 + a} ${-100 - a} L${46 + a} ${-118 - a}"/><path d="M4 -86 L${26 - a} -70"/>
  <circle cx="12" cy="-118" r="15" fill="#ffd9b0" stroke="none"/><path d="M-6 -120 a18 18 0 0 1 36 0 z" fill="${R}" stroke="none"/></g>`;
}

function seek(t) {
  const END = B(7) + .2, A2 = A(2), A3 = A(3), A4 = A(4), A5 = A(5), A6 = A(6), A7 = A(7);
  const turn = wa(2, 'पलटा') - .1, dead = wa(2, 'साफ़') + .05, rope = wa(3, 'रस्सी'), mv = wa(4, 'एंट्री') - .15, mv6 = wa(6, 'खिसकाया');
  const out6 = wa(6, 'झटका') + .2, go6 = wa(6, 'प्राइस') - .1;
  const toM = eio(P(t, A3 - .35, .5)), toB = eio(P(t, A4 - .4, .5)), toC = eio(P(t, A6 - .4, .5)), toF = eio(P(t, A7 - .35, .45));
  EY = lerp(lerp(960, 1010, toC), 1296, toF); U = lerp(lerp(22, 26, toC), 22, toF);
  let s = '';
  const mix2 = (a, b, m) => a.map((v, i) => lerp(v, b[i], m));
  const slLine = (v, g, o, lab) => dash(v, mix(R, G, g), o, 8) + txt(80, Yv(v) + 54, lab, mix(R, G, g), 42, 'start', o);
  const entry = o => dash(0, '#8fa398', o, 4) + txt(80, Yv(0) + 46, 'ENTRY', '#5f6f66', 34, 'start', o);
  const shake = t > dead && t < dead + .4 ? Math.sin((t - dead) * 70) * 14 * (1 - P(t, dead, .4)) : 0;
  let price = null;

  if (toM < 1) {                                                      // 1-2: profit, then loss
    const up = lerp(.34, .58, eo(P(t, -.05, 1.5))), e = t < turn ? up - .012 * (1 + Math.sin(t * 6)) * cl(t - A2 + .3) : lerp(.58, 1, eio(P(t, turn, dead - turn)));
    price = at(PA, e); const o = 1 - toM, so = eo(P(t, A2 - .1, .35));
    const sw = wa(2, 'स्टॉप'), pu = t > sw && t < turn ? Math.abs(Math.sin((t - sw) * 5)) : 0;
    s += entry(o) + slLine(-10, 0, o * Math.max(.35, so), t > sw ? 'SL ABHI BHI YAHIN' : 'SL');
    if (pu) s += `<line x1="70" x2="1010" y1="${Yv(-10)}" y2="${Yv(-10)}" stroke="${R}" stroke-width="${46 * pu}" opacity=".16" stroke-linecap="round"/>`;
    if (toM == 0) {
      s += line(PA, 0, Math.min(e, .58), G) + (e > .58 ? line(PA, .58, e, R) : '') + dot(e, PA, price >= 0 ? G : R);
      if (t < A2 - .1) s += txt(X(e), Yv(price) - 46, '+$' + Math.round(price), G, 64, 'middle');
      if (t > dead) { const b = eo(P(t, dead, .35)); s += `<circle cx="${X(1)}" cy="${Yv(-10)}" r="${30 + b * 90}" fill="none" stroke="${R}" stroke-width="${14 * (1 - b)}"/>`; }
    }
  }
  if (toM > 0 && toB < 1) {                                           // 3: the line is a mountain
    const p = mix2(PA, PM, toM), o = toM * (1 - toB), q = toB > 0 ? mix2(PM, PB, toB) : p, e = toB > 0 ? lerp(1, .06, toB) : 1;
    s += `<polygon points="${poly(q, 0, e)} ${X(e)},${Yv(-10)} ${X(0)},${Yv(-10)}" fill="#bfe5cd" opacity="${o}"/>`;
    s += line(q, 0, e, mix(toB > 0 ? G : R, G, toM));
    const k = P(t, A3 + .25, rope - A3 - .15), uc = lerp(.2, .56, eio(k * .5 + .25) * 0 + k), ua = lerp(.14, .53, eio(P(t, rope + .25, .45)));
    const ma = eo(P(t, A3, .3)) * (1 - cl(toB * 3));
    if (ma > 0) {
      const ax = X(ua), ay = Yv(at(PM, ua)), cx = X(uc), cy = Yv(at(PM, uc)), sag = 30 + 70 * Math.abs(uc - ua);
      s += `<path d="M${ax} ${ay - 34} Q${(ax + cx) / 2 + 20} ${(ay + cy) / 2 + sag} ${cx - 6} ${cy - 50}" fill="none" stroke="${R}" stroke-width="9" stroke-linecap="round" opacity="${ma}"/>`;
      s += `<g opacity="${ma}"><line x1="${ax}" x2="${ax}" y1="${ay + 12}" y2="${ay - 34}" stroke="${INK}" stroke-width="13" stroke-linecap="round"/><circle cx="${ax}" cy="${ay - 40}" r="15" fill="#fff" stroke="${INK}" stroke-width="8"/></g>`;
      s += man(cx, cy, 1.25, k < 1 ? t * 14 : 0, ma);
      const fx = X(.64), fy = Yv(14);
      s += `<g opacity="${ma}"><line x1="${fx}" x2="${fx}" y1="${fy}" y2="${fy - 70}" stroke="${INK}" stroke-width="7"/><path d="M${fx} ${fy - 70} l52 18 l-52 18 z" fill="${Y}"/></g>`;
    }
  }
  if (toB >= 1 && toC < 1) {                                          // 4-5: SL climbs to entry
    const top = wa(4, 'प्रॉफिट') + .45, e5 = P(t, wa(5, 'पलटे') - .1, .9), e = t < A5 ? lerp(.06, .55, eio(P(t, A4 + .05, top - A4))) : lerp(.55, .9, eio(e5));
    const m = eio(P(t, mv, .5)), o = 1 - toC, z = 1 - eio(P(t, A5 - .2, .25)), r1 = eo(P(t, wa(4, 'रिस्क') - .05, .35)) * z, r2 = eo(P(t, wa(4, 'प्रॉफिट'), .4)) * z;
    price = at(PB, e);
    s += `<rect x="690" width="280" y="${Yv(0)}" height="${220 * r1}" rx="16" fill="${R}" opacity="${.9 * r1}"/>` +
         `<rect x="690" width="280" y="${Yv(0) - 220 * r2}" height="${220 * r2}" rx="16" fill="${G}" opacity="${.9 * r2}"/>`;
    const w = (y, a, b, op) => `<g opacity="${op}"><text x="830" y="${y}" style="stroke:none" fill="#fff" font-size="40" text-anchor="middle">${a}</text><text x="830" y="${y + 64}" style="stroke:none" fill="#fff" font-size="66" text-anchor="middle">${b}</text></g>`;
    s += w(Yv(0) + 92, 'RISK', '$10', cl(r1 * 2 - 1)) + w(Yv(0) - 136, 'PROFIT', '$10', cl(r2 * 2 - 1));
    s += entry(o * (1 - m)) + slLine(lerp(-10, 0, m), m, o * eo(P(t, A4, .3)), m > .6 ? 'SL = ENTRY' : 'SL');
    s += line(PB, 0, Math.min(e, .55), G, o) + (e > .55 ? line(PB, .55, e, Y, o) : '');
    if (toC == 0) { s += dot(e, PB, Y); if (t > A5 - .1 && price >= .5) s += txt(X(e) + 34, Yv(price) - 34, '+$' + Math.max(0, Math.round(price)), G, 56);
      const b = eo(P(t, wa(5, 'पलटे') + .78, .4)); if (b > 0) s += `<circle cx="${X(.9)}" cy="${Yv(0)}" r="${24 + b * 70}" fill="none" stroke="${G}" stroke-width="${14 * (1 - b)}"/>` + txt(X(.9), Yv(0) - 50, '$0', INK, 76, 'middle', b); }
  }
  if (toC >= 1 || toF > 0) {                                          // 6: too early; then 7: the line opens into the pill
    const p = toF > 0 ? mix2(PC, PF, toF) : PC, o = 1 - toF, m = eio(P(t, mv6, .35));
    let e = lerp(.02, .24, eio(P(t, A6 + .1, mv6 - A6 - .2)));
    if (t > mv6 + .35) e = lerp(.24, .34, eio(P(t, mv6 + .4, out6 - mv6 - .4)));
    if (t > go6) e = lerp(.34, 1, eio(P(t, go6, 1.25)));
    if (toF == 0) s += entry(1 - m) + slLine(lerp(-10, 0, m), 0, 1, m > .6 ? 'SL = ENTRY' : 'SL');
    const pa = toF > 0 ? 1 : e;
    s += line(p, 0, Math.min(pa, .34), toF > 0 ? G : INK, 1) + (pa > .34 ? line(p, .34, pa, G, 1, toF > .9 ? '' : 'stroke-dasharray="4 26"') : '');
    if (toF == 0) {
      if (e <= .34) s += dot(e, PC, Y); else s += dot(e, PC, G);
      if (t > mv6 - .3 && e < .3) s += txt(X(e), Yv(at(PC, e)) - 48, '+$2', G, 56, 'middle');
      const b = eo(P(t, out6, .3));
      if (b > 0) { const x = X(.34), y = Yv(0), q = 26 * lerp(1.8, 1, b);
        s += `<circle cx="${x}" cy="${y}" r="${46 * lerp(1.6, 1, b)}" fill="${R}" opacity="${b}"/><path d="M${x - q * .7} ${y - q * .7} l${q * 1.4} ${q * 1.4} m0 ${-q * 1.4} l${-q * 1.4} ${q * 1.4}" stroke="#fff" stroke-width="11" stroke-linecap="round" opacity="${b}"/>` + txt(x, y + 112, 'TUM BAHAR', R, 52, 'middle', b); }
      const g = eo(P(t, go6 + .9, .35)); if (g > 0) s += txt(960, Yv(15) - 44, '+$15', G, 76, 'end', g);
    }
  }
  const pl = eio(P(t, A7 + .05, .35));
  vis('sv', pl < 1); $('sv').innerHTML = s; S('sv', {transform: `translateX(${shake}px)`});

  if (t < .3) { vis('h1', true); S('h1', {opacity: 1, filter: 'none', transform: `scale(${lerp(1.12, 1, eo(P(t, 0, .3)))})`}); }
  else word('h1', t, -1, A2 - .1);
  word('h1b', t, wa(1, 'फिर') - .1, A2 - .1, 40);
  word('t2', t, A2, A3 - .3, 30); word('cnt', t, A2 - .02, A3 - .3, 40);
  if (price !== null) { const v = Math.round(price); $('cnt').textContent = (v < 0 ? '-$' : '+$') + Math.abs(v); $('cnt').style.color = v < 0 ? R : G; }
  word('t3', t, A3, A4 - .25, 30); word('h3', t, rope - .05, A4 - .25);
  word('t4', t, A4 + .05, A5 - .1, 30); word('h4', t, mv, wa(4, 'यही', 1) - .05); word('h4b', t, wa(4, 'यही', 1) + .1, A5 - .1);
  word('t5', t, A5, A6 - .2, 30); word('h5', t, wa(5, 'लॉस') - .05, A6 - .2); word('h5b', t, wa(5, 'स्प्रेड') - .1, A6 - .2, 40);
  word('h6', t, A6 - .05, A7 - .15); word('t6', t, mv6 - .1, A7 - .15, 30);
  word('h7', t, A7, END); for (let i = 0; i < 3; i++) word('o' + i, t, A7 + .3 + i * .22, END, 50);
  const po = eio(P(t, END, .3)); vis('pill', pl > 0 && po < 1);
  const msg = 'Main A, B ya C ...', tt = wa(7, 'कमेंट') - .1, n = t < tt ? 0 : Math.min(msg.length, Math.floor((t - tt) / .05));
  S('pill', {opacity: cl(pl * 2) * (1 - po), clipPath: `inset(${50 * (1 - pl)}% 0 ${50 * (1 - pl)}% 0 round 60px)`});
  $('pt').textContent = msg.slice(0, n); $('pc').style.opacity = Math.floor(t * 2.5) % 2 ? 0 : 1;
  word('e1', t, END + .2, 99, 60); word('e2', t, END + .35, 99, 60); word('e3', t, END + .6, 99, 40); word('e4', t, END + .8, 99, 30);
  let html = '';
  for (let c = 0; c < WT.length; c++) for (const gr of D.groups[c])
    if (t >= gr.a && t < gr.b) html = gr.w.map(w => `<span style="color:${t >= w[1] ? Y : INK}">${w[0]}</span>`).join('');
  $('cap').innerHTML = html;
}
function cover() {
  seek(A(3) - .36);
  for (const id of ['t2', 'cnt', 'cap']) vis(id, false);
  for (const id of ['h1', 'h1b', 'h4b']) { vis(id, true); S(id, {opacity: 1, filter: 'none', transform: 'none'}); }
  S('h4b', {top: '1290px', fontSize: '128px'}); $('h4b').textContent = 'BREAK-EVEN?';
}
window.seek = seek; window.cover = cover; seek(0);
"""


def pluck(f, d=0.5):
    t = np.arange(int(d * SR)) / SR
    e = np.minimum(t / 0.003, 1) * np.exp(-t / 0.13)
    return (np.sin(2 * np.pi * f * t) + .45 * np.sin(4 * np.pi * f * t) + .2 * np.sin(6 * np.pi * f * t)) * e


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
        groups.append([{"a": g[0][1] - .03, "b": (gs[k + 1][0][1] - .03 if k + 1 < len(gs) else g[-1][2] + .2), "w": g}
                       for k, g in enumerate(gs)])
    pm = os.path.join(folder, "pm")
    os.makedirs(pm, exist_ok=True)
    fontdir = "file:///" + os.path.join(HERE, "fonts").replace("\\", "/")
    data = json.dumps({"seg": seg, "wt": wt, "groups": groups}, ensure_ascii=False)
    html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS.replace("FONTDIR", fontdir) + "</style></head><body>" +
            BODY + "<script>" + JS.replace("const D = DATA", "const D = " + data) + "</script></body></html>")
    open(os.path.join(pm, "index.html"), "w", encoding="utf-8").write(html)

    def at(c, word, k=0):
        return [w for w in wt[c - 1] if word in w[0]][k][1]
    n = int(total * SR)
    mus, vo = np.zeros(n), np.zeros(n)
    for v, (a, _) in zip(voices, seg):
        place(vo, v, a, 1.0)
    dead, back = at(2, "साफ़") + .05, seg[2][0] - .1
    chords = [(196.0, 246.94, 293.66, 392.0), (164.81, 196.0, 246.94, 329.63),
              (130.81, 164.81, 196.0, 261.63), (146.83, 185.0, 220.0, 293.66)]     # G Em C D, climbing arpeggio
    for i in range(int(total / (BEAT / 2))):
        bt = i * BEAT / 2
        if dead - .1 < bt < back:                                     # SL hit: the music stops
            continue
        ch = chords[(i // 8) % 4]
        place(mus, pluck(ch[i % 4] * (2 if i % 8 > 3 else 1)), bt, 0.13)
        if i % 2 == 0:
            place(mus, kick(), bt, 0.5)
        else:
            place(mus, noise(0.05, 0.012), bt, 0.16)
        if i % 8 == 0:
            place(mus, pluck(ch[0] / 2, 1.2), bt, 0.22)
    place(mus, hit(), 0.0, 0.6)
    place(mus, hit(0.8), dead, 0.95)
    for k in (2, 3, 5, 6):
        place(mus, hit(), seg[k][0] - .12, 0.4)
    for x in (at(3, "रस्सी") + .65, at(4, "एंट्री") + .3, at(6, "खिसकाया") + .3):
        place(mus, click(), x, 1.8)
    place(mus, hit(0.5), at(4, "यही", 1) + .1, 0.6)
    place(mus, hit(0.5), at(6, "झटका") + .2, 0.8)
    place(mus, riser(0.9), at(4, "एंट्री") - .6, 0.2)
    for k in range(3):
        place(mus, click(), seg[6][0] + .3 + k * .22, 1.3)
    venv = np.convolve(np.abs(vo), np.ones(4800) / 4800, mode="same")
    fade = np.ones(n); fade[-int(0.6 * SR):] = np.linspace(1, 0, int(0.6 * SR))
    mixd = (mus * (1 - 0.45 * np.clip(venv / 0.03, 0, 1)) * 0.8 + vo) * fade
    mixd /= max(1e-6, np.abs(mixd).max() / 0.92)
    with wave.open(os.path.join(pm, "audio.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mixd * 32767).astype(np.int16).tobytes())
    return pm, total


if __name__ == "__main__":
    base.build = build
    base.main(sys.argv[1], "--check" in sys.argv)
