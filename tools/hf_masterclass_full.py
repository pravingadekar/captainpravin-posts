"""Full Forex Masterclass lesson (8-10 min) in the combined design, rendered as one HyperFrames project per part.

  python tools/masterclass_assets.py masterclass/<lesson> voice        # Sarvam sunny_hi_reels
  python tools/hf_masterclass_full.py masterclass/<lesson>              # writes hf/<part>/index.html + mix, chapters.txt
  python tools/hf_masterclass_full.py masterclass/<lesson> --render     # renders every part (skips parts with out.mp4)
  python tools/hf_masterclass_full.py masterclass/<lesson> --join       # joins hf/*/out.mp4 -> video.mp4

script.json: lesson, music{style,key,seed}, parts[{name,title,scenes[{id,kind,bg?,banner,say,cap,v{}}]}].
cap = Roman Hinglish line, *word* = green key word; it is split into 2-4 word caption chunks automatically.
Scene kinds: title money statement points player flow network sessions chart pair compare chips warning notebook
phone timeline. bg (where it applies): paper | green | navy | red.
"""
import json, os, re, subprocess, sys, wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_masterclass_paper as hp  # noqa: E402
from hf_masterclass_paper import (P, cap_html, paper_bg, green_bg, candles, candle_svg, esc, T, YEL, GRN, RED,  # noqa: E402
                                  DISC, scene_notebook, scene_exchange_paper)
from hf_lesson import SR, load_wav, trim, whoosh, pop, ding, boom  # noqa: E402

LEAD, GAP, END = 0.4, 0.55, 4.0

CSS2 = """
.big3{position:absolute;left:0;right:0;text-align:center;font-family:'Anton';color:#111;transform:skewX(-7deg);
 text-shadow:3px 3px 0 #f7c51e,6px 6px 0 #f7c51e,9px 9px 0 #e0ad10,12px 12px 0 #c99a0a,20px 24px 26px rgba(0,0,0,.3)}
.stl{position:absolute;left:0;right:0;text-align:center;font-family:'Anton';letter-spacing:.01em;opacity:0;transform:skewX(-6deg)}
.stl span{display:inline-block;padding:4px 30px 10px}
.stl.hl span{background:#22c55e;color:#111;box-shadow:10px 10px 0 #111}
.wcard{position:absolute;display:flex;align-items:center;gap:26px;padding:20px 36px;border-radius:22px;background:#fff;
 box-shadow:0 18px 36px rgba(0,0,0,.18),8px 8px 0 #111;font-family:'Anton';font-size:58px;color:#111;opacity:0}
.badge{flex:none;width:76px;height:76px;border-radius:50%;background:#f7c51e;color:#111;font:800 42px/76px 'Poppins';
 text-align:center;border:4px solid #111}
.pnum{position:absolute;width:330px;height:330px;border-radius:50%;background:#f7c51e;border:12px solid #111;
 font-family:'Anton';font-size:230px;line-height:300px;text-align:center;color:#111;box-shadow:16px 16px 0 #111}
.chip{position:absolute;padding:14px 32px;border-radius:16px;background:#fff;color:#111;font-family:'Anton';font-size:58px;
 box-shadow:7px 7px 0 #111;opacity:0;transform:skewX(-6deg)}
.npill{position:absolute;padding:12px 30px;border-radius:40px;background:#111;color:#f7c51e;font:800 32px 'Poppins';opacity:0}
.fbox{position:absolute;width:400px;height:190px;border-radius:26px;background:#f7c51e;border:6px solid #111;box-shadow:10px 10px 0 #111;
 display:flex;align-items:center;justify-content:center;text-align:center;font-family:'Anton';font-size:52px;color:#111;opacity:0}
.fbox small{position:absolute;top:-34px;left:24px;padding:2px 16px;border-radius:20px;background:#111;color:#fff;font:800 24px 'Poppins'}
.node{position:absolute;padding:12px 26px;border-radius:14px;background:#0f172a;border:3px solid #38bdf8;color:#fff;
 font-family:'Anton';font-size:40px;transform:translate(-50%,-50%);opacity:0;box-shadow:0 0 30px rgba(56,189,248,.35)}
.hub{position:absolute;left:960px;top:560px;width:260px;height:260px;margin:-130px 0 0 -130px;border-radius:50%;background:#f7c51e;
 border:10px solid #111;font-family:'Anton';font-size:96px;line-height:240px;text-align:center;color:#111;opacity:0;
 box-shadow:0 0 80px rgba(247,197,30,.55)}
.sbar{position:absolute;height:84px;border-radius:14px;transform-origin:0 50%}
.slab{position:absolute;left:70px;width:250px;text-align:right;font-family:'Anton';font-size:44px;color:#fff;opacity:0}
.hrs{position:absolute;font:800 22px 'Poppins';color:#94a3b8;transform:translateX(-50%)}
.hlband{position:absolute;top:250px;height:520px;background:rgba(247,197,30,.22);border:4px dashed #f7c51e;border-radius:16px;opacity:0}
.hltag{position:absolute;white-space:nowrap;padding:8px 22px;background:#f7c51e;color:#111;font-family:'Anton';font-size:40px;opacity:0;transform:translateX(-50%) skewX(-6deg)}
.pairbig{position:absolute;left:0;right:0;top:250px;text-align:center;font-family:'Anton';font-size:300px;line-height:1;color:#111;
 transform:skewX(-7deg);text-shadow:4px 4px 0 #f7c51e,8px 8px 0 #f7c51e,12px 12px 0 #c99a0a,24px 28px 30px rgba(0,0,0,.3)}
.pairbig span{display:inline-block;opacity:0}
.ccard{position:absolute;top:220px;width:700px;height:600px;border-radius:30px;background:#fff;box-shadow:0 24px 50px rgba(0,0,0,.2),10px 10px 0 #111;opacity:0;overflow:hidden}
.ccard h4{font-family:'Anton';font-weight:400;font-size:110px;text-align:center;color:#fff;padding:10px 0}
.crow{display:flex;align-items:center;gap:20px;margin:26px 40px 0;font:800 38px 'Poppins';color:#111;opacity:0}
.crow i{flex:none;width:22px;height:22px;border-radius:50%;font-style:normal}
.vs{position:absolute;left:960px;top:520px;width:170px;height:170px;margin:-85px 0 0 -85px;border-radius:50%;background:#111;color:#f7c51e;
 font-family:'Anton';font-size:84px;line-height:170px;text-align:center;opacity:0;border:8px solid #f7c51e}
.tdot{position:absolute;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#f7c51e;border:7px solid #111;opacity:0}
.tlab{position:absolute;width:380px;margin-left:-190px;text-align:center;opacity:0}
.tlab b{display:block;font-family:'Anton';font-weight:400;font-size:70px;color:#111}
.tlab span{font:800 28px 'Poppins';color:#334155}
.inote{position:absolute;right:56px;top:830px;font:800 18px 'Poppins';color:#94a3b8;letter-spacing:.1em}
"""


