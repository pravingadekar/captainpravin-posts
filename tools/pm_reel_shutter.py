"""'Dukaan ka shutter' reel: market closed on Christmas + 3 holiday jobs (25 Dec 2026).
New look next to the mint pm reels: sky-blue/white shop front, everything drawn in one SVG, music-box bells.
Shop window -> shutter -> buy/sell gap -> 10 pip cells -> journal rows -> reason chips -> bars -> A/B/C -> shutter end card.

  python tools/pm_reel_shutter.py reels/<folder> [--check]     # full run also writes thumb.jpg
Word times come from voice/words.json (faster-whisper) and are aligned to the script text.
"""
import difflib, json, os, subprocess, sys, wave
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pm_reel_battery as base  # noqa: E402
from pm_reel_pdf100 import SR, load_wav, word_times, kick, noise, hit, riser, click, place  # noqa: E402

base.WORKERS = 5
GAPS = [0.3, 0.45, 0.45, 0.5, 0.35, 0.5]
LEAD, TAIL, BEAT = 0.3, 2.6, 0.54

CSS = base.BASE_CSS + r"""
html,body{background:#eaf4ff}
#st{color:#10233f;background:linear-gradient(#d8ebff 0%,#f4faff 48%,#ffffff 72%,#e3f0ff 100%)}
#brand,#foot,.tag{color:#526a86}
#sv{left:0;top:0} #sv text{font-family:P;font-weight:800}
"""
BODY = """
<div id="st"><div id="brand" class="a c">TRADE WITH CAPTAIN PRAVIN</div>
<svg id="sv" class="a" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>
<div id="h1" class="a c big" style="top:250px;font-size:124px">CHART RUKA?</div>
<div id="h1b" class="a c big" style="top:415px;font-size:82px;color:#16a35a">APP KHARAB NAHI</div>
<div id="t2" class="a c tag" style="top:245px">25 DEC &middot; CHRISTMAS</div>
<div id="h2" class="a c big" style="top:310px;font-size:130px;color:#e03131">MARKET BAND</div>
<div id="h2a" class="a c big" style="top:310px;font-size:118px">AAJ <span style="color:#16a35a">CHRISTMAS</span></div>
<div id="h3" class="a c big" style="top:270px;font-size:104px">SOMVAAR SUBAH<br><span style="color:#16a35a">KHULEGA</span></div>
<div id="t3" class="a c tag" style="top:245px">NAYE SAAL TAK</div>
<div id="h3b" class="a c big" style="top:320px;font-size:140px">BHEED KAM</div>
<div id="h3c" class="a c big" style="top:320px;font-size:132px;color:#e8590c">SPREAD BADA</div>
<div id="t4" class="a c tag" style="top:245px">EXAMPLE: SPREAD KA HISSA</div>
<div id="cnt" class="a c big" style="top:310px;font-size:210px;color:#e8590c"></div>
<div id="h4a" class="a c big" style="top:335px;font-size:140px">SL = 10 PIP</div>
<div id="h4b" class="a c big" style="top:1180px;font-size:66px">JAGAH ENTRY PAR HI GAYI</div>
<div id="h5" class="a c big" style="top:280px;font-size:190px">3 KAAM</div>
<div id="t5" class="a c tag" style="top:235px">KAAM 1</div>
<div id="h5a" class="a c big" style="top:295px;font-size:112px">20 TRADE <span style="color:#1c6dd0">KHOLO</span></div>
<div id="t5b" class="a c tag" style="top:235px">KAAM 2</div>
<div id="h5b" class="a c big" style="top:295px;font-size:112px">WAJAH <span style="color:#1c6dd0">LIKHO</span></div>
<div id="t6" class="a c tag" style="top:235px">KAAM 3</div>
<div id="h6" class="a c big" style="top:295px;font-size:112px">BAS YAHI<br><span style="color:#16a35a">SUDHARO</span></div>
<div id="h6a" class="a c big" style="top:295px;font-size:104px">SABSE ZYADA<br><span style="color:#e03131">KAUN SI?</span></div>
<div id="h7" class="a c big" style="top:270px;font-size:108px">TUMHARI BADI<br><span style="color:#e03131">GALTI?</span></div>
<div id="h7b" class="a c big" style="top:1230px;font-size:76px;color:#1c6dd0">COMMENT: A, B YA C</div>
<div id="cap" class="a c"></div>
<div id="foot" class="a c">Sirf education &middot; Financial advice nahi &middot; AI voice &middot; Example numbers</div>
</div>
"""
JS = base.JS.split("const L = ")[0].replace("#14201a", "#10233f") + r"""
const O = '#e8590c', BL = '#1c6dd0', W = '#ffffff';
const rc = (x, y, w, h, r, f, o = 1, e = '') => `<rect x="${x}" y="${y}" width="${Math.max(0, w)}" height="${Math.max(0, h)}" rx="${r}" fill="${f}" opacity="${o}" ${e}/>`;
const tx = (x, y, s, c, z, an = 'middle', o = 1) => `<text x="${x}" y="${y}" fill="${c}" font-size="${z}" text-anchor="${an}" opacity="${o}">${s}</text>`;
const ln = (x, y, X, Y2, c, w, o = 1, d = '') => `<line x1="${x}" y1="${y}" x2="${X}" y2="${Y2}" stroke="${c}" stroke-width="${w}" stroke-linecap="round" opacity="${o}" stroke-dasharray="${d}"/>`;
const SX = 110, SW = 860, SY = 660, SH = 660;                          // shop window
function shutter(m, o = 1) {                                          // m: 0 open, 1 closed; slats slide in from the top box
  if (m <= 0) return '';
  let s = `<g clip-path="url(#win)" opacity="${o}"><g transform="translate(0 ${-(1 - m) * SH})">` + rc(SX, SY, SW, SH, 0, '#5f93cf');
  for (let i = 0; i < 10; i++) s += rc(SX, SY + i * 66, SW, 62, 6, i % 2 ? '#7fb0e6' : '#8dbbee') + rc(SX, SY + i * 66 + 6, SW, 8, 4, '#ffffff', .35);
  return s + rc(SX, SY + SH - 16, SW, 16, 4, '#3f73ad') + '</g></g>';
}
function shop(o) {
  if (o <= 0) return '';
  let s = `<g opacity="${o}">` + rc(SX - 26, SY - 10, SW + 52, SH + 36, 18, '#b8d4f2') + rc(SX, SY, SW, SH, 6, W);
  return s + '</g>';
}
function awning(o) {
  let s = `<g opacity="${o}">`;
  for (let i = 0; i < 8; i++) { const w = 119.5, x = 62 + i * w; s += `<path d="M${x} 580 h${w} v74 a${w / 2} 38 0 0 1 ${-w} 0 z" fill="${i % 2 ? W : R}" stroke="#b8d4f2" stroke-width="3"/>`; }
  return s + rc(62, 566, 956, 26, 10, INK) + '</g>';
}
const CD = [3,-2,4,2,-3,5,3,-2,4,-1,2,3].map((d, i, a) => { let b = 0; for (let k = 0; k < i; k++) b += a[k]; return [b, b + d]; });
const REA = [null, 1, 0, null, 1, 2, 1, null, 0, 1];                   // reason per journal row (null = win)
const NM = ['JALDI ENTRY', 'SL HATAYA', 'OVERTRADING'], CO = [O, R, BL];
const RY = i => 560 + i * 82, slot = REA.map((r, i) => r === null ? 0 : REA.slice(0, i).filter(q => q === r).length);

function seek(t) {
  const END = B(7) + .35, A2 = A(2), A3 = A(3), A4 = A(4), A5 = A(5), A6 = A(6), A7 = A(7);
  const shut = wa(2, 'दुकान') - .25, open = wa(3, 'शटर'), crowd = wa(3, 'नए') - .1, few = wa(3, 'भीड़') - .1, wide = wa(3, 'स्प्रेड') - .1;
  const cells = eio(P(t, A4 - .35, .5)), rows = eio(P(t, A5 - .3, .55)), stack = eio(P(t, A6 - .05, .6)), opt = eio(P(t, A7 - .3, .5));
  const w1 = wa(5, 'पहला') - .1, w2 = wa(5, 'दूसरा') - .1, best = wa(6, 'सबसे') + .1, fix = wa(6, 'अगले') - .1;
  const big3 = wa(4, 'तीन') - .1, th = wa(4, 'तीस') - .1;
  let s = `<defs><clipPath id="win"><rect x="${SX}" y="${SY}" width="${SW}" height="${SH}" rx="6"/></clipPath></defs>`;
  for (let i = 0; i < 34; i++) {                                      // snow
    const v = 50 + (i * 37) % 60, x = (i * 197) % 1080 + Math.sin(t * .9 + i) * 22, y = ((i * 331) % 1960 + t * v) % 1960 - 20;
    s += `<circle cx="${x}" cy="${y}" r="${5 + i % 4 * 2}" fill="#9cc5f0" opacity=".38"/>`;
  }
  const so = (1 - cells) + eo(P(t, END + .2, .2));
  const shake = t > shut + .28 && t < shut + .7 ? Math.sin((t - shut) * 75) * 12 * (1 - P(t, shut + .28, .42)) : 0;
  if (so > 0) {
    s += `<g transform="translate(${shake} 0)">` + shop(cl(so));
    if (t < open + .2) {                                              // frozen chart
      s += `<g clip-path="url(#win)">`;
      for (let g = 1; g < 6; g++) s += ln(SX, SY + g * 110, SX + SW, SY + g * 110, '#dbe8f6', 3);
      CD.forEach(([a, b], i) => { const x = 170 + i * 50, y = v => 1190 - v * 20, c = b > a ? G : R, p = eo(P(t, -.35 + i * .03, .3));
        s += ln(x + 16, y(Math.max(a, b)) - 26, x + 16, y(Math.min(a, b)) + 26, c, 6, p) + rc(x, y(Math.max(a, b)), 32, Math.abs(b - a) * 20 * p, 5, c); });
      const ly = 1190 - 18 * 20, q = (t * 1.4) % 1;
      s += ln(770, ly, 940, ly, INK, 8, 1, '4 20') + `<circle cx="792" cy="${ly}" r="${18 + 46 * q}" fill="none" stroke="${INK}" stroke-width="6" opacity="${1 - q}"/><circle cx="792" cy="${ly}" r="17" fill="${INK}"/>`;
      s += tx(850, ly - 70, '0.0', INK, 62) + '</g>';
    } else if (t < END) {                                             // crowd + bid/ask gap
      const w = eio(P(t, wide, .5)), gap = lerp(34, 190, w), y = 885, k = eo(P(t, wide, .3));
      s += rc(SX + 40, y - gap / 2, SW - 80, gap, 12, O, .16 + .5 * w);
      s += ln(SX + 40, y - gap / 2, SX + SW - 40, y - gap / 2, G, 12) + ln(SX + 40, y + gap / 2, SX + SW - 40, y + gap / 2, R, 12);
      s += tx(SX + 50, y - gap / 2 - 26, 'BUY', G, 50, 'start') + tx(SX + 50, y + gap / 2 + 62, 'SELL', R, 50, 'start');
      if (k > 0) s += tx(540, y + 28, 'SPREAD', W, 84, 'middle', k);
      for (let i = 0; i < 24; i++) {
        const x = 175 + (i % 12) * 66, yy = 1140 + Math.floor(i / 12) * 112, keep = [2, 9, 15, 20].includes(i);
        const a = eo(P(t, open + .35 + i * .015, .3)), l = keep ? 0 : eio(P(t, few + (i % 7) * .05, .4)), hop = Math.abs(Math.sin(t * 5 + i)) * 8;
        s += `<g transform="translate(${x + l * (i % 12 < 6 ? -500 : 500)} ${yy - hop})" opacity="${a * (1 - l)}"><circle r="17" cy="-32" fill="${[BL, O, G, INK][i % 4]}"/><path d="M-24 26 a24 34 0 0 1 48 0 z" fill="${[BL, O, G, INK][i % 4]}"/></g>`;
      }
    }
    let m = 0;
    if (t < open) m = Math.min(1, Math.pow(P(t, shut, .28), 2)); else if (t < END) m = 1 - eio(P(t, open, .6)); else m = Math.min(1, Math.pow(P(t, END + .1, .3), 2));
    s += shutter(m) + awning(cl(so));
    if (m >= 1) {
      const sg = t < END ? shut + .3 : END + .4, a = eo(P(t, sg, .35)), sw = Math.sin((t - sg) * 7) * 9 * Math.exp(-(t - sg) * 1.6);
      if (t < END) s += `<g transform="rotate(${sw} 540 780) scale(1)" opacity="${a}">` + ln(540, 760, 380, 880, INK, 7) + ln(540, 760, 700, 880, INK, 7) + `<circle cx="540" cy="760" r="13" fill="${INK}"/>` +
        rc(250, 875, 580, 270, 30, W, 1, `stroke="${INK}" stroke-width="10"`) + tx(540, 1000, 'BAND HAI', R, 104) + tx(540, 1090, 'FOREX + GOLD', INK, 58) + '</g>';
      else s += rc(160, 750, 760, 260, 30, INK, a) + tx(540, 850, 'TRADE WITH', W, 70, 'middle', a) + tx(540, 958, 'CAPTAIN PRAVIN', '#ffc078', 82, 'middle', a) +
        `<g opacity="${eo(P(t, sg + .25, .35))}">` + rc(215, 1050, 650, 104, 24, G) + tx(540, 1120, 'CHHUTTI MUBARAK', W, 58) + '</g>' + tx(540, 1240, 'Follow karo, save karo', INK, 50, 'middle', eo(P(t, sg + .45, .35)));
    }
    s += '</g>';
  }
  if (cells > 0 && opt < 1 && t < END) {                              // 10 pip cells -> 10 journal rows -> chips -> bars
    const n3 = eio(P(t, big3, .45)), p1 = eo(P(t, wa(4, 'स्प्रेड') - .1, .3));
    for (let i = 0; i < 10; i++) {
      const cx = 110 + i * 87, o = cells * (1 - opt), on = i === 0 ? p1 : i < 3 ? cl(n3 * 3 - i) : 0, r = REA[i];
      const m = eio(P(t, A5 - .3 + i * .025, .5)), x = lerp(cx, 130, m), y = lerp(860, RY(i), m), w = lerp(77, 820, m), h = lerp(210, 70, m) * cells;
      const fade = 1 - stack;
      s += rc(x, y, w, h, 14, m > 0 ? mix(on > .5 ? O : '#bcd7f3', '#ffffff', m) : mix('#bcd7f3', O, on), o * fade, `stroke="#9dc0e6" stroke-width="3"`);
      if (m < .3 && cells > .8) s += tx(cx + 38, 985, i + 1, on > .5 ? W : INK, 46, 'middle', 1 - m * 3);
      const a1 = eo(P(t, w1 + .15 + i * .05, .3)) * fade * o;
      if (a1 > 0) { s += tx(165, y + 49, '#' + (20 - i), '#526a86', 38, 'start', a1);
        s += tx(300, y + 50, r === null ? 'WIN' : 'LOSS', r === null ? G : R, 42, 'start', a1); }
      if (r !== null) {
        const a2 = eo(P(t, w2 + .3 + i * .1, .3)) * o;
        if (a2 > 0) { const bx = 150 + r * 270, by = 1150 - slot[i] * 108, X = lerp(560, bx, stack), Y3 = lerp(y + 8, by, stack), WW = lerp(360, 240, stack), H = lerp(54, 96, stack);
          const dim = r === 1 ? 1 : 1 - .65 * eo(P(t, best, .4));
          s += rc(X, Y3, WW * a2, H, 14, CO[r], dim * a2); if (stack < .5) s += tx(X + WW / 2, Y3 + 39, NM[r], W, 34, 'middle', a2 * (1 - stack * 2)); }
      }
    }
    if (stack > .4) {
      const o = cl(stack * 2 - 1) * (1 - opt), b = eo(P(t, best, .4));
      NM.forEach((q, r) => s += tx(270 + r * 270, 1300, q, CO[r], 34, 'middle', o) + tx(270 + r * 270, 1150 - [2, 4, 1][r] * 108 + 78, [2, 4, 1][r] + 'x', INK, 62, 'middle', o));
      s += rc(400, 706, 280, 554, 28, 'none', b * o, `stroke="${G}" stroke-width="12" stroke-dasharray="${1700 * b} 1700"`);
      const f = eo(P(t, fix, .35)); if (f > 0) s += `<g opacity="${f * o}"><circle cx="680" cy="712" r="${48 * lerp(1.6, 1, f)}" fill="${G}"/><path d="M658 712 l16 18 l30 -36" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></g>`;
    }
  }
  if (opt > 0 && t < END + .3) {
    const ot = 1 - eio(P(t, END, .25));
    NM.forEach((q, r) => { const e = eo(P(t, A7 - .05 + r * .16, .35)), y = 620 + r * 190, pop = 1 + .05 * Math.max(0, Math.sin(cl((t - wa(7, ['ए', 'बी', 'सी'][r])) / .35) * Math.PI));
      s += `<g opacity="${e * ot}" transform="translate(${(1 - e) * -160} 0) translate(540 ${y + 80}) scale(${pop}) translate(-540 ${-y - 80})">` + rc(130, y, 820, 160, 34, W, 1, `stroke="${CO[r]}" stroke-width="7"`) + rc(130, y, 170, 160, 34, CO[r]) + tx(215, y + 112, 'ABC'[r], W, 96) + tx(345, y + 102, q, INK, 64, 'start') + '</g>'; });
  }
  $('sv').innerHTML = s;

  if (t < .3) { vis('h1', true); S('h1', {opacity: 1, filter: 'none', transform: `scale(${lerp(1.12, 1, eo(P(t, 0, .3)))})`}); } else word('h1', t, -1, A2 - .1);
  word('h1b', t, wa(1, 'आपका') - .1, A2 - .1, 40);
  word('t2', t, A2, open - .1, 30); word('h2a', t, A2 + .02, shut + .1); word('h2', t, shut + .2, open - .1);
  word('h3', t, open - .02, few - .02); word('t3', t, few, A4 - .2, 30); word('h3b', t, few, wide - .02); word('h3c', t, wide + .02, A4 - .2);
  word('h4a', t, A4, wa(4, 'स्प्रेड') - .08); word('t4', t, wa(4, 'स्प्रेड') - .05, A5 - .15, 30); word('cnt', t, wa(4, 'स्प्रेड') - .05, A5 - .15, 40); $('cnt').textContent = Math.round(lerp(10, 30, eio(P(t, big3, .5)))) + '%';
  word('h4b', t, th, A5 - .15, 40);
  word('h5', t, wa(5, 'सिर्फ') - .1, w1 - .02); word('t5', t, w1, w2 - .02, 30); word('h5a', t, w1 + .05, w2 - .02); word('t5b', t, w2, A6 - .15, 30); word('h5b', t, w2 + .05, A6 - .15);
  word('t6', t, A6, A7 - .2, 30); word('h6a', t, A6 + .05, fix - .02); word('h6', t, fix, A7 - .2);
  word('h7', t, A7 - .02, END); word('h7b', t, wa(7, 'कमेंट') - .1, END, 40);
  let html = '';
  for (let c = 0; c < WT.length; c++) for (const gr of D.groups[c])
    if (t >= gr.a && t < gr.b) html = gr.w.map(w => `<span style="color:${t >= w[1] ? O : INK}">${w[0]}</span>`).join('');
  $('cap').innerHTML = html;
}
function cover() {
  seek(wa(3, 'शटर') - .3); vis('cap', false); vis('t2', false);
  vis('h2', true); S('h2', {opacity: 1, filter: 'none', transform: 'none', top: '270px', fontSize: '132px'});
  vis('h1b', true); S('h1b', {opacity: 1, filter: 'none', transform: 'none', top: '430px', fontSize: '88px', color: INK}); $('h1b').textContent = 'AAJ KYA KAREIN?';
  vis('h7b', true); S('h7b', {opacity: 1, filter: 'none', transform: 'none', top: '1390px', fontSize: '150px'}); $('h7b').textContent = '3 KAAM';
}
window.seek = seek; window.cover = cover; seek(0);
"""


