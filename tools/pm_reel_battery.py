"""'Din ki battery' reel: daily loss limit (19 Dec 2026), light 'pm' design of tools/pm_reel_pdf100.py.
One concept, every shot made out of the last: red candle -> loss bars (1,1,1,2,4,8 = 17%) -> first three bars become
battery cells -> cells drop out -> battery collapses to a baseline -> recovery columns -> baseline opens back into a
charging battery -> comment pill -> end title. All styles computed from time in window.seek(t).

  python tools/pm_reel_battery.py reels/<folder> [--check]     # full run also writes thumb.jpg

Frames are captured by several browser processes into a temp folder, then joined in order by ffmpeg.
"""
import json, os, subprocess, sys, tempfile, wave
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pm_reel_pdf100 import (SR, FPS, SUB, load_wav, word_times, kick, noise, hit, riser, click, pad,  # noqa: E402
                            place)
from pm_reel_quiz_hs import CSS as BASE_CSS  # noqa: E402

GAPS = [0.25, 0.45, 0.25, 0.3, 0.45, 0.35, 0.3]
LEAD, TAIL, WORKERS = 0.3, 2.2, 4

CSS = BASE_CSS + r"""
.k{display:flex;align-items:center;justify-content:center;color:#fff;font:800 60px P;overflow:visible}
.pl{font:800 40px P;width:160px;text-align:center;color:#e03131}
#bat{border:16px solid #14201a;background:#ffffffb0;box-shadow:0 24px 60px #0f3a2420}
#nub{background:#14201a;border-radius:0 18px 18px 0}
#btn{left:240px;top:1180px;width:600px;height:130px;border-radius:65px;background:#e03131;color:#fff;font:800 58px P;
 line-height:130px;text-align:center;box-shadow:0 18px 40px #e0313140}
#cnt{top:300px;font-size:190px;color:#e03131}
.col{border-radius:14px 14px 0 0}
.cl{font:800 52px P;width:260px;text-align:center}
.cs{font:600 32px P;width:260px;text-align:center;color:#5f6f66}
"""

BODY = """
<div id="st"><div id="grid"></div>
<div id="brand" class="a c">TRADE WITH CAPTAIN PRAVIN</div>
<div id="wick" class="a" style="background:#e03131;width:12px;border-radius:6px"></div>
<div id="nub" class="a"></div><div id="bat" class="a"></div>
%%K%%
<div id="bolt" class="a" style="left:440px;top:780px"><svg width="200" height="200" viewBox="0 0 24 24"><path d="M13 1 4 14h6l-1 9 10-14h-7z" fill="#fff" stroke="#14201a" stroke-width="1.4" stroke-linejoin="round"/></svg></div>
<div id="h1" class="a c big" style="top:270px;font-size:170px;color:#e03131">LOSS</div>
<div id="h1b" class="a c big" style="top:455px;font-size:84px">TURANT NAYA TRADE?</div>
<div id="btn" class="a">NAYA TRADE</div>
<div id="t2" class="a c tag" style="top:235px">GUSSE MEIN LOT DOUBLE</div>
<div id="cnt" class="a c big"></div>
<div id="t3" class="a c tag" style="top:265px">DIN KI BATTERY</div>
<div id="h3" class="a c big" style="top:330px;font-size:112px">DAILY LOSS<br>LIMIT</div>
<div id="t4" class="a c tag" style="top:265px">3 LOSS = 3% = BAS</div>
<div id="h4" class="a c big" style="top:330px;font-size:100px">1 TRADE<br><span style="color:#16a35a">1% RISK</span></div>
<div id="h5" class="a c big" style="top:270px;font-size:210px;color:#e03131">STOP</div>
<div id="h5b" class="a c big" style="top:500px;font-size:74px">CHART BAND</div>
<div id="t6" class="a c tag" style="top:235px">LOSS BHARNE KO KITNA?</div>
<div id="h6" class="a c big" style="top:295px;font-size:100px">RECOVERY</div>
<div id="base" class="a" style="background:#14201a;border-radius:8px"></div>
%%COLS%%
<div id="t7" class="a c tag" style="top:265px">KAL</div>
<div id="h7" class="a c big" style="top:330px;font-size:120px;color:#16a35a">FULL CHARGE</div>
<div id="h8" class="a c big" style="top:330px;font-size:92px">TUM KITNE<br>LOSS PE <span style="color:#e03131">RUKTE</span> HO?</div>
<div id="qm" class="a c big" style="top:640px;font-size:480px;color:#f08c00">?</div>
<div id="pill" class="a">&#128172; <span id="pt"></span><i id="pc"></i></div>
<div id="e1" class="a c big" style="top:640px;font-size:84px;letter-spacing:6px">TRADE WITH</div>
<div id="e2" class="a c big" style="top:745px;font-size:108px;color:#f08c00">CAPTAIN PRAVIN</div>
<div id="e3" class="a c" style="top:950px"><span style="font:800 50px P;color:#fff;background:#16a35a;padding:14px 34px;border-radius:18px">PEHLE RISK, PHIR TRADE</span></div>
<div id="e4" class="a c" style="top:1090px;font:600 40px P;color:#5f6f66">Follow karo &middot; save karo</div>
<div id="cap" class="a c"></div>
<div id="foot" class="a c">Sirf education &middot; Financial advice nahi &middot; AI voice &middot; Example numbers</div>
</div>
"""

