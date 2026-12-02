"""Dark 9:16 quiz reel: "Abhi BUY karoge?" on a forming double bottom. A/B/C options + 3-2-1 countdown -> answer WAIT ->
neckline close confirms -> long-position box (R:R 1:2). Built on hf_reel_dark.Reel.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_quiz_db.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4

Math: entry 58.6 (close above neckline 57.6), SL 55.0 (below the pullback low 55.4), TP 65.8 (prior high area).
Risk 3.6, reward 7.2 = 1:2.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import Reel, G, R, Y, W, T, esc, pop, ding, boom, whoosh, riser  # noqa: E402

CS = [(66, 64.6, 66.4, 64.2), (64.6, 62.4, 65, 62), (62.4, 60.8, 62.8, 60.4), (60.8, 58.4, 61.2, 58), (58.4, 55.2, 58.8, 54.8),
      (55.2, 52.6, 55.6, 51.8), (52.6, 54.6, 55, 52.3), (54.6, 56.4, 56.8, 54.2), (56.4, 57.2, 57.6, 55.9), (57.2, 55.6, 57.5, 55.2),
      (55.6, 54, 56, 53.6), (54, 52.8, 54.3, 52.0), (52.8, 54.6, 55, 52.5), (54.6, 56, 56.3, 54.2), (56, 57.2, 57.5, 55.7),
      (57.2, 55.8, 57.4, 55.4), (55.8, 58.6, 59, 55.6), (58.6, 59.8, 60.2, 58.2), (59.8, 59.2, 60.4, 58.8), (59.2, 61.6, 62, 59),
      (61.6, 63.4, 63.8, 61.2), (63.4, 64.8, 65.2, 63), (64.8, 66, 66.4, 64.5)]
N = len(CS)
QUIZ, CONF = 13, 16
LOWS = [5, 11]
NECK, ENTRY, SL, TP = 57.6, 58.6, 55.0, 65.8
P0, P1, YT, YB = 50, 68, 470, 1100
CX0, CSTEP, CW = 50, 42, 28
EXTRA_GAP = 2.4                     # countdown pause after the quiz question


def px(i):
    return CX0 + i * CSTEP


def py(p):
    return YB - (p - P0) / (P1 - P0) * (YB - YT)


class Quiz(Reel):
    def __init__(self, folder, s):
        super().__init__(folder, s)
        self.seg = [self.seg[0]] + [(a + EXTRA_GAP, b + EXTRA_GAP) for a, b in self.seg[1:]]
        self.total = round(self.total + EXTRA_GAP, 2)

    def svg(self, sid, body):
        self.el.append(f'<svg id="{sid}" class="chart" width="{W}" height="1920" viewBox="0 0 {W} 1920">{body}</svg>')

    def chart(self, show_at, hide_at):
        grid = "".join(f'<line x1="40" y1="{py(p):.0f}" x2="{W - 40}" y2="{py(p):.0f}" stroke="#ffffff0d" stroke-width="2"/>'
                       for p in range(51, 68, 3))
        cs = ""
        for i, (o, c, hi, lo) in enumerate(CS):
            col = G if c >= o else R
            x = px(i)
            top, bot = py(max(o, c)), py(min(o, c))
            cs += (f'<g id="k{i}" style="filter:drop-shadow(0 0 6px {col}88)"><line x1="{x + CW / 2}" y1="{py(hi):.0f}" '
                   f'x2="{x + CW / 2}" y2="{py(lo):.0f}" stroke="{col}" stroke-width="4"/><rect x="{x}" y="{top:.0f}" width="{CW}" '
                   f'height="{max(bot - top, 5):.0f}" rx="4" fill="{col}"/></g>')
        self.svg("cv", grid + cs)
        self.js.append('tl.set("#cv",{opacity:0},0);')
        self.js.append(f'tl.to("#cv",{{opacity:1,duration:0.25}},{T(show_at)});')
        for i in range(N):
            self.js.append(f'tl.set("#k{i}",{{opacity:0}},0);')
            if i <= QUIZ:
                self.js.append(f'tl.fromTo("#k{i}",{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,'
                               f'duration:0.16,ease:"back.out(2)",immediateRender:false}},{T(show_at + 1.1 * i / QUIZ)});')
        self.hide("#cv", hide_at)

    def show(self, i, at, big=False):
        self.js.append(f'tl.fromTo("#k{i}",{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,'
                       f'duration:{0.35 if big else 0.16},ease:"back.out(2)",immediateRender:false}},{T(at)});')
        self.sfx.append((pop(0.05, 700 if big else 1100), at, 0.5 if big else 0.25))

    def ring(self, rid, cx, cy, col, at, until, r=36):
        self.svg(rid, f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="none" stroke="{col}" stroke-width="6" '
                      f'style="filter:drop-shadow(0 0 12px {col})"/>')
        self.js.append(f'tl.set("#{rid}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("#{rid}",{{opacity:0,scale:2,svgOrigin:"{cx:.0f} {cy:.0f}"}},{{opacity:1,scale:1,duration:0.35,'
                       f'ease:"back.out(2)",immediateRender:false}},{T(at)});')
        self.sfx.append((pop(0.05, 1200), at, 0.35))
        self.hide(f"#{rid}", until)

    # ---------------------------------------------------------------- chapters
    def c1(self, end):
        a, e = self.seg[0]
        d = e - a
        self.chart(0.1, end)
        qx, qy = px(QUIZ) + CW / 2, py(CS[QUIZ][2]) - 40
        self.svg("qa", f'<text x="{qx:.0f}" y="{qy:.0f}" text-anchor="middle" style="font:900 90px Poppins" fill="{Y}">?</text>')
        self.js.append('tl.set("#qa",{opacity:0},0);')
        self.js.append(f'tl.fromTo("#qa",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,ease:"back.out(3)",immediateRender:false}},{T(1.3)});')
        self.js.append(f'tl.to("#qa",{{y:-12,duration:0.35,yoyo:true,repeat:5,ease:"sine.inOut"}},{T(1.6)});')
        self.hide("#qa", self.seg[1][0] - 0.2)
        opts = [("A", "BUY", G), ("B", "SELL", R), ("C", "WAIT", Y)]
        self.el.append('<div id="opts">' + "".join(
            f'<div id="op{j}" class="op"><b style="background:{c}">{k}</b>{t}</div>' for j, (k, t, c) in enumerate(opts)) + '</div>')
        oa = a + d * 0.45
        self.js.append('tl.set("#opts",{opacity:1},0);')
        for j in range(3):
            self.js.append(f'tl.set("#op{j}",{{opacity:0}},0);')
            self.js.append(f'tl.fromTo("#op{j}",{{opacity:0,y:40,scale:0.6}},{{opacity:1,y:0,scale:1,duration:0.35,ease:"back.out(2.5)",'
                           f'immediateRender:false}},{T(oa + 0.35 * j)});')
            self.sfx.append((pop(0.05, 1000 + 200 * j), oa + 0.35 * j, 0.4))
        # countdown in the extra gap
        c0 = e + 0.25
        for j, n in enumerate(["3", "2", "1"]):
            cid = f"cd{j}"
            self.el.append(f'<div id="{cid}" class="cd">{n}</div>')
            at = c0 + 0.8 * j
            self.js.append(f'tl.fromTo("#{cid}",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:0.25,ease:"power4.out",'
                           f'immediateRender:false}},{T(at)});')
            self.js.append(f'tl.to("#{cid}",{{opacity:0,scale:0.7,duration:0.2}},{T(at + 0.6)});')
            self.sfx.append((pop(0.06, 900 - 150 * j), at, 0.6))
        # answer
        aa = self.seg[1][0] + 0.1
        self.js.append(f'tl.to(["#op0","#op1"],{{opacity:0.25,scale:0.92,duration:0.25}},{T(aa)});')
        self.js.append(f'tl.to("#op2",{{background:"#fbbf2433",borderColor:"{Y}",scale:1.12,duration:0.3,ease:"back.out(3)"}},{T(aa)});')
        self.sfx.append((ding(), aa, 0.7))
        self.particles(aa + 0.05, int(W * 0.82), 1200, 20, cols=(Y, G, "#ffffff"))
        self.hide("#opts", self.seg[2][0] - 0.2)

    def c2(self):
        a, e = self.seg[1]
        d = e - a
        out = self.seg[2][0] - 0.2
        for j, i in enumerate(LOWS):
            self.ring(f"lw{j}", px(i) + CW / 2, py(CS[i][3]) + 6, G, a + d * (0.3 + 0.1 * j), self.seg[3][0] - 0.2)
        self.tagbox("db2", "DOUBLE BOTTOM?", px(6) - 40, py(50.6), G, a + d * 0.45, self.seg[3][0] - 0.2)
        y = py(NECK)
        self.svg("nk", f'<line x1="40" y1="{y:.0f}" x2="{W - 40}" y2="{y:.0f}" stroke="#e2e8f0" stroke-width="4" stroke-dasharray="16 10"/>'
                       f'<text x="{W - 46}" y="{y - 14:.0f}" text-anchor="end" class="ll" fill="#e2e8f0" style="font-size:28px">NECKLINE</text>')
        self.js.append('tl.set("#nk",{opacity:0},0);')
        self.js.append(f'tl.fromTo("#nk",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.35,ease:"expo.out",immediateRender:false}},'
                       f'{T(a + d * 0.7)});')
        self.sfx.append((whoosh(0.35), a + d * 0.7, 0.45))
        self.hide("#nk", self.seg[3][0] - 0.2)
        self.tagbox("nb2", "अभी टूटी नहीं ✕", px(QUIZ) - 260, py(NECK) - 120, R, a + d * 0.78, out)

    def c3(self):
        a, e = self.seg[2]
        d = e - a
        out = self.seg[3][0] - 0.2
        self.show(14, a + d * 0.05)
        self.show(15, a + d * 0.15)
        ca = a + d * 0.32
        self.show(CONF, ca, big=True)
        self.ring("cf", px(CONF) + CW / 2, py(CS[CONF][1]), G, ca + 0.3, out, r=40)
        self.tagbox("cl3", "✓ CLOSE ऊपर", px(CONF) + 50, py(CS[CONF][1]) - 30, G, ca + 0.35, out)
        self.sfx.append((ding(), ca + 0.35, 0.5))
        self.tagbox("gs3", "पहले = अंदाज़ा", 60, 400, Y, a + d * 0.7, out)

    def c4(self):
        a, e = self.seg[3]
        d = e - a
        end = e + 0.15
        x0, x1 = px(CONF), W - 40
        yt, ye, ys = py(TP), py(ENTRY), py(SL)
        self.svg("pos", f'<rect x="{x0}" y="{yt:.0f}" width="{x1 - x0}" height="{ye - yt:.0f}" fill="{G}" opacity="0.26" stroke="{G}" stroke-width="3"/>'
                        f'<rect x="{x0}" y="{ye:.0f}" width="{x1 - x0}" height="{ys - ye:.0f}" fill="{R}" opacity="0.26" stroke="{R}" stroke-width="3"/>'
                        f'<line x1="{x0}" y1="{ye:.0f}" x2="{x1}" y2="{ye:.0f}" stroke="#fff" stroke-width="4"/>'
                        f'<text x="{x1 - 10}" y="{yt + 36:.0f}" text-anchor="end" class="ll" fill="{G}" style="font-size:28px">TARGET</text>'
                        f'<text x="{x1 - 10}" y="{ys + 34:.0f}" text-anchor="end" class="ll" fill="{R}" style="font-size:28px">STOP LOSS</text>')
        self.js.append('tl.set("#pos",{opacity:0},0);')
        self.js.append(f'tl.fromTo("#pos",{{opacity:0,scaleY:0.2,svgOrigin:"{x0} {ye:.0f}"}},{{opacity:1,scaleY:1,duration:0.5,'
                       f'ease:"back.out(1.6)",immediateRender:false}},{T(a + d * 0.05)});')
        self.sfx.append((riser(0.5), a + d * 0.05, 0.35))
        self.hide("#pos", end)
        r = (TP - ENTRY) / (ENTRY - SL)
        self.el.append(f'<div id="rr4" class="rr"><i>RISK : REWARD</i>1 : {r:g}</div>')
        self.js.append(f'tl.fromTo("#rr4",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:0.3,ease:"power4.out",'
                       f'immediateRender:false}},{T(a + d * 0.4)});')
        self.sfx.append((ding(), a + d * 0.4, 0.5))
        self.hide("#rr4", end)
        for j, i in enumerate(range(CONF + 1, N)):
            self.show(i, a + d * 0.45 + 0.18 * j)
        self.el.append(f'<div id="rk4">100% नहीं · <b>RISK 1%</b></div>')
        ra = a + d * 0.72
        self.js.append(f'tl.fromTo("#rk4",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(2.5)",'
                       f'immediateRender:false}},{T(ra)});')
        self.sfx.append((pop(0.08, 500), ra, 0.5))
        self.hide("#rk4", end)

    def c5(self):
        a, e = self.seg[4]
        d = e - a
        self.el.append(f'<div id="end5"><div class="logo">CP</div><div class="bn">TRADE WITH<br>CAPTAIN PRAVIN</div>'
                       f'<div class="ck" style="letter-spacing:0;font:900 44px HindiUI">आपका जवाब: A, B या C? 👇</div>'
                       f'<div class="cbox"><i></i><span id="typ"></span><u id="cur">|</u></div>'
                       f'<div class="row5"><div id="sv5">📌 SAVE</div><div id="fol">+ FOLLOW</div></div></div>')
        self.js.append(f'tl.fromTo("#end5",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.5,ease:"expo.out",'
                       f'immediateRender:false}},{T(a - 0.1)});')
        ta = a + d * 0.12
        self.js.append(f'tl.set("#typ",{{innerHTML:"C"}},{T(ta)});')
        self.sfx.append((pop(0.03, 2200), ta, 0.3))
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
#bg{{background:radial-gradient(circle at 50% 45%,#0d1a12 0%,#050806 55%,#000 100%) !important}}
#grid{{opacity:.5}}
#opts{{position:absolute;left:50px;right:50px;top:1160px;display:flex;gap:22px;opacity:0}}
.op{{flex:1;padding:16px 0 18px;border-radius:26px;border:4px solid #ffffff44;background:#0e0e0e;text-align:center;
 font:900 52px 'Poppins';color:#fff}}
.op b{{display:inline-block;width:56px;height:56px;line-height:58px;border-radius:50%;color:#111;margin-right:14px;font-size:34px;
 vertical-align:middle}}
.cd{{position:absolute;left:0;right:0;top:520px;text-align:center;font:900 300px/1 'Poppins';color:#fff;
 text-shadow:0 0 60px {Y};opacity:0}}
.rr{{position:absolute;left:0;right:0;margin:0 auto;width:520px;top:380px;padding:10px 0 16px;border-radius:28px;border:5px solid {G};
 background:#0b0b0bee;text-align:center;font:900 96px/1.05 'Poppins';color:{G};box-shadow:0 0 50px {G}77;opacity:0}}
.rr i{{display:block;font:800 28px 'Poppins';font-style:normal;letter-spacing:.25em;color:#ffffffaa;margin-top:6px}}
#rk4{{position:absolute;left:120px;right:120px;top:1170px;padding:20px;border-radius:30px;background:#0e0e0e;border:4px solid {Y};
 text-align:center;font:900 56px 'HindiUI','Poppins';color:#fff;box-shadow:0 0 40px {Y}55;opacity:0}}
#rk4 b{{color:{Y}}}
.row5{{display:flex;gap:30px;justify-content:center;margin-top:60px}}
#sv5{{padding:20px 50px;border-radius:24px;background:#ffffff;color:#0b0b0b;font:900 56px 'Poppins';opacity:0}}
.row5 #fol{{margin-top:0}}
.cbox{{text-align:center !important}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    print("R:R", (TP - ENTRY) / (ENTRY - SL))
    D.CSS += EXTRA
    D.KEYS.extend(["वेट", "बाय", "सेल", "नेकलाइन", "डबल", "बॉटम", "कन्फ़र्म", "अंदाज़ा", "टारगेट", "सेव"])
    r = Quiz(folder, s)
    r.chrome()
    r.el = [x.replace('<div class="live"><i></i>LIVE · 15m · EXAMPLE CHART</div>',
                      '<div class="live" style="color:#ffffff88">EXAMPLE CHART · NOT LIVE</div>')
             .replace('<span class="tk">BUY</span>', '<span class="tk g">BUY</span>')
             .replace('<span class="tk">WAIT</span>', '<span class="tk y">WAIT</span>')
             .replace('<span class="tk">Neckline</span>', '<span class="tk g">Neckline</span>')
             .replace('<span class="tk">R:R</span>', '<span class="tk g">R:R</span>') for x in r.el]
    end = r.seg[3][1] + 0.15
    r.c1(end); r.c2(); r.c3(); r.c4(); r.c5()
    r.captions()
    r.write(D.music(folder))


if __name__ == "__main__":
    main()