# ------------------------------------------------------------------ helpers
def chunks(cap, maxw=4, maxc=30):
    toks = re.findall(r"\*[^*]+\*|\S+", cap)
    out, cur = [], []
    for tk in toks:
        cur.append(tk)
        txt = " ".join(cur).replace("*", "")
        end = re.search(r"[.,?:!]$", tk.strip("*"))
        if len(cur) >= maxw or len(txt) >= maxc or (end and len(cur) >= 2):
            out.append(" ".join(cur))
            cur = []
    if cur:
        if len(cur) == 1 and out and len(out[-1].replace("*", "")) < 22:
            out[-1] += " " + cur[0]
        else:
            out.append(" ".join(cur))
    return out


def caps(p, sid, chunk_list, a, b):
    lens = [len(c.replace("*", "")) + 5 for c in chunk_list]
    starts, acc = [], a
    for i, c in enumerate(chunk_list):
        d = (b - a) * lens[i] / sum(lens)
        cid = f"{sid}c{i}"
        p.a(cap_html(cid, c.strip(".,:; ")))
        p.j(f'tl.fromTo("#{cid}",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.15,ease:"back.out(3)"}},{T(acc)});')
        if "*" in c:
            p.j(f'tl.fromTo("#{cid} .k",{{scaleX:0}},{{scaleX:1,duration:.18,ease:"power3.out",immediateRender:false}},{T(acc + .04)});')
        p.j(f'tl.set("#{cid}",{{opacity:0}},{T(acc + d - .02 if i < len(chunk_list) - 1 else b + .25)});')
        starts.append(acc)
        acc += d
    return starts


def beats(a, b, n, lead=.35, tail=1.0):
    s, e = a + lead, max(a + lead + .01, b - tail)
    return [s + (e - s) * i / max(1, n - 1) for i in range(n)] if n > 1 else [s]


def background(p, sid, bg, seed):
    if bg == "green":
        green_bg(p, sid)
        return True
    if bg == "navy":
        p.a('<div class="navy"></div><div class="ngrid"></div>')
    elif bg == "red":
        p.a('<div class="redbg"></div>')
    else:
        paper_bg(p, sid, seed)
    return False


def drift(p, sid, t, d):
    for i in range(4):
        p.j(f'tl.fromTo("#{sid}d{i}",{{rotation:"-=10",y:30}},{{rotation:"+=20",y:-30,duration:{T(d + .5)},ease:"none"}},{T(t)});')


def ink(bg):
    return "#fff" if bg in ("green", "navy", "red") else "#111"


def fit(text, width, base, k=.47):
    return int(min(base, width / max(1, k * len(text))))