def aligned(text, a, b, info):
    """Script words with whisper times; unmatched words are spread between the matched ones."""
    ws, hs = text.split(), info["words"]
    clean = lambda x: x.strip(",.?!।")
    n, m = len(ws), len(hs)
    sc = [[difflib.SequenceMatcher(None, clean(w), clean(h[0])).ratio() for h in hs] for w in ws]
    dp = np.zeros((n + 1, m + 1))
    for i in range(n):
        for j in range(m):
            dp[i + 1, j + 1] = max(dp[i, j + 1], dp[i + 1, j], dp[i, j] + (sc[i][j] if sc[i][j] >= .5 else 0))
    pts, i, j = [], n, m
    while i and j:
        if sc[i - 1][j - 1] >= .5 and dp[i, j] == dp[i - 1, j - 1] + sc[i - 1][j - 1]:
            i -= 1; j -= 1; pts.append((i, a + hs[j][1] - info["off"]))
        elif dp[i, j] == dp[i - 1, j]:
            i -= 1
        else:
            j -= 1
    pos = np.cumsum([0] + [len(w) + 1 for w in ws])
    xs, ys = [0], [a]
    for i, t in reversed(pts):
        if pos[i] > xs[-1] and t > ys[-1] + .02:
            xs.append(pos[i]); ys.append(t)
    xs.append(pos[-1]); ys.append(b)
    ts = np.interp(pos, xs, ys)
    return [[w, round(float(ts[k]), 3), round(float(ts[k + 1]), 3)] for k, w in enumerate(ws)]