JS = r"""
const D = DATA, SEG = D.seg, WT = D.wt, $ = id => document.getElementById(id);
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, m) => a + (b - a) * m;
const eo = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.pow(2, -10 * x);
const eio = x => x <= 0 ? 0 : x >= 1 ? 1 : x < .5 ? Math.pow(2, 20 * x - 10) / 2 : (2 - Math.pow(2, -20 * x + 10)) / 2;
const P = (t, a, d) => cl((t - a) / d), A = k => SEG[k - 1][0], B = k => SEG[k - 1][1];
const wa = (k, s, n = 0) => { const m = WT[k - 1].filter(w => w[0].includes(s)); return m[n] ? m[n][1] : A(k); };
const S = (id, o) => { const s = $(id).style; for (const k in o) s[k] = o[k]; };
const vis = (id, on) => { $(id).style.visibility = on ? 'visible' : 'hidden'; };
const G = '#16a35a', R = '#e03131', Y = '#f08c00', INK = '#14201a';
const hex = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
const mix = (a, b, m) => { const x = hex(a), y = hex(b); return `rgb(${x.map((v, i) => Math.round(lerp(v, y[i], m)))})`; };
function word(id, t, a, b, dy = 70) {
  if (t < a || t > b) { vis(id, false); return; }
  vis(id, true);
  const i = eo(P(t, a, .3)), o = eio(P(t, b - .22, .22));
  S(id, {opacity: i * (1 - o), transform: `translateY(${(1 - i) * dy - o * dy}px) scale(${lerp(1.25, 1, i)})`,
         filter: `blur(${(1 - i) * 14 + o * 10}px)`});
}
const L = [1, 1, 1, 2, 4, 8], U = 75, TOP = 590;                    // px per %, loss bars hang from TOP
const bar = i => ({x: 105 + i * 148, y: TOP, w: 130, h: L[i] * U});
const cell = i => ({x: 222 + i * 204, y: 732, w: 188, h: 296});
const BAT = {x: 190, y: 700, w: 660, h: 360}, LINE = {x: 110, y: 1180, w: 860, h: 10};
const mr = (a, b, m) => ({x: lerp(a.x, b.x, m), y: lerp(a.y, b.y, m), w: lerp(a.w, b.w, m), h: lerp(a.h, b.h, m)});
const px = r => ({left: r.x + 'px', top: r.y + 'px', width: r.w + 'px', height: Math.max(0, r.h) + 'px'});

function seek(t) {
  const END = B(8) + .15, A3 = A(3), A6 = A(6), A7 = A(7), A8 = A(8);
  const dbl = [0, 1, 2].map(n => wa(2, 'डबल', n));
  const app = [A(2) - .1, A(2) + .12, A(2) + .34, ...dbl];
  const lose = [wa(4, 'लॉस') - .05, wa(5, 'तीन') + .1, wa(5, 'लॉस') + .2];
  const off = A6 - .4, chg = i => A7 + .35 + i * .32;

  // candle (k0) -> loss bars -> cells
  const toBar = eio(P(t, app[0], .4)), toCell = i => eio(P(t, A3 - .15 + i * .07, .5));
  for (let i = 0; i < 6; i++) {
    const id = 'k' + i, pid = 'p' + i;
    let r, col = R, op = 1, txt = '', rad = 16, rot = 0;
    if (i > 0 && t < app[i]) { vis(id, false); vis(pid, false); continue; }
    if (i == 0) {
      const g = eo(P(t, -.12, .5)), c = {x: 465, y: 640, w: 150, h: 470 * lerp(.45, 1, g)};
      r = mr(c, bar(0), toBar);
    } else { r = bar(i); r.h *= eo(P(t, app[i], .35)); }
    const lo = t >= app[0] + .2 ? eo(P(t, app[i] + .1, .25)) * (1 - eio(P(t, A3 - .3, .2))) : 0;
    vis(pid, lo > 0);
    S(pid, {left: r.x - 15 + 'px', top: r.y + r.h + 10 + 'px', opacity: lo});
    if (i < 3) {
      const m = toCell(i);
      if (m > 0) { r = mr(r, cell(i), m); col = mix(R, G, m); rad = lerp(16, 30, m); }
      if (t > A(4)) txt = '1%';
      const d = P(t, lose[i], .5);
      if (d > 0) { col = mix(G, R, cl(d * 4)); r.y += 420 * d * d; rot = (i - 1 || .6) * 14 * d; op = 1 - cl((d - .5) * 2); }
      if (t > A7) {                                                   // recharge
        const c = eo(P(t, chg(i), .35)); r = cell(i); r.y += r.h * (1 - c); r.h *= c; col = G; op = c; txt = ''; rot = 0;
        const f = eio(P(t, A8 - .1, .35)); op *= 1 - f;
      }
    } else op = 1 - eio(P(t, A3 - .3, .25));
    vis(id, op > 0.001);
    S(id, {...px(r), background: col, opacity: op, borderRadius: rad + 'px', transform: `rotate(${rot}deg)`});
    $(id).textContent = txt;
  }
  const wv = 1 - toBar; vis('wick', wv > 0.01);
  S('wick', {left: '534px', top: '585px', height: 600 * lerp(.5, 1, eo(P(t, -.12, .5))) * wv + 'px', opacity: wv});

  // battery outline -> line -> battery -> pill
  const bi = eo(P(t, A3 + .15, .45)), cp = eio(P(t, off, .4)), op2 = eio(P(t, A7 - .25, .45)), pl = eio(P(t, A8 - .1, .4));
  const dead = eo(P(t, lose[2], .3)) * (1 - op2);
  let r = mr(BAT, LINE, cp * (1 - op2));
  r = mr(r, {x: 110, y: 1236, w: 860, h: 120}, pl);
  const flat = cp * (1 - op2);
  const bOn = t > A3 + .15 && flat < .98 && pl < .98; vis('bat', bOn);
  const shake = t > lose[2] && t < lose[2] + .4 ? Math.sin((t - lose[2]) * 70) * 14 * (1 - P(t, lose[2], .4)) : 0;
  S('bat', {...px(r), opacity: bi, borderRadius: Math.min(56 + pl * 4, r.h / 2) + 'px',
            borderWidth: lerp(Math.min(16, r.h / 2), 3, pl) + 'px', borderColor: mix(INK, R, dead * (1 - flat)),
            transform: `translateX(${shake}px) scale(${lerp(.85, 1, bi)})`});
  vis('nub', bOn && flat < .4 && pl < .4);
  S('nub', {left: r.x + r.w + 6 + shake + 'px', top: r.y + r.h / 2 - 70 * (1 - flat) + 'px', width: '34px', height: 140 * (1 - flat) + 'px',
            opacity: bi * (1 - cl(flat * 2.5)) * (1 - cl(pl * 2.5)), background: mix(INK, R, dead)});
  vis('base', flat >= .98); S('base', px(LINE));

  // recovery columns
  const V = [[17, R, '-17%', 'loss', 130, wa(6, 'सत्रह')], [20.5, G, '+20.5%', 'chahiye', 340, wa(6, 'बीस')],
             [3, R, '-3%', 'loss', 600, wa(6, 'तीन')], [3.1, G, '+3.1%', 'chahiye', 790, wa(6, 'बस')]];
  V.forEach((v, i) => {
    const m = eo(P(t, v[5] - .05, .5)), o = eio(P(t, A7 - .35, .25)), h = v[0] * 24 * m * (1 - o), on = t > v[5] - .05 && o < 1;
    for (const q of ['c', 'l', 's']) vis(q + i, on);
    S('c' + i, {left: v[4] + 'px', top: 1180 - h + 'px', width: '160px', height: h + 'px', background: v[1]});
    S('l' + i, {left: v[4] - 50 + 'px', top: 1180 - h - 78 + 'px', color: v[1], opacity: m * (1 - o)});
    S('s' + i, {left: v[4] - 50 + 'px', top: '1204px', opacity: m * (1 - o)});
  });
  const bo = eo(P(t, chg(2) + .25, .35)) * (1 - eio(P(t, A8 - .15, .25)));
  vis('bolt', t > chg(2) + .25 && bo > 0); S('bolt', {opacity: bo, transform: `scale(${lerp(1.8, 1, bo)})`});

  // headings
  if (t < .3) { vis('h1', true); S('h1', {opacity: 1, filter: 'none', transform: `scale(${lerp(1.12, 1, eo(P(t, 0, .3)))})`}); }
  else word('h1', t, -1, A(2) - .1);
  word('h1b', t, .12, A(2) - .1, 40);
  const bn = eo(P(t, A(1) + .3, .35)), press = Math.sin(Math.PI * P(t, wa(1, 'ट्रेड') - .1, .3)), bx = eio(P(t, A(2) - .2, .2));
  vis('btn', t > A(1) + .3 && bx < 1);
  S('btn', {opacity: bn * (1 - bx), transform: `translateY(${(1 - bn) * 160}px) scale(${1 - .1 * press})`});
  word('t2', t, dbl[0] - .1, A3 - .1, 30);
  let sum = 0; for (let i = 0; i < 6; i++) sum += L[i] * eo(P(t, app[i], .3));
  word('cnt', t, A(2), A3 - .1, 40); $('cnt').textContent = '-' + Math.round(sum) + '%';
  word('t3', t, A3 + .1, A(4) - .05, 30); word('h3', t, wa(3, 'डेली') - .1, A(4) - .05);
  word('t4', t, A(4) + .1, A(5) + .3, 30); word('h4', t, A(4), A(5) + .3);
  word('h5', t, lose[2], A6 - .1, 50); word('h5b', t, wa(5, 'चार्ट') - .1, A6 - .1, 40);
  word('t6', t, A6 + .05, A7 - .1, 30); word('h6', t, A6, A7 - .1);
  word('t7', t, A7, A8 - .05, 30); word('h7', t, wa(7, 'फुल') - .1, A8 - .05);
  word('h8', t, A8, END); word('qm', t, A8 + .3, END);

  const po = eio(P(t, END, .3)); vis('pill', pl > .9 && po < 1);
  if (pl > .9) {
    S('pill', {opacity: cl((pl - .9) * 10) * (1 - po)});
    const msg = 'Main ... loss ke baad', tt = wa(8, 'कमेंट') - .1, n = t < tt ? 0 : Math.min(msg.length, Math.floor((t - tt) / .05));
    $('pt').textContent = msg.slice(0, n); $('pc').style.opacity = Math.floor(t * 2.5) % 2 ? 0 : 1;
  }
  word('e1', t, END + .2, 99, 60); word('e2', t, END + .35, 99, 60); word('e3', t, END + .6, 99, 40); word('e4', t, END + .8, 99, 30);
  let html = '';
  for (let c = 0; c < WT.length; c++) for (const gr of D.groups[c])
    if (t >= gr.a && t < gr.b) html = gr.w.map(w => `<span style="color:${t >= w[1] ? Y : INK}">${w[0]}</span>`).join('');
  $('cap').innerHTML = html;
}
function cover() {                                                    // battery with one cell left
  seek(wa(5, 'लॉस'));
  for (const id of ['t4', 'h4', 'h5', 'h5b', 'cap', 'k0', 'k1']) vis(id, false);
  vis('k2', true); S('k2', {...px(BAT), background: 'transparent', color: R, fontSize: '200px', opacity: 1, transform: 'none'});
  $('k2').textContent = '0%'; S('bat', {borderColor: R}); S('nub', {background: R});
  for (const [id, y] of [['h1', 270], ['h1b', 470]]) { vis(id, true); S(id, {opacity: 1, filter: 'none', transform: 'none', top: y + 'px'}); }
  $('h1').textContent = '3 LOSS?'; $('h1b').textContent = 'AB RUKNA HAI!';
  vis('h3', true); S('h3', {opacity: 1, filter: 'none', transform: 'none', top: '1150px', color: G});
}
window.seek = seek; window.cover = cover; seek(0);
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
        groups.append([{"a": g[0][1] - .03, "b": (gs[k + 1][0][1] - .03 if k + 1 < len(gs) else g[-1][2] + .2), "w": g}
                       for k, g in enumerate(gs)])
    pm = os.path.join(folder, "pm")
    os.makedirs(pm, exist_ok=True)
    ks = "".join(f'<div id="k{i}" class="a k"></div><div id="p{i}" class="a pl">-{v}%</div>'
                 for i, v in enumerate([1, 1, 1, 2, 4, 8]))
    cols = "".join(f'<div id="c{i}" class="a col"></div><div id="l{i}" class="a cl">{a}</div><div id="s{i}" class="a cs">{b}</div>'
                   for i, (a, b) in enumerate([("-17%", "loss"), ("+20.5%", "chahiye"), ("-3%", "loss"), ("+3.1%", "chahiye")]))
    fontdir = "file:///" + os.path.join(HERE, "fonts").replace("\\", "/")
    html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>" + CSS.replace("FONTDIR", fontdir) +
            "</style></head><body>" + BODY.replace("%%K%%", ks).replace("%%COLS%%", cols) + "<script>" +
            JS.replace("const D = DATA", "const D = " + json.dumps({"seg": seg, "wt": wt, "groups": groups},
                                                                   ensure_ascii=False)) + "</script></body></html>")
    open(os.path.join(pm, "index.html"), "w", encoding="utf-8").write(html)

    def at(c, word, n=0):
        return [w for w in wt[c - 1] if word in w[0]][n][1]
    n = int(total * SR)
    mus, vo = np.zeros(n), np.zeros(n)
    for v, (a, b) in zip(voices, seg):
        place(vo, v, a, 1.0)
    mus += pad(total)
    dead = at(5, "लॉस") + .2
    for i in range(int(total / .5)):
        bt = i * .5
        if dead - .1 < bt < seg[5][0] - .1:                           # battery dead: the beat stops too
            continue
        place(mus, kick(), bt, 0.55)
        place(mus, noise(0.05, 0.012), bt + .25, 0.18)
    place(mus, hit(), 0.0, 0.6)
    place(mus, click(), at(1, "ट्रेड"), 1.6)
    for k in range(3):
        place(mus, hit(0.4), at(2, "डबल", k), 0.35 + .2 * k)
        place(mus, click(), seg[6][0] + .35 + k * .32, 1.4)
    for k in (2, 3, 5, 6, 7):
        place(mus, hit(), seg[k][0] - .12, 0.4)
    for x in (at(4, "लॉस"), at(5, "तीन") + .1):
        place(mus, hit(0.4), x, 0.5)
    place(mus, hit(0.8), dead, 0.95)
    place(mus, riser(1.0), seg[6][0] + .2, 0.22)
    venv = np.convolve(np.abs(vo), np.ones(4800) / 4800, mode="same")
    fade = np.ones(n); fade[-int(0.6 * SR):] = np.linspace(1, 0, int(0.6 * SR))
    mixd = (mus * (1 - 0.45 * np.clip(venv / 0.03, 0, 1)) * 0.8 + vo) * fade
    mixd /= max(1e-6, np.abs(mixd).max() / 0.92)
    with wave.open(os.path.join(pm, "audio.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mixd * 32767).astype(np.int16).tobytes())
    return pm, total


def shoot(url, jobs, quality, do_cover=None):
    """jobs: [(time, path)]"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(url)
        pg.evaluate("document.fonts.ready.then(() => 1)")
        pg.wait_for_timeout(500)
        for t, path in jobs:
            pg.evaluate(f"seek({t:.4f})")
            pg.screenshot(path=path, type="jpeg", quality=quality)
        if do_cover:
            pg.evaluate("cover()")
            pg.screenshot(path=do_cover, type="jpeg", quality=92)
        br.close()
        if errs:
            raise RuntimeError(errs[0])