# ------------------------------------------------------------------ scene kinds
def k_title(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    paper_bg(p, sid, 40 + len(sid))
    fs = fit(v["big"], 1500, 260)
    p.a(f'<div class="big3" id="{sid}bg3" style="top:{330 - fs // 2}px;font-size:{fs}px;line-height:1">{esc(v["big"])}</div>')
    p.a(f'<div class="tag" id="{sid}sub" style="left:0;right:0;margin:auto;width:max-content;top:{350 + fs // 2}px;font-size:66px">{esc(v["sub"])}</div>')
    if v.get("q"):
        p.a(f'<div class="q3d" id="{sid}q" style="left:1540px;top:520px;font-size:300px;line-height:1">?</div>')
        p.j(f'tl.fromTo("#{sid}q",{{scale:0,rotation:40}},{{scale:1,rotation:12,duration:.45,ease:"back.out(2)"}},{T(t + .7)});')
        p.j(f'tl.to("#{sid}q",{{y:-20,duration:1,yoyo:true,repeat:3,ease:"sine.inOut"}},{T(t + 1.2)});')
    p.j(f'tl.fromTo("#{sid}bg3",{{opacity:0,y:-260}},{{opacity:1,y:0,duration:.5,ease:"bounce.out"}},{T(t + .15)});')
    p.j(f'tl.fromTo("#{sid}sub",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:.35,ease:"power3.out"}},{T(t + .55)});')
    p.sfx += [(t + .45, "boom"), (t + .6, "pop")]
    return [t + .5]


def k_money(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    green_bg(p, sid)
    drift(p, sid, t, d)
    cash = v.get("cash", True)
    if cash:
        for i in range(6):
            p.a(f'<div class="note" id="{sid}n{i}" style="left:{1400 + (i % 2) * 14}px;top:{660 - i * 46}px;transform:rotate({-6 + (i % 3) * 2}deg)"></div>')
            p.j(f'tl.fromTo("#{sid}n{i}",{{opacity:0,y:-500}},{{opacity:1,y:0,duration:.35,ease:"bounce.out"}},{T(t + .3 + i * .1)});')
            p.sfx.append((t + .3 + i * .1, "pop"))
    full = f'{v.get("pre", "")}{v["num"]:.{v.get("dec", 0)}f}{v.get("suf", "")}'
    width = 1250 if cash else 1700
    fs = fit(full, width, 260, .5)
    left = 110 if cash else 0
    align = "" if cash else "right:0;text-align:center;"
    p.a(f'<div class="glow" id="{sid}num" style="position:absolute;left:{left}px;{align}top:{470 - fs // 2}px;font-size:{fs}px;line-height:1;opacity:0">'
        f'{esc(v.get("pre", ""))}<span id="{sid}cnt">0</span>{esc(v.get("suf", ""))}</div>')
    pl_left = "left:140px" if cash else "left:0;right:0;margin:auto;width:max-content"
    p.a(f'<div class="pill" id="{sid}pl" style="{pl_left};top:{500 + fs // 2}px">{esc(v["pill"])}</div>')
    at = a + (b - a) * .35
    p.j(f'tl.fromTo("#{sid}num",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},{T(at)});')
    p.j(f'''(function(){{var o={{v:0}},el=document.getElementById("{sid}cnt");
tl.to(o,{{v:{v["num"]},duration:.8,ease:"power2.out",onUpdate:function(){{el.textContent=o.v.toFixed({v.get("dec", 0)})}}}},{T(at)});}})();''')
    p.j(f'tl.fromTo("#{sid}pl",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T(at + .7)});')
    p.sfx += [(at + .28, "boom"), (at + .7, "ding")]
    return [at + .3]


def k_statement(p, sid, sc, t, d, a, b, st):
    v, bg = sc["v"], sc.get("bg", "paper")
    if background(p, sid, bg, 50 + len(sid)):
        drift(p, sid, t, d)
    lines, hl = v["lines"], v.get("hl", -1)
    n = len(lines)
    fss = [fit(x, 1650, 150 if i == hl else 120) for i, x in enumerate(lines)]
    total = sum(f * 1.25 for f in fss)
    y = 560 - total / 2
    times = beats(a, b, n, .3, 1.2)
    for i, x in enumerate(lines):
        cls = "stl hl" if i == hl else "stl"
        col = "#111" if i == hl else ink(bg)
        p.a(f'<div class="{cls}" id="{sid}l{i}" style="top:{y:.0f}px;font-size:{fss[i]}px;line-height:1.15;color:{col}"><span>{esc(x)}</span></div>')
        p.j(f'tl.fromTo("#{sid}l{i}",{{opacity:0,y:60,scale:.85}},{{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(2)"}},{T(times[i])});')
        p.sfx.append((times[i], "boom" if i == hl else "pop"))
        y += fss[i] * 1.25
    return [times[hl]] if 0 <= hl < n else []


def k_points(p, sid, sc, t, d, a, b, st):
    v, bg = sc["v"], sc.get("bg", "paper")
    if background(p, sid, bg, 60 + len(sid)):
        drift(p, sid, t, d)
    items = v["items"]
    n = len(items)
    top = 560 - (n * 135) / 2 + 20
    times = beats(a, b, n, .4, 1.0)
    for i, x in enumerate(items):
        mark = "✓" if v.get("check") else str(i + 1)
        style = "background:#22c55e;color:#fff;border-color:#111" if v.get("check") else ""
        p.a(f'<div class="wcard" id="{sid}p{i}" style="left:{420 + i * 50}px;top:{top + i * 135:.0f}px">'
            f'<div class="badge" style="{style}">{mark}</div>{esc(x)}</div>')
        p.j(f'tl.fromTo("#{sid}p{i}",{{opacity:0,x:-140}},{{opacity:1,x:0,duration:.32,ease:"back.out(2)"}},{T(times[i])});')
        p.sfx.append((times[i], "pop"))
    return [times[-1]]


def k_player(p, sid, sc, t, d, a, b, st):
    v, bg = sc["v"], sc.get("bg", "paper")
    if background(p, sid, bg, 70 + len(sid)):
        drift(p, sid, t, d)
    p.a(f'<div class="pnum" id="{sid}pn" style="left:140px;top:250px">{v["n"]}</div>')
    nfs = fit(v["name"], 1180, 150)
    col = "#fff" if bg in ("green", "navy", "red") else "#111"
    p.a(f'<div class="t3d" id="{sid}nm" style="left:560px;top:{300 - nfs // 4}px;font-size:{nfs}px;line-height:1;color:{col}">{esc(v["name"])}</div>')
    ex = v.get("ex", [])
    x = 580
    times = beats(a, b, len(ex) + 1, .9, 1.0)
    for i, e in enumerate(ex):
        w = 70 + len(e) * 27
        p.a(f'<div class="chip" id="{sid}x{i}" style="left:{x}px;top:510px;font-size:48px">{esc(e)}</div>')
        p.j(f'tl.fromTo("#{sid}x{i}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T(times[i])});')
        p.sfx.append((times[i], "pop"))
        x += w + 30
    p.a(f'<div class="npill" id="{sid}nt" style="left:580px;top:660px">{esc(v.get("note", ""))}</div>')
    p.j(f'tl.fromTo("#{sid}pn",{{scale:0,rotation:-90}},{{scale:1,rotation:0,duration:.5,ease:"back.out(1.8)"}},{T(t + .15)});')
    p.j(f'tl.fromTo("#{sid}nm",{{opacity:0,x:120}},{{opacity:1,x:0,duration:.4,ease:"power3.out"}},{T(t + .45)});')
    p.j(f'tl.fromTo("#{sid}nt",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T(times[-1])});')
    p.sfx += [(t + .2, "boom")]
    return [t + .5]


def k_flow(p, sid, sc, t, d, a, b, st):
    v, bg = sc["v"], sc.get("bg", "paper")
    if background(p, sid, bg, 80 + len(sid)):
        drift(p, sid, t, d)
    steps = v["steps"]
    n = len(steps)
    gap = 130
    total = n * 400 + (n - 1) * gap
    x0 = (1920 - total) / 2
    times = beats(a, b, n, .4, 1.0)
    svg = ['<svg style="position:absolute;left:0;top:0" width="1920" height="1080">']
    for i in range(n - 1):
        xa, xb = x0 + i * (400 + gap) + 410, x0 + (i + 1) * (400 + gap) - 14
        svg.append(f'<path id="{sid}ar{i}" d="M{xa:.0f} 540 L{xb - 30:.0f} 540" stroke="#111" stroke-width="14" stroke-linecap="round" '
                   f'stroke-dasharray="200" stroke-dashoffset="200" fill="none"/>'
                   f'<path id="{sid}ah{i}" d="M{xb - 46:.0f} 512 L{xb:.0f} 540 L{xb - 46:.0f} 568 Z" fill="#111" opacity="0"/>')
    svg.append('</svg>')
    p.a("".join(svg))
    for i, s in enumerate(steps):
        p.a(f'<div class="fbox" id="{sid}f{i}" style="left:{x0 + i * (400 + gap):.0f}px;top:445px"><small>STEP {i + 1}</small>{esc(s)}</div>')
        p.j(f'tl.fromTo("#{sid}f{i}",{{opacity:0,y:80,rotation:-6}},{{opacity:1,y:0,rotation:0,duration:.35,ease:"back.out(2)"}},{T(times[i])});')
        p.sfx.append((times[i], "pop"))
        if i < n - 1:
            p.j(f'tl.to("#{sid}ar{i}",{{attr:{{"stroke-dashoffset":0}},duration:.35,ease:"power2.out"}},{T(times[i] + .3)});')
            p.j(f'tl.to("#{sid}ah{i}",{{opacity:1,duration:.1}},{T(times[i] + .6)});')
    return [times[-1]]


def k_network(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    p.a('<div class="navy"></div><div class="ngrid"></div>')
    nodes = v["nodes"]
    n = len(nodes)
    pos = [(960 + 640 * np.cos(2 * np.pi * i / n - np.pi / 2), 560 + 290 * np.sin(2 * np.pi * i / n - np.pi / 2)) for i in range(n)]
    times = beats(a, b, n, .8, 1.2)
    svg = ['<svg style="position:absolute;left:0;top:0" width="1920" height="1080">']
    for i, (x, y) in enumerate(pos):
        svg.append(f'<line id="{sid}ln{i}" x1="960" y1="560" x2="{x:.0f}" y2="{y:.0f}" stroke="#38bdf8" stroke-width="5" '
                   f'stroke-dasharray="800" stroke-dashoffset="800" opacity=".7"/>')
        j = (i + 1) % n
        svg.append(f'<line id="{sid}rl{i}" x1="{x:.0f}" y1="{y:.0f}" x2="{pos[j][0]:.0f}" y2="{pos[j][1]:.0f}" stroke="#f7c51e" '
                   f'stroke-width="3" stroke-dasharray="12 12" opacity="0"/>')
    svg.append('</svg>')
    p.a("".join(svg))
    p.a(f'<div class="hub" id="{sid}hub">{esc(v["center"])}</div>')
    p.j(f'tl.fromTo("#{sid}hub",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.45,ease:"back.out(2)"}},{T(t + .3)});')
    for i, ((x, y), name) in enumerate(zip(pos, nodes)):
        p.a(f'<div class="node" id="{sid}nd{i}" style="left:{x:.0f}px;top:{y:.0f}px">{esc(name)}</div>')
        p.j(f'tl.to("#{sid}ln{i}",{{attr:{{"stroke-dashoffset":0}},duration:.35}},{T(times[i] - .2)});')
        p.j(f'tl.fromTo("#{sid}nd{i}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{T(times[i])});')
        p.sfx.append((times[i], "pop"))
    end = times[-1] + .3
    for i in range(n):
        p.j(f'tl.to("#{sid}rl{i}",{{opacity:.8,duration:.2}},{T(end + i * .05)});')
    p.j(f'tl.to("#{sid}hub",{{scale:1.12,duration:.25,yoyo:true,repeat:1}},{T(end)});')
    p.sfx += [(t + .35, "boom"), (end, "ding")]
    return [end]


def k_sessions(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    p.a('<div class="navy"></div><div class="ngrid"></div>')
    X0, X1 = 360, 1820
    X = lambda h: X0 + (X1 - X0) * h / 24  # noqa: E731
    for h in range(0, 25, 3):
        lab = f"{(h % 12) or 12}{'AM' if h % 24 < 12 else 'PM'}"
        p.a(f'<div class="hrs" style="left:{X(h):.0f}px;top:790px">{lab}</div>')
        p.a(f'<div style="position:absolute;left:{X(h):.0f}px;top:240px;width:2px;height:540px;background:rgba(255,255,255,.08)"></div>')
    cols = ["#38bdf8", "#f472b6", "#22c55e", "#f7c51e"]
    fast = v.get("fast")
    times = [t + .3 + i * .15 for i in range(len(v["rows"]))] if fast else beats(a, b, len(v["rows"]), .5, 1.5)
    for i, (name, s, e) in enumerate(v["rows"]):
        y = 270 + i * 125
        p.a(f'<div class="slab" id="{sid}sl{i}" style="top:{y + 12}px">{esc(name)}</div>')
        segs = [(s, min(e, 24))] + ([(0, e - 24)] if e > 24 else [])
        for k, (s1, e1) in enumerate(segs):
            p.a(f'<div class="sbar" id="{sid}sb{i}{k}" style="left:{X(s1):.0f}px;top:{y}px;width:{X(e1) - X(s1):.0f}px;background:{cols[i % 4]}"></div>')
            p.j(f'tl.fromTo("#{sid}sb{i}{k}",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"power3.out"}},{T(times[i] + k * .3)});')
        p.j(f'tl.fromTo("#{sid}sl{i}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.3}},{T(times[i])});')
        p.sfx.append((times[i], "pop"))
    if v.get("hl"):
        hs, he, lab = v["hl"]
        at = a + (b - a) * .3
        p.a(f'<div class="hlband" id="{sid}hb" style="left:{X(hs):.0f}px;width:{X(he) - X(hs):.0f}px"></div>')
        p.a(f'<div class="hltag" id="{sid}ht" style="left:{(X(hs) + X(he)) / 2:.0f}px;top:200px">{esc(lab)}</div>')
        p.a(f'<div class="hltag" id="{sid}ht2" style="left:{(X(hs) + X(he)) / 2:.0f}px;top:830px;background:#22c55e">6:30 PM - 10:30 PM IST</div>')
        p.j(f'tl.fromTo("#{sid}hb",{{opacity:0,scaleY:0}},{{opacity:1,scaleY:1,duration:.4,ease:"power3.out"}},{T(at)});')
        p.j(f'tl.fromTo("#{sid}ht",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T(at + .3)});')
        p.j(f'tl.fromTo("#{sid}ht2",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T(at + .5)});')
        p.sfx += [(at, "boom"), (at + .5, "ding")]
        return [at + .1]
    return []


def k_chart(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    p.a('<div class="navy"></div><div class="ngrid"></div>')
    cs, raw = candles(8, 6, 4 + len(sid), 150, 290, 880, 420)
    start, step, dec = v.get("start", 1.085), v.get("step", .0005), v.get("dec", 4)
    scale = step / .0005
    conv = lambda x: start + (x - 1.0850) * scale  # noqa: E731
    up_t, dn_t = a + (b - a) * .35, a + (b - a) * .62
    hx, hy = cs[7][0] + cs[7][1] / 2, cs[7][4]
    ux0, uy0 = cs[0][0], cs[0][5] + 10
    lx, ly = cs[-1][0] + cs[-1][1] / 2, cs[-1][5] + 10
    p.a(f'''<svg id="{sid}ch" style="position:absolute;left:0;top:0" width="1920" height="1080" viewBox="0 0 1920 1080">
<rect x="90" y="180" width="1080" height="640" rx="26" fill="rgba(15,23,42,.85)" stroke="rgba(255,255,255,.12)" stroke-width="2"/>
<text x="140" y="250" font-family="Anton" font-size="56" fill="#fff">{esc(v["pair"])}</text>
<text id="{sid}px" x="1120" y="250" text-anchor="end" font-family="Anton" font-size="56" fill="{GRN}">{start:.{dec}f}</text>
{candle_svg(sid, "k", cs)}
<path id="{sid}au" d="M{ux0:.0f} {uy0 + 40:.0f} Q {(ux0 + hx) / 2:.0f} {uy0 + 60:.0f} {hx - 30:.0f} {hy - 20:.0f}" fill="none" stroke="{GRN}"
 stroke-width="10" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>
<path id="{sid}ad" d="M{hx + 30:.0f} {hy - 30:.0f} Q {(hx + lx) / 2 + 40:.0f} {hy - 40:.0f} {lx + 30:.0f} {ly + 10:.0f}" fill="none" stroke="{RED}"
 stroke-width="10" stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900"/>
<text x="1120" y="800" text-anchor="end" font-family="Poppins" font-weight="800" font-size="18" fill="#64748b" letter-spacing="2">{esc(v.get("note", ""))}</text>
</svg>''')
    rows = v.get("rows", [])
    if v.get("callouts"):
        p.a(f'<div class="call" id="{sid}cu" style="left:200px;top:700px;background:{GRN}">BUYERS NE UPAR DHAKELA</div>')
        p.a(f'<div class="call" id="{sid}cd" style="left:660px;top:330px;background:{RED};color:#fff">SELLERS NE NEECHE</div>')
    marks = []
    for r in rows:
        low = r.lower()
        marks.append(("▲", GRN) if "upar" in low or "zyada" in low and "demand" in low else ("▼", RED) if "neeche" in low else
                     (r.split()[0][:3].upper(), "#f7c51e") if "currency" in low else ("•", "#38bdf8"))
    p.a(f'<div class="icard" id="{sid}ic"><h3>{esc(v.get("title", "CURRENCY PAIR"))}</h3>' + "".join(
        f'<div class="irow" id="{sid}r{i}"><div class="dot" style="background:{c};font-size:{18 if len(s) > 1 else 24}px">{esc(s)}</div>{esc(x)}</div>'
        for i, ((s, c), x) in enumerate(zip(marks, rows))) + '</div>')
    p.j(f'tl.fromTo("#{sid}ch",{{opacity:0,y:80}},{{opacity:1,y:0,duration:.5,ease:"power3.out"}},{T(t + .1)});')
    p.j(f'tl.fromTo("#{sid}ic",{{opacity:0,x:120}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{T(t + .4)});')
    for i, at in enumerate(beats(a, b, len(rows), .5, .8)):
        p.j(f'tl.fromTo("#{sid}r{i}",{{opacity:0,x:40}},{{opacity:1,x:0,duration:.3,ease:"back.out(2)"}},{T(at)});')
        p.sfx.append((at, "pop"))
    for i in range(len(cs)):
        at = (t + .6 + i * (up_t + .6 - t - .6) / 8) if i < 8 else (dn_t + (i - 8) * .16)
        p.j(f'tl.fromTo("#{sid}k{i}",{{opacity:0,scaleY:0,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,duration:.2,ease:"back.out(2)"}},{T(at)});')
    peak, last = conv(raw[7][3]), conv(raw[-1][3])
    p.j(f'''(function(){{var o={{v:{start}}},el=document.getElementById("{sid}px");
tl.to(o,{{v:{peak:.6f},duration:{T(up_t + .6 - t - .6)},ease:"none",onUpdate:function(){{el.textContent=o.v.toFixed({dec})}}}},{T(t + .6)});
tl.to(o,{{v:{last:.6f},duration:1.0,ease:"none",onUpdate:function(){{el.textContent=o.v.toFixed({dec})}}}},{T(dn_t)});}})();''')
    p.j(f'tl.set("#{sid}px",{{attr:{{fill:"{RED}"}}}},{T(dn_t)});')
    p.j(f'tl.to("#{sid}au",{{attr:{{"stroke-dashoffset":0}},duration:.6,ease:"power2.out"}},{T(up_t)});')
    p.j(f'tl.to("#{sid}ad",{{attr:{{"stroke-dashoffset":0}},duration:.6,ease:"power2.out"}},{T(dn_t + .2)});')
    if v.get("callouts"):
        p.j(f'tl.fromTo("#{sid}cu",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T(up_t + .4)});')
        p.j(f'tl.fromTo("#{sid}cd",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T(dn_t + .5)});')
    p.sfx += [(up_t + .4, "ding"), (dn_t + .5, "boom")]
    return [up_t + .4, dn_t + .5]


def k_pair(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    paper_bg(p, sid, 90)
    p.a(f'<div class="pairbig" id="{sid}pb"><span id="{sid}b1">{esc(v["base"])}</span><span id="{sid}sl" style="color:#94a3b8">/</span>'
        f'<span id="{sid}b2">{esc(v["quote"])}</span></div>')
    p.a(f'<div class="tag" id="{sid}tb" style="left:330px;top:640px;font-size:60px">BASE CURRENCY<small>Pehli currency</small></div>')
    p.a(f'<div class="tag g" id="{sid}tq" style="left:1130px;top:640px;font-size:60px">QUOTE CURRENCY<small>Doosri currency</small></div>')
    t1, t2 = a + (b - a) * .55, a + (b - a) * .78
    p.j(f'tl.fromTo("#{sid}b1",{{opacity:0,x:-300}},{{opacity:1,x:0,duration:.4,ease:"back.out(1.6)"}},{T(t + .2)});')
    p.j(f'tl.fromTo("#{sid}b2",{{opacity:0,x:300}},{{opacity:1,x:0,duration:.4,ease:"back.out(1.6)"}},{T(t + .45)});')
    p.j(f'tl.fromTo("#{sid}sl",{{opacity:0,scale:3}},{{opacity:1,scale:1,duration:.3}},{T(t + .8)});')
    p.j(f'tl.fromTo("#{sid}tb",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T(t1)});')
    p.j(f'tl.to("#{sid}b1",{{color:"#e0ad10",duration:.2}},{T(t1)});')
    p.j(f'tl.fromTo("#{sid}tq",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T(t2)});')
    p.j(f'tl.to("#{sid}b2",{{color:"#16a34a",duration:.2}},{T(t2)});')
    p.sfx += [(t + .25, "whoosh"), (t + .5, "whoosh"), (t1, "pop"), (t2, "pop")]
    return [t1, t2]


def k_compare(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    paper_bg(p, sid, 95)
    cmap = {"green": "#16a34a", "red": "#dc2626"}
    for side, x, key in (("L", 170, "left"), ("R", 1050, "right")):
        c = v[key]
        p.a(f'<div class="ccard" id="{sid}{side}" style="left:{x}px"><h4 style="background:{cmap[c["color"]]}">{esc(c["title"])}</h4>'
            + "".join(f'<div class="crow" id="{sid}{side}r{i}"><i style="background:{cmap[c["color"]]}"></i>{esc(r)}</div>'
                      for i, r in enumerate(c["rows"])) + '</div>')
    p.a(f'<div class="vs" id="{sid}vs">VS</div>')
    tl_, tr_ = a + (b - a) * .3, a + (b - a) * .62
    p.j(f'tl.fromTo("#{sid}L",{{opacity:0,x:-200,rotation:-4}},{{opacity:1,x:0,rotation:0,duration:.4,ease:"back.out(1.6)"}},{T(tl_)});')
    p.j(f'tl.fromTo("#{sid}R",{{opacity:0,x:200,rotation:4}},{{opacity:1,x:0,rotation:0,duration:.4,ease:"back.out(1.6)"}},{T(tr_)});')
    p.j(f'tl.fromTo("#{sid}vs",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.3,ease:"back.out(3)"}},{T(tr_ + .3)});')
    for side, base in (("L", tl_), ("R", tr_)):
        for i in range(len(v["left" if side == "L" else "right"]["rows"])):
            p.j(f'tl.fromTo("#{sid}{side}r{i}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.25}},{T(base + .35 + i * .25)});')
    p.sfx += [(tl_, "whoosh"), (tr_, "whoosh"), (tr_ + .3, "boom")]
    return [tr_ + .3]


def k_chips(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    green_bg(p, sid)
    drift(p, sid, t, d)
    items = v["items"]
    per = 4
    times = beats(a, b, len(items), .5, 1.2)
    rows = [items[i:i + per] for i in range(0, len(items), per)]
    k = 0
    for r, row in enumerate(rows):
        w = 340
        x0 = (1920 - (len(row) * w + (len(row) - 1) * 40)) / 2
        for c, it in enumerate(row):
            p.a(f'<div class="chip" id="{sid}c{k}x" style="left:{x0 + c * (w + 40):.0f}px;top:{300 + r * 170}px;width:{w}px;text-align:center;font-size:66px">{esc(it)}</div>')
            p.j(f'tl.fromTo("#{sid}c{k}x",{{opacity:0,scale:.3,rotation:-10}},{{opacity:1,scale:1,rotation:0,duration:.3,ease:"back.out(2.5)"}},{T(times[k])});')
            p.sfx.append((times[k], "pop"))
            k += 1
    if v.get("note"):
        p.a(f'<div class="npill" id="{sid}nt" style="left:0;right:0;margin:auto;width:max-content;top:{320 + len(rows) * 170}px">{esc(v["note"])}</div>')
        p.j(f'tl.fromTo("#{sid}nt",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3}},{T(times[-1] + .3)});')
    return [times[-1]]


def k_warning(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    p.a('<div class="redbg"></div>')
    p.a(f'''<svg id="{sid}w" style="position:absolute;left:130px;top:210px" width="520" height="470" viewBox="0 0 560 500">
<path d="M280 20 L540 470 L20 470 Z" fill="#f7c51e" stroke="#111" stroke-width="22" stroke-linejoin="round"/>
<rect x="258" y="160" width="44" height="190" rx="20" fill="#111"/><circle cx="280" cy="405" r="27" fill="#111"/></svg>''')
    fs = fit(v["head"], 1080, 170, .56)
    p.a(f'<div class="t3d" id="{sid}rk" style="left:740px;top:{300 - fs // 2}px;font-size:{fs}px;line-height:1;color:#fff">{esc(v["head"])}</div>')
    cards = v.get("cards", [])
    times = beats(a, b, len(cards) + 1, .3, 1.0)
    for i, c in enumerate(cards):
        p.a(f'<div class="fcard" id="{sid}f{i}" style="left:{760 + i * 180}px;top:{470 + i * 160}px;font-size:56px">'
            f'<div class="chk" style="background:{"#ef4444" if i == 0 else "#22c55e"}">{"!" if i == 0 else "✓"}</div>{esc(c)}</div>')
        p.j(f'tl.fromTo("#{sid}f{i}",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},{T(times[i + 1])});')
        p.sfx.append((times[i + 1], "pop"))
    p.j(f'tl.fromTo("#{sid}w",{{scale:0,rotation:-20,transformOrigin:"50% 60%"}},{{scale:1,rotation:0,duration:.45,ease:"back.out(2.5)"}},{T(t + .15)});')
    p.j(f'tl.to("#{sid}w",{{rotation:6,duration:.08,yoyo:true,repeat:5,ease:"sine.inOut"}},{T(times[0])});')
    p.j(f'tl.fromTo("#{sid}rk",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},{T(times[0])});')
    p.sfx += [(t + .2, "boom"), (times[0] + .25, "boom")]
    return [times[0] + .28]


def k_notebook(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    sc2 = dict(sc, rows=v["rows"], sheet=v["sheet"])
    st5 = beats(a, b, 4, .2, 1.8)
    out = scene_notebook(p, sid, sc2, t, d, st5)
    p.h = [h.replace(">LESSON 1</div>", f'>{esc(v.get("stamp", "LESSON 1"))}</div>') if f'id="{sid}big"' in h else h for h in p.h]
    return out


def k_phone(p, sid, sc, t, d, a, b, st):
    st5 = beats(a, b, 5, .2, 1.2)
    return scene_exchange_paper(p, sid, sc, t, d, st5)


def k_timeline(p, sid, sc, t, d, a, b, st):
    v = sc["v"]
    paper_bg(p, sid, 99)
    items = v["items"]
    n = len(items)
    xs = [260 + i * (1400 / (n - 1)) for i in range(n)]
    p.a(f'<svg style="position:absolute;left:0;top:0" width="1920" height="1080"><line id="{sid}tl" x1="200" y1="560" x2="1720" y2="560" '
        f'stroke="#111" stroke-width="12" stroke-linecap="round" stroke-dasharray="1600" stroke-dashoffset="1600"/></svg>')
    p.j(f'tl.to("#{sid}tl",{{attr:{{"stroke-dashoffset":0}},duration:1.2,ease:"power2.inOut"}},{T(t + .2)});')
    times = beats(a, b, n, .6, 1.0)
    for i, ((yr, txt), x) in enumerate(zip(items, xs)):
        up = i % 2 == 0
        top = 290 if up else 610
        p.a(f'<div class="tdot" id="{sid}td{i}" style="left:{x:.0f}px;top:560px"></div>')
        p.a(f'<div class="tlab" id="{sid}tx{i}" style="left:{x:.0f}px;top:{top}px"><b>{esc(yr)}</b><span>{esc(txt)}</span></div>')
        p.j(f'tl.fromTo("#{sid}td{i}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.25,ease:"back.out(3)"}},{T(times[i])});')
        p.j(f'tl.fromTo("#{sid}tx{i}",{{opacity:0,y:{-40 if up else 40}}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T(times[i] + .1)});')
        p.sfx.append((times[i], "pop"))
    return [times[1]] if n > 1 else []


def k_subscribe(p, sid, sc, t, d, a, b, st):
    """Channel card; cursor clicks SUBSCRIBE (turns SUBSCRIBED) then the bell (rings), timed to the caption words."""
    paper_bg(p, sid, 77)
    ch = chunks(sc["cap"])
    find = lambda w, dflt: next((st[i] for i, c in enumerate(ch) if w in c.lower()), dflt)  # noqa: E731
    t_sub = find("subscribe", a + (b - a) * .45) + .15
    t_bell = max(find("bell", a + (b - a) * .65) + .15, t_sub + .9)
    p.a(f'''<div id="{sid}card" style="position:absolute;left:330px;top:250px;width:1260px;height:440px;border-radius:36px;background:#fff;
 box-shadow:0 30px 60px rgba(0,0,0,.18),12px 12px 0 #111;opacity:0">
<div style="position:absolute;left:60px;top:60px;width:220px;height:220px;border-radius:50%;background:#f7c51e;border:10px solid #111;
 font-family:Anton;font-size:110px;line-height:200px;text-align:center;color:#111">CP</div>
<div style="position:absolute;left:330px;top:58px;font-family:Anton;font-size:86px;color:#111;line-height:1">TRADE WITH CAPTAIN PRAVIN</div>
<div style="position:absolute;left:334px;top:165px;font:800 34px Poppins;color:#64748b">@tradewithcaptainpravin · Forex Masterclass</div>
<div id="{sid}btn" style="position:absolute;left:330px;top:250px;width:560px;height:130px;border-radius:65px;background:#e11d1d;color:#fff;
 font-family:Anton;font-size:72px;line-height:130px;text-align:center;box-shadow:0 12px 0 #8f1010">SUBSCRIBE</div>
<div id="{sid}done" style="position:absolute;left:330px;top:250px;width:560px;height:130px;border-radius:65px;background:#e5e7eb;color:#374151;
 font-family:Anton;font-size:72px;line-height:130px;text-align:center;opacity:0">SUBSCRIBED ✓</div>
<svg id="{sid}bell" style="position:absolute;left:940px;top:245px" width="140" height="140" viewBox="0 0 100 100">
<circle cx="50" cy="50" r="48" fill="#111"/><path d="M50 20c-12 0-20 9-20 21v14l-7 9h54l-7-9V41c0-12-8-21-20-21z" fill="#f7c51e"/>
<circle cx="50" cy="72" r="7" fill="#f7c51e"/></svg>
</div>''')
    p.a(f'<svg id="{sid}cur" style="position:absolute;left:0;top:0;opacity:0" width="90" height="110" viewBox="0 0 30 36">'
        f'<path d="M2 2 L2 28 L9 21 L14 33 L19 31 L14 19 L24 19 Z" fill="#fff" stroke="#111" stroke-width="2.4" stroke-linejoin="round"/></svg>')
    p.a(f'<div class="npill" id="{sid}nt" style="left:0;right:0;margin:auto;width:max-content;top:740px;font-size:40px">'
        f'AGLA LESSON MISS NAHI HOGA</div>')
    p.j(f'tl.fromTo("#{sid}card",{{opacity:0,y:120,scale:.9}},{{opacity:1,y:0,scale:1,duration:.45,ease:"back.out(1.7)"}},{T(t + .2)});')
    p.j(f'tl.to("#{sid}btn",{{scale:1.06,duration:.35,yoyo:true,repeat:3,ease:"sine.inOut"}},{T(t + .8)});')
    # cursor: enter from bottom right, click subscribe, then bell
    p.j(f'tl.fromTo("#{sid}cur",{{opacity:0,x:1700,y:1000}},{{opacity:1,x:900,y:600,duration:.6,ease:"power2.out"}},{T(t_sub - .7)});')
    p.j(f'tl.to("#{sid}cur",{{scale:.8,duration:.08,yoyo:true,repeat:1}},{T(t_sub - .1)});')
    p.j(f'tl.to("#{sid}btn",{{scale:.92,duration:.08,yoyo:true,repeat:1}},{T(t_sub - .1)});')
    p.j(f'tl.set("#{sid}btn",{{opacity:0}},{T(t_sub)});tl.set("#{sid}done",{{opacity:1}},{T(t_sub)});')
    p.j(f'tl.fromTo("#{sid}done",{{scale:1.15}},{{scale:1,duration:.3,ease:"back.out(3)"}},{T(t_sub)});')
    p.j(f'tl.to("#{sid}cur",{{x:1350,y:560,duration:.45,ease:"power2.inOut"}},{T(t_bell - .55)});')
    p.j(f'tl.to("#{sid}cur",{{scale:.8,duration:.08,yoyo:true,repeat:1}},{T(t_bell - .1)});')
    p.j(f'tl.to("#{sid}bell",{{rotation:18,duration:.07,yoyo:true,repeat:9,ease:"sine.inOut",transformOrigin:"50% 20%"}},{T(t_bell)});')
    p.j(f'tl.fromTo("#{sid}nt",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,ease:"back.out(2)"}},{T(t_bell + .4)});')
    p.j(f'tl.to("#{sid}cur",{{opacity:0,duration:.3}},{T(t_bell + .8)});')
    p.sfx += [(t + .25, "whoosh"), (t_sub, "pop"), (t_sub + .05, "ding"), (t_bell, "ding"), (t_bell + .4, "pop")]
    return [t_sub, t_bell]


KINDS = {"subscribe": k_subscribe, "title": k_title, "money": k_money, "statement": k_statement, "points": k_points, "player": k_player,
         "flow": k_flow, "network": k_network, "sessions": k_sessions, "chart": k_chart, "pair": k_pair,
         "compare": k_compare, "chips": k_chips, "warning": k_warning, "notebook": k_notebook, "phone": k_phone,
         "timeline": k_timeline}


# ------------------------------------------------------------------ build
def wipe(p, wid, at, seed, start_mid=False):
    pts = " ".join(f"{y:.0f},{x:.0f}" for x, y in (map(float, q.split(",")) for q in hp.torn(1200, 1100, seed, jag=70, step=50).split()))
    p.a(f'<svg class="wipe" id="{wid}" viewBox="0 0 1100 1200"><polygon points="{pts}" fill="{YEL}"/></svg>')
    if start_mid:
        p.j(f'tl.fromTo("#{wid}",{{x:400}},{{x:2000,duration:.375,ease:"power2.out"}},0);')
    else:
        p.j(f'tl.fromTo("#{wid}",{{x:-1200}},{{x:2000,duration:.75,ease:"power2.inOut"}},{T(at - .375)});')


def build_part(folder, s, k, part, music, offset, last):
    name = part["name"]
    hf = os.path.join(folder, "hf", name)
    os.makedirs(os.path.join(hf, "assets", "fonts"), exist_ok=True)
    import shutil
    shutil.copy(os.path.join(HERE, "fonts", "Poppins-ExtraBold.ttf"), os.path.join(hf, "assets", "fonts"))
    p, t, voices, cuts = P(), 0.0, [], []
    for sc in part["scenes"]:
        sid = sc["id"]
        v = trim(load_wav(os.path.join(folder, "voice", sid + ".wav")))
        vd = len(v) / SR
        d = LEAD + vd + GAP
        a, b = t + LEAD, t + LEAD + vd
        p.a(f'<div class="sc" id="{sid}"><div class="cam" id="{sid}cam"><div class="cam" id="{sid}pun">')
        capp = P()
        st = caps(capp, sid, chunks(sc["cap"]), a, b)
        punches = KINDS[sc["kind"]](p, sid, sc, t, d, a, b, st)
        if sc.get("banner"):
            p.a(f'<div class="banner" id="{sid}ban">{esc(sc["banner"])}</div>')
            p.j(f'tl.fromTo("#{sid}ban",{{opacity:0,scaleX:0,transformOrigin:"0% 50%"}},{{opacity:1,scaleX:1,duration:.35,ease:"power3.out"}},{T(t + .2)});')
            p.sfx.append((t + .2, "pop"))
        p.a('</div></div>')
        p.h += capp.h
        p.js += capp.js
        p.a('</div>')
        p.j(f'tl.set("#{sid}",{{opacity:1}},{T(t)});tl.set("#{sid}",{{opacity:0}},{T(t + d)});')
        p.j(f'tl.fromTo("#{sid}cam",{{scale:1}},{{scale:1.05,duration:{T(d)},ease:"none"}},{T(t)});')
        last_p = -9
        for pt in sorted(punches):
            if pt - last_p > .4 and pt < t + d - .3:
                p.j(f'tl.fromTo("#{sid}pun",{{scale:1}},{{scale:1.06,duration:.12,yoyo:true,repeat:1,ease:"power2.out",immediateRender:false}},{T(pt)});')
                last_p = pt
        voices.append((a, v))
        if t > 0:
            cuts.append(t)
        t += d
    if last:
        p.a('<div class="sc" id="endc"><div class="cam">')
        paper_bg(p, "end", 51)
        p.a(f'''<div class="end1" id="e1">TRADE WITH <b>CAPTAIN PRAVIN</b></div>
<div class="end2" id="e2"><span>FOREX MASTERCLASS</span> &nbsp;ZERO SE PRO</div><div class="end3" id="e3">{esc(DISC)}</div></div></div>''')
        p.j(f'tl.set("#endc",{{opacity:1}},{T(t)});')
        for i, kk in enumerate(["e1", "e2", "e3"]):
            p.j(f'tl.fromTo("#{kk}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.6)"}},{T(t + .3 + i * .25)});')
        cuts.append(t)
        total = round(t + END, 3)
    else:
        total = round(t, 3)
    for i, c in enumerate(cuts):
        wipe(p, f"wp{i}", c, 70 + k * 13 + i)
        p.sfx.append((c - .3, "whoosh"))
    if k > 0:
        wipe(p, "wpin", 0, 60 + k, start_mid=True)
    if not last:
        wipe(p, "wpout", total, 61 + k)
        p.sfx.append((total - .3, "whoosh"))

    n = int(total * SR) + SR
    vo, fx = np.zeros(n, np.float32), np.zeros(n, np.float32)
    for at, v in voices:
        i = int(at * SR)
        vo[i:i + len(v)] += v[: n - i]
    bank = {"whoosh": whoosh(), "pop": pop(), "ding": ding(), "boom": boom()}
    for at, kk in p.sfx:
        x, i = bank[kk] * .42, int(max(0, at) * SR)
        fx[i:i + len(x)] += x[: n - i]
    i0 = int(offset * SR)
    mu = music[i0:i0 + n]
    mu = np.pad(mu, (0, n - len(mu)))
    win = int(.3 * SR)
    cs = np.concatenate([[0], np.cumsum((np.abs(vo) > .02).astype(np.float64))])
    idx = np.arange(n)
    duck = (cs[np.clip(idx + win // 2, 0, n)] - cs[np.clip(idx - win // 2, 0, n)]) / win
    mix = vo + fx + mu * (0.26 - 0.17 * np.clip(duck * 3, 0, 1))
    mix = (np.clip(mix, -1, 1) * 32767 * .95).astype(np.int16)
    with wave.open(os.path.join(hf, "assets", "mix.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(mix.tobytes())  # noqa: E702
    doc = f'''<!doctype html>
<html lang="hi"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{hp.CSS}{CSS2}</style></head>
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
    return total


def part_len(folder, part, last):
    t = 0.0
    for sc in part["scenes"]:
        v = trim(load_wav(os.path.join(folder, "voice", sc["id"] + ".wav")))
        t += LEAD + len(v) / SR + GAP
    return t + (END if last else 0)


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    parts = s["parts"]
    if "--join" in sys.argv:
        lst = os.path.join(folder, "hf", "join.txt")
        with open(lst, "w") as f:
            for pt in parts:
                f.write(f"file '{pt['name']}/out.mp4'\n")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", os.path.join(folder, "video.mp4")], check=True)
        print("joined", os.path.join(folder, "video.mp4"))
        return
    if "--render" in sys.argv:
        for pt in parts:
            d = os.path.join(folder, "hf", pt["name"])
            if os.path.exists(os.path.join(d, "out.mp4")):
                continue
            print("render", pt["name"], flush=True)
            r = subprocess.run("npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4", cwd=d, shell=True,
                               capture_output=True, text=True)
            print([ln for ln in r.stdout.splitlines() if "MB ·" in ln] or r.stdout[-800:] + r.stderr[-800:], flush=True)
        return
    lens = [part_len(folder, pt, i == len(parts) - 1) for i, pt in enumerate(parts)]
    total = sum(lens)
    m = s.get("music", {})
    mp = os.path.join(folder, "hf", "music.wav")
    os.makedirs(os.path.dirname(mp), exist_ok=True)
    if not os.path.exists(mp):
        subprocess.run([sys.executable, os.path.join(HERE, "masterclass_music.py"), mp, str(int(total) + 3),
                        "--style", m.get("style", "corporate"), "--key", str(m.get("key", 0)), "--seed", str(m.get("seed", 1))], check=True)
    music = load_wav(mp)
    off, chap = 0.0, []
    only = [a for a in sys.argv[2:] if not a.startswith("--")]
    for k, pt in enumerate(parts):
        chap.append(f"{int(off // 60)}:{int(off % 60):02d} {pt['title']}")
        if not only or pt["name"] in only:
            got = build_part(folder, s, k, pt, music, off, k == len(parts) - 1)
            print(pt["name"], "len", round(got, 2), flush=True)
        off += lens[k]
    open(os.path.join(folder, "chapters.txt"), "w", encoding="utf-8").write("\n".join(chap) + "\n")
    print("total", round(total, 1), "s")


if __name__ == "__main__":
    main()
