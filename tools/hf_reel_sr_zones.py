"""Dark 9:16 hook reel: "Support Resistance sahi kaise banaye? Line nahi, zone". Thin line -> SL hit by a wick ->
support zone (wicks + bodies) -> 3 touches + resistance zone -> SL below the zone with buffer. Built on hf_reel_dark.Reel.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_sr_zones.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import Reel, G, R, Y, W, T, esc, pop, ding, boom, whoosh, riser  # noqa: E402

O, B = "#ff8a3d", "#38bdf8"
# (open, close, high, low): range between support zone 48-50.4 and resistance zone 62.2-63.8
CS = [(60, 58, 60.6, 57.4), (58, 56, 58.5, 55.4), (56, 53.5, 56.4, 53), (53.5, 51.5, 54, 51), (51.5, 50.4, 52, 49.8),
      (50.4, 51.6, 51.9, 48.6), (51.6, 54.5, 55, 51.2), (54.5, 57.5, 58, 54), (57.5, 60, 60.4, 57), (60, 62.2, 62.8, 59.6),
      (62.2, 61, 63.8, 60.5), (61, 58.5, 61.4, 58), (58.5, 55.5, 59, 55), (55.5, 53, 56, 52.4), (53, 50.8, 53.4, 50.2),
      (50.8, 52, 52.3, 48.2), (52, 55, 55.4, 51.6), (55, 58.2, 58.6, 54.6), (58.2, 61.5, 62, 57.8), (61.5, 60.4, 63.6, 60),
      (60.4, 57.6, 60.8, 57.2), (57.6, 54.6, 58, 54.2), (54.6, 52, 55, 51.6), (52, 50.5, 52.4, 50), (50.5, 51.8, 52.1, 48.0),
      (51.8, 54.8, 55.2, 51.4), (54.8, 57.6, 58, 54.4), (57.6, 60.2, 60.6, 57.2)]
N = len(CS)
SWEEP = 24
LINE, SL_LINE, SL_SMART = 50.4, 49.6, 47.0
SUP = (48.0, 50.4)
RES = (62.2, 63.8)
S_TOUCH, R_TOUCH = [5, 15, 24], [10, 19]
P0, P1, YT, YB = 44, 68, 470, 1330
CX0, CSTEP, CW = 60, 34, 24


def px(i):
    return CX0 + i * CSTEP


def py(p):
    return YB - (p - P0) / (P1 - P0) * (YB - YT)


class SR(Reel):
    def svg(self, sid, body):
        self.el.append(f'<svg id="{sid}" class="chart" width="{W}" height="1920" viewBox="0 0 {W} 1920">{body}</svg>')

    def chart(self, k, show_at, hide_at, build_n=None, build_dur=1.4):
        grid = "".join(f'<line x1="40" y1="{py(p):.0f}" x2="{W - 40}" y2="{py(p):.0f}" stroke="#ffffff0d" stroke-width="2"/>'
                       for p in range(45, 68, 4))
        cs = ""
        for i, (o, c, hi, lo) in enumerate(CS):
            col = G if c >= o else R
            x = px(i)
            top, bot = py(max(o, c)), py(min(o, c))
            cs += (f'<g id="k{k}_{i}" style="filter:drop-shadow(0 0 6px {col}88)"><line x1="{x + CW / 2}" y1="{py(hi):.0f}" '
                   f'x2="{x + CW / 2}" y2="{py(lo):.0f}" stroke="{col}" stroke-width="4"/><rect x="{x}" y="{top:.0f}" '
                   f'width="{CW}" height="{max(bot - top, 5):.0f}" rx="4" fill="{col}"/></g>')
        self.svg(f"cv{k}", f'{grid}<g id="under{k}"></g>{cs}')
        self.js.append(f'tl.set("#cv{k}",{{opacity:0}},0);')
        self.js.append(f'tl.to("#cv{k}",{{opacity:1,duration:0.25}},{T(show_at)});')
        if build_n:
            for i in range(N):
                self.js.append(f'tl.set("#k{k}_{i}",{{opacity:0}},0);')
                if i < build_n:
                    self.js.append(f'tl.fromTo("#k{k}_{i}",{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,'
                                   f'duration:0.16,ease:"back.out(2)",immediateRender:false}},{T(show_at + build_dur * i / build_n)});')
        self.js.append(f'tl.to("#cv{k}",{{opacity:0,duration:0.25}},{T(hide_at)});')
        self.js.append(f'tl.set("#cv{k}",{{visibility:"hidden"}},{T(hide_at + 0.26)});')

    def show(self, k, i, at, big=False):
        self.js.append(f'tl.fromTo("#k{k}_{i}",{{opacity:0,scaleY:0.1,transformOrigin:"50% 100%"}},{{opacity:1,scaleY:1,'
                       f'duration:{0.35 if big else 0.16},ease:"back.out(2)",immediateRender:false}},{T(at)});')
        self.sfx.append((pop(0.05, 700 if big else 1100), at, 0.5 if big else 0.25))

    def hl(self, hid, price, col, label, at, until, w=4, dash="14 10", lx=None, below=False):
        y = py(price)
        lx = W - 40 - 14 * len(label) * 1.6 if lx is None else lx
        ty = y + 40 if below else y - 14
        self.svg(hid, f'<line x1="40" y1="{y:.0f}" x2="{W - 40}" y2="{y:.0f}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"/>'
                      f'<text x="{lx:.0f}" y="{ty:.0f}" class="ll" fill="{col}">{esc(label)}</text>')
        self.js.append(f'tl.set("#{hid}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("#{hid}",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.35,ease:"expo.out",immediateRender:false}},{T(at)});')
        self.sfx.append((whoosh(0.35), at, 0.4))
        self.hide(f"#{hid}", until)

    def zone(self, zid, lo, hi, col, label, at, until, lx=60):
        y0, y1 = py(hi), py(lo)
        self.svg(zid, f'<rect id="{zid}r" x="40" y="{y0:.0f}" width="{W - 80}" height="{y1 - y0:.0f}" rx="10" fill="{col}" '
                      f'opacity="0.22" stroke="{col}" stroke-width="3"/>'
                      f'<text x="{lx}" y="{(y0 + y1) / 2 + 12:.0f}" class="ll" fill="{col}" style="font-size:34px">{esc(label)}</text>')
        self.js.append(f'tl.set("#{zid}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("#{zid}",{{opacity:0,scaleY:0,transformOrigin:"50% 50%"}},{{opacity:1,scaleY:1,duration:0.45,'
                       f'ease:"back.out(1.8)",immediateRender:false}},{T(at)});')
        self.js.append(f'tl.to("#{zid}r",{{opacity:0.36,duration:0.4,yoyo:true,repeat:3}},{T(at + 0.5)});')
        self.sfx.append((riser(0.45), at, 0.35))
        self.hide(f"#{zid}", until)

    def ring(self, rid, cx, cy, col, at, until, label=None):
        lab = (f'<circle cx="{cx:.0f}" cy="{cy + 62:.0f}" r="22" fill="{col}"/><text x="{cx:.0f}" y="{cy + 72:.0f}" '
               f'text-anchor="middle" style="font:900 28px Poppins" fill="#111">{label}</text>') if label else ""
        self.svg(rid, f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="34" fill="none" stroke="{col}" stroke-width="6" '
                      f'style="filter:drop-shadow(0 0 12px {col})"/>{lab}')
        self.js.append(f'tl.set("#{rid}",{{opacity:0}},0);')
        self.js.append(f'tl.fromTo("#{rid}",{{opacity:0,scale:2,svgOrigin:"{cx:.0f} {cy:.0f}"}},{{opacity:1,scale:1,duration:0.35,'
                       f'ease:"back.out(2)",immediateRender:false}},{T(at)});')
        self.sfx.append((pop(0.05, 1200), at, 0.35))
        self.hide(f"#{rid}", until)

    # ---------------------------------------------------------------- chapters
    def c1(self):
        a, e = self.seg[0]
        d = e - a
        out = self.seg[1][0] - 0.25
        self.chart(1, 0.1, out, build_n=SWEEP, build_dur=1.2)
        self.hl("ln1", LINE, "#e2e8f0", "SUPPORT LINE", 1.0, out, w=3, dash="0")
        self.hl("sl1", SL_LINE, R, "YOUR SL", 1.5, out, below=True)
        hit = a + d * 0.32
        self.show(1, SWEEP, hit - 0.15, big=True)
        self.stamp("st1", "SL HIT", hit, hit + 1.2, col=R, top=560)
        for j, i in enumerate(range(SWEEP + 1, N)):
            self.show(1, i, hit + 1.2 + 0.2 * j)
        self.tagbox("up1", "फिर ऊपर 😩", px(N - 1) - 230, py(62), Y, hit + 1.6, out)

    def c2(self):
        a, e = self.seg[1]
        d = e - a
        end = self.seg[3][1] + 0.15
        self.chart(2, a - 0.2, end)
        self.hl("ln2", LINE, "#e2e8f099", "LINE ✕", a, a + d * 0.45, w=3, dash="0")
        for j, i in enumerate(S_TOUCH):
            self.ring(f"w2_{j}", px(i) + CW / 2, py(CS[i][3]), O, a + d * (0.25 + 0.06 * j), a + d * 0.62)
        self.tagbox("wk2", "विक यहाँ तक", px(S_TOUCH[1]) - 40, py(46.4), O, a + d * 0.3, a + d * 0.62)
        self.zone("sz", *SUP, G, "SUPPORT ZONE", a + d * 0.55, end, lx=W - 360)
        self.sfx.append((ding(), a + d * 0.55, 0.45))

    def c3(self):
        a, e = self.seg[2]
        d = e - a
        out = self.seg[3][0] - 0.2
        for j, i in enumerate(S_TOUCH):
            self.ring(f"t3_{j}", px(i) + CW / 2, py(CS[i][3]), G, a + d * (0.08 + 0.12 * j), out, label=str(j + 1))
        self.tagbox("st3", "3 TOUCH = मज़बूत", px(7), py(46.2), G, a + d * 0.42, out)
        self.sfx.append((ding(), a + d * 0.42, 0.4))
        self.zone("rz", *RES, R, "RESISTANCE ZONE", a + d * 0.65, self.seg[3][1] + 0.15, lx=W - 420)
        for j, i in enumerate(R_TOUCH):
            self.ring(f"r3_{j}", px(i) + CW / 2, py(CS[i][2]), R, a + d * (0.75 + 0.08 * j), out)

    def c4(self):
        a, e = self.seg[3]
        d = e - a
        end = e + 0.15
        self.hl("bad4", 49.2, "#ff3b5caa", "", a + d * 0.05, a + d * 0.4)
        self.tagbox("bt4", "✕ ज़ोन के अंदर SL", 60, py(45.4), R, a + d * 0.08, a + d * 0.38)
        sa = a + d * 0.38
        y0, y1 = py(SUP[0]), py(SL_SMART)
        self.svg("buf4", f'<rect x="40" y="{y0:.0f}" width="{W - 80}" height="{y1 - y0:.0f}" fill="{Y}" opacity="0.15"/>'
                         f'<text x="{W - 200}" y="{(y0 + y1) / 2 + 10:.0f}" class="ll" fill="{Y}" style="font-size:26px">BUFFER</text>')
        self.js.append('tl.set("#buf4",{opacity:0},0);')
        self.js.append(f'tl.fromTo("#buf4",{{opacity:0}},{{opacity:1,duration:0.3,immediateRender:false}},{T(sa)});')
        self.hide("#buf4", end)
        self.hl("sl4", SL_SMART, G, "✓ SL: ज़ोन के नीचे", sa + 0.15, end, lx=60, below=True)
        self.sfx.append((ding(), sa + 0.15, 0.45))
        ba = a + d * 0.7
        self.el.append(f'<div id="br4">ज़ोन के नीचे <b>CLOSE</b> = सपोर्ट टूटा</div>')
        self.js.append(f'tl.fromTo("#br4",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.4,ease:"back.out(2.5)",'
                       f'immediateRender:false}},{T(ba)});')
        self.sfx.append((pop(0.08, 500), ba, 0.5))
        self.hide("#br4", end)

    def c5(self):
        a, e = self.seg[4]
        d = e - a
        self.el.append(f'<div id="end5"><div class="logo">CP</div><div class="bn">TRADE WITH<br>CAPTAIN PRAVIN</div>'
                       f'<div class="ck" style="letter-spacing:0;font:900 44px HindiUI">आप लाइन खींचते हो या ज़ोन? 👇</div>'
                       f'<div class="cbox"><i></i><span id="typ"></span><u id="cur">|</u></div>'
                       f'<div class="row5"><div id="sv5">📌 SAVE</div><div id="fol">+ FOLLOW</div></div></div>')
        self.js.append(f'tl.fromTo("#end5",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.5,ease:"expo.out",'
                       f'immediateRender:false}},{T(a - 0.1)});')
        ta = a + d * 0.12
        for j, ch in enumerate(["Z", "ZO", "ZON", "ZONE"]):
            self.js.append(f'tl.set("#typ",{{innerHTML:"{ch}"}},{T(ta + 0.15 * j)});')
            self.sfx.append((pop(0.03, 2200), ta + 0.15 * j, 0.3))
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
#bg{{background:radial-gradient(circle at 50% 45%,#0a1420 0%,#05080c 55%,#000 100%) !important}}
#grid{{opacity:.5}}
#br4{{position:absolute;left:80px;right:80px;top:400px;padding:22px 20px;border-radius:30px;background:#0e0e0e;border:4px solid {R};
 text-align:center;font:900 54px 'HindiUI','Poppins';color:#fff;box-shadow:0 0 40px {R}55;opacity:0}}
#br4 b{{color:{R}}}
.row5{{display:flex;gap:30px;justify-content:center;margin-top:60px}}
#sv5{{padding:20px 50px;border-radius:24px;background:#ffffff;color:#0b0b0b;font:900 56px 'Poppins';opacity:0}}
.row5 #fol{{margin-top:0}}
.cbox{{text-align:center !important}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    D.CSS += EXTRA
    D.KEYS.extend(["ज़ोन", "लाइन", "सपोर्ट", "रेज़िस्टेंस", "विक", "बॉडी", "टच", "बफ़र", "सेव", "हिट"])
    r = SR(folder, s)
    r.chrome()
    r.el = [x.replace('<div class="live"><i></i>LIVE · 15m · EXAMPLE CHART</div>',
                      '<div class="live" style="color:#ffffff88">EXAMPLE CHART · NOT LIVE</div>')
             .replace('<span class="tk">ज़ोन?</span>', '<span class="tk g">ज़ोन?</span>')
             .replace('<span class="tk">ज़ोन</span>', '<span class="tk g">ज़ोन</span>')
             .replace('<span class="tk">2-3</span>', '<span class="tk y">2-3</span>')
             .replace('<span class="tk">टच</span>', '<span class="tk y">टच</span>')
             .replace('<span class="tk">बाहर</span>', '<span class="tk g">बाहर</span>') for x in r.el]
    r.c1(); r.c2(); r.c3(); r.c4(); r.c5()
    r.captions()
    r.write(D.music(folder))


if __name__ == "__main__":
    main()