def main(folder, check):
    pm, total = build(folder)
    url = "file:///" + os.path.abspath(os.path.join(pm, "index.html")).replace("\\", "/")
    thumb = os.path.join(folder, "thumb.jpg")
    if check:
        cd = os.path.join(pm, "check"); os.makedirs(cd, exist_ok=True)
        for f in os.listdir(cd):
            os.remove(os.path.join(cd, f))
        ts = np.arange(0, total, 0.5)
        shoot(url, [(t, os.path.join(cd, f"f{i:03d}.jpg")) for i, t in enumerate(ts)], 70, thumb)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(cd, "f%03d.jpg"), "-vf",
                        "scale=270:-1,tile=8x2:padding=6", os.path.join(pm, "sheet%d.jpg")], check=True)
        print("total", total)
        return
    rate = FPS * SUB
    nf = int(total * rate)
    out = os.path.join(folder, "reel.mp4")
    with tempfile.TemporaryDirectory() as tmp:
        jobs = [(i / rate, os.path.join(tmp, f"{i:05d}.jpg")) for i in range(nf)]
        step = -(-nf // WORKERS)
        with ProcessPoolExecutor(WORKERS) as ex:
            for f in [ex.submit(shoot, url, jobs[k:k + step], 93, thumb if k == 0 else None) for k in range(0, nf, step)]:
                f.result()
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(rate), "-i", os.path.join(tmp, "%05d.jpg"),
                        "-i", os.path.join(pm, "audio.wav"), "-vf", f"tmix=frames={SUB},framestep={SUB},format=yuv420p",
                        "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,volume=5dB,alimiter=limit=0.82:level=false", "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", "-movflags", "+faststart", out], check=True)
    print("wrote", out, total, "s")


if __name__ == "__main__":
    main(sys.argv[1], "--check" in sys.argv)