def bell(f, d=1.1):
    t = np.arange(int(d * SR)) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t / .32) + .5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .12)
            + .25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / .05)) * np.minimum(t / .002, 1)


def build(folder):
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    info = json.load(open(os.path.join(folder, "voice", "words.json"), encoding="utf-8"))
    voices = [load_wav(os.path.join(folder, "voice", f"{c['id']}.wav")) for c in s["chapters"]]
    seg, t = [], LEAD
    for i, v in enumerate(voices):
        seg.append([round(t, 3), round(t + len(v) / SR, 3)])
        t += len(v) / SR + (GAPS[i] if i < len(GAPS) else 0)
    total = round(seg[-1][1] + TAIL, 2)
    wt = [aligned(c["text"], *seg[i], info[c["id"]]) for i, c in enumerate(s["chapters"])]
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
    shut, opn, end = at(2, "दुकान") - .25 + .28, at(3, "शटर"), seg[-1][1] + .35
    chords = [(261.63, 329.63, 392.0, 523.25), (293.66, 349.23, 440.0, 587.33),
              (220.0, 261.63, 329.63, 440.0), (196.0, 246.94, 293.66, 392.0)]                  # C Dm Am G
    order = [0, 2, 3, 1, 2, 0, 3, 2]
    for i in range(int(total / (BEAT / 2))):
        bt = i * BEAT / 2
        if shut - .1 < bt < opn:                                      # shutter down: silence, then the beat returns
            continue
        ch = chords[(i // 8) % 4]
        place(mus, bell(ch[order[i % 8]] * 2), bt, .085)
        if i % 8 == 0:
            place(mus, bell(ch[0] / 2, 1.6), bt, .2)
        place(mus, kick(), bt, .48) if i % 4 == 0 else place(mus, noise(.05, .014), bt, .13)
    place(mus, hit(), 0, .5)
    for x in (shut, end + .4):
        place(mus, hit(.9), x, 1.0)
        for k in range(6):
            place(mus, click(), x - .26 + k * .045, 1.5)
    for k in range(10):
        place(mus, click(), opn + k * .055, 1.3)
        place(mus, click(), at(5, "पहला") + .05 + k * .05, .8)
    for x in (at(4, "तीन"), at(5, "पहला") - .1, at(5, "दूसरा") - .1, at(6, "अगले") - .1):
        place(mus, hit(.5), x, .55)
    for k in (3, 4, 6):
        place(mus, hit(), seg[k][0] - .12, .35)
    place(mus, riser(.7), at(3, "स्प्रेड") - .75, .2)
    venv = np.convolve(np.abs(vo), np.ones(4800) / 4800, mode="same")
    fade = np.ones(n); fade[-int(.6 * SR):] = np.linspace(1, 0, int(.6 * SR))
    mixd = (mus * (1 - .45 * np.clip(venv / .03, 0, 1)) * .8 + vo) * fade
    mixd /= max(1e-6, np.abs(mixd).max() / .92)
    with wave.open(os.path.join(pm, "audio.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mixd * 32767).astype(np.int16).tobytes())
    return pm, total


def check(folder):
    pm, total = build(folder)
    url = "file:///" + os.path.abspath(os.path.join(pm, "index.html")).replace("\\", "/")
    cd = os.path.join(pm, "check"); os.makedirs(cd, exist_ok=True)
    jobs = [(t, os.path.join(cd, f"f{i:03d}.jpg")) for i, t in enumerate(np.arange(0, total, .5))]
    with ProcessPoolExecutor(4) as ex:
        for f in [ex.submit(base.shoot, url, jobs[k::4], 75, os.path.join(folder, "thumb.jpg") if k == 0 else None) for k in range(4)]:
            f.result()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(cd, "f%03d.jpg"), "-frames:v", str(-(-len(jobs) // 18)), "-vf",
                    "scale=300:-1,tile=6x3:padding=6", os.path.join(pm, "sheet%d.jpg")], check=True)
    print("total", total, "frames", len(jobs))


if __name__ == "__main__":
    base.build = build
    check(sys.argv[1]) if "--check" in sys.argv else base.main(sys.argv[1], False)
