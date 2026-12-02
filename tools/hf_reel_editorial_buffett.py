"""Editorial-style 9:16 story reel (cream paper, serif headlines, red accent, Hindi karaoke words): how Warren Buffett
built his wealth, then the lesson for a trader. Same look as reels/2026-12-01-ai-chart-editorial.
No photo or likeness of the real person: only text, numbers, icons and illustrative charts.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_editorial_buffett.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4

Needs <folder>/script.json chapters c1..c6 and voice/c1..c6.wav.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
from hf_reel_dark import Reel, W, H, T, esc, pop, ding, whoosh, boom, music  # noqa: E402
from hf_lesson import word_times  # noqa: E402

RED, GRN, INK, MUT = "#c8322b", "#1f8a4c", "#1d1d1f", "#8a8580"
CREAM, PINK, MINT = "#f2eee6", "#f4ddd6", "#e6f2ea"
RED_W = ["निन्यानवे", "डर", "बेच", "गंवाओ", "मत", "दौड़", "नहीं।", "गिरा,"]
GRN_W = ["धैर्य", "कंपाउंडिंग", "पचपन", "दो", "स्टॉप", "कमेंट", "पचास", "बीस", "छोटा"]


class Ed(Reel):
    def head(self, k, tag, title_html, until):
        a = self.seg[k - 1][0] - 0.3
        self.el.append(f'<div id="hd{k}" class="hd"><div class="tg">{tag}</div><div class="tt">{title_html}</div></div>')
        self.js.append(f'tl.fromTo("#hd{k}",{{opacity:0,y:-24}},{{opacity:1,y:0,duration:0.35,ease:"expo.out",'
                       f'immediateRender:false}},{T(max(a, 0.05))});')
        self.out(f"#hd{k}", until)

    def pop_in(self, sel, at, sfx=True, y=30):
        self.js.append(f'tl.fromTo("{sel}",{{opacity:0,y:{y},scale:0.92}},{{opacity:1,y:0,scale:1,duration:0.35,'
                       f'ease:"back.out(2)",immediateRender:false}},{T(at)});')
        if sfx:
            self.sfx.append((pop(0.06, 1200), at, 0.35))

    def out(self, sel, at):
        self.js.append(f'tl.to("{sel}",{{opacity:0,duration:0.2}},{T(at - 0.2)});')
        self.js.append(f'tl.set("{sel}",{{visibility:"hidden"}},{T(at)});')

    def draw(self, sel, at, dur, length=3000):
        self.js.append(f'tl.fromTo("{sel}",{{strokeDashoffset:{length}}},{{strokeDashoffset:0,duration:{dur:.2f},'
                       f'ease:"power1.inOut",immediateRender:false}},{T(at)});')

    def stamp(self, sel, at, rot=-12):
        self.js.append(f'tl.fromTo("{sel}",{{opacity:0,scale:2.2,rotation:{rot}}},{{opacity:1,scale:1,rotation:{rot},'
                       f'duration:0.28,ease:"power4.in",immediateRender:false}},{T(at)});')
        self.sfx.append((boom(), at + 0.2, 0.45))

    def frame(self):
        self.el.append('<div id="rule"><i id="ruler"></i></div>')
        self.js.append(f'tl.fromTo("#ruler",{{scaleX:0}},{{scaleX:1,duration:{self.total:.2f},ease:"none"}},0);')
        self.el.append('<div id="foot"><b>Sirf education ke liye | Investment advice nahi</b>'
                       '<span>AI voice | Illustrative charts | Past results = future guarantee nahi</span></div>')
        ends = [self.seg[k + 1][0] - 0.15 for k in range(len(self.seg) - 1)] + [self.total + 1]
        bgs = [CREAM, CREAM, CREAM, CREAM, PINK, MINT]
        for k in range(1, len(self.seg)):
            if bgs[k] != bgs[k - 1]:
                self.js.append(f'tl.to("#bg",{{background:"{bgs[k]}",duration:0.3}},{T(self.seg[k][0] - 0.3)});')
            self.sfx.append((whoosh(0.4), self.seg[k][0] - 0.3, 0.4))
        return ends

    def captions(self, top=1450):
        for i, c in enumerate(self.s["chapters"]):
            wt = word_times(c["text"], *self.seg[i])
            groups, cur = [], []
            for wd in wt:
                cur.append(wd)
                if len(cur) >= 3 or wd[0].endswith((",", "।", "?", "!")):
                    groups.append(cur)
                    cur = []
            if cur:
                groups.append(cur)
            for g, grp in enumerate(groups):
                gid = f"cp{i}_{g}"
                self.el.append(f'<div id="{gid}" class="cap" style="top:{top}px">' + " ".join(
                    f'<span id="{gid}_{k}">{esc(w)}</span>' for k, (w, a, b) in enumerate(grp)) + "</div>")
                g0 = grp[0][1] - 0.04
                nxt = groups[g + 1][0][1] - 0.04 if g + 1 < len(groups) else grp[-1][2] + 0.25
                self.js.append(f'tl.fromTo("#{gid}",{{opacity:0,scale:0.9}},{{opacity:1,scale:1,duration:0.12,'
                               f'ease:"back.out(2)",immediateRender:false}},{T(g0)});')
                for k, (w, a, b) in enumerate(grp):
                    col = RED if any(x in w for x in RED_W) else GRN if any(x in w for x in GRN_W) else INK
                    self.js.append(f'tl.to("#{gid}_{k}",{{color:"{col}",duration:0.05}},{T(a)});')
                self.js.append(f'tl.to("#{gid}",{{opacity:0,duration:0.06}},{T(nxt - 0.06)});')
                self.js.append(f'tl.set("#{gid}",{{visibility:"hidden"}},{T(nxt)});')

    # ------------------------------------------------------------------ chapters
    def c1(self, end):
        a, e = self.seg[0]
        d = e - a
        self.el.append('<div id="c1"><div class="kick">WARREN BUFFETT</div><div class="big"><span id="age">11</span> SAAL</div>'
                       '<div class="sub1">pehla share</div>'
                       '<div class="bars"><div class="bx"><div class="bar" id="b1"></div><b>1%</b><span>50 se pehle</span></div>'
                       '<div class="bx"><div class="bar red" id="b2"></div><b class="r">99%</b><span>50 ke baad</span></div></div>'
                       '<div class="q" id="kaise">KAISE?</div></div>')
        self.pop_in("#c1 .kick", 0.1, sfx=False)
        self.js.append(f'tl.fromTo("#c1 .big",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.4,ease:"power4.out",'
                       f'immediateRender:false}},{T(0.2)});')
        self.sfx.append((boom(), 0.2, 0.6))
        self.pop_in("#c1 .sub1", 0.6, sfx=False)
        t_bar = a + d * 0.42
        self.pop_in("#c1 .bars", t_bar - 0.15, sfx=False)
        self.js.append(f'tl.fromTo("#b1",{{height:0}},{{height:10,duration:0.4,immediateRender:false}},{T(t_bar)});')
        self.js.append(f'tl.fromTo("#b2",{{height:0}},{{height:470,duration:0.9,ease:"power3.out",immediateRender:false}},'
                       f'{T(t_bar + 0.2)});')
        self.sfx.append((ding(), t_bar + 1.0, 0.5))
        self.js.append(f'tl.to("#c1 .kick,#c1 .big,#c1 .sub1",{{opacity:0,duration:0.15}},{T(a + d * 0.88 - 0.15)});')
        self.js.append(f'tl.fromTo("#kaise",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:0.3,ease:"power4.out",'
                       f'immediateRender:false}},{T(a + d * 0.88)});')
        self.sfx.append((boom(), a + d * 0.88, 0.5))
        self.out("#c1", end)

    def c2(self, end):
        a, e = self.seg[1]
        d = e - a
        self.head(2, "1941 · PEHLA SHARE", '3 shares, <em>$38</em> par', end)
        Y = lambda p: 520 - p * 2.2  # noqa: E731
        p1 = f"M60,{Y(38):.0f} L170,{Y(33):.0f} L250,{Y(27):.0f} L330,{Y(34):.0f} L380,{Y(40):.0f}"
        p2 = f"M380,{Y(40):.0f} C520,{Y(60):.0f} 640,{Y(110):.0f} 840,{Y(200):.0f}"
        self.el.append(
            '<div id="c2"><div class="chart"><div class="lbl">EXAMPLE · ILLUSTRATIVE</div>'
            f'<svg viewBox="0 0 900 560" width="900" height="560">'
            f'<line x1="40" y1="{Y(38):.0f}" x2="880" y2="{Y(38):.0f}" stroke="#d9d3c8" stroke-width="3" stroke-dasharray="10 10"/>'
            f'<path id="l1" d="{p1}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round" '
            'stroke-dasharray="3000" stroke-dashoffset="3000"/>'
            f'<path id="l2" d="{p2}" fill="none" stroke="{GRN}" stroke-width="9" stroke-linecap="round" '
            'stroke-dasharray="3000" stroke-dashoffset="3000"/>'
            f'<circle id="dot" cx="380" cy="{Y(40):.0f}" r="16" fill="{RED}" opacity="0"/></svg>'
            f'<div class="pv" id="pv1" style="left:40px;top:{Y(38) + 30:.0f}px">$38</div>'
            f'<div class="pv red" id="pv2" style="left:230px;top:{Y(27) + 75:.0f}px">$27 ↓ dar</div>'
            f'<div class="stp" id="sold" style="left:330px;top:{Y(40) - 150:.0f}px">SOLD $40</div>'
            f'<div class="pv grn" id="pv3" style="left:640px;top:{Y(200) - 10:.0f}px">~$200</div>'
            '</div></div>')
        self.pop_in("#c2 .chart", a + 0.1)
        self.pop_in("#pv1", a + 0.4, sfx=False)
        self.draw("#l1", a + d * 0.22, d * 0.3)
        self.pop_in("#pv2", a + d * 0.32)
        self.js.append(f'tl.to("#dot",{{opacity:1,duration:0.1}},{T(a + d * 0.52)});')
        self.stamp("#sold", a + d * 0.5)
        self.draw("#l2", a + d * 0.68, d * 0.25)
        self.pop_in("#pv3", a + d * 0.9)
        self.sfx.append((ding(), a + d * 0.9, 0.5))
        self.out("#c2", end)

    def c3(self, end):
        a, e = self.seg[2]
        d = e - a
        self.head(3, "1965 - 2024 · BERKSHIRE", 'Compounding ka <em>jaadu</em>', end)
        pts = []
        for i in range(60):
            v = 1.199 ** i
            pts.append(f"{60 + i * 13.5:.0f},{500 - 450 * v / 1.199 ** 59:.1f}")
        self.el.append(
            '<div id="c3"><div class="pill" id="avg">~20% har saal (average)</div>'
            '<div class="chart"><div class="lbl">BERKSHIRE · $1 KA SAFAR · ILLUSTRATIVE</div>'
            '<svg viewBox="0 0 900 540" width="900" height="540">'
            f'<polyline id="cv" points="{" ".join(pts)}" fill="none" stroke="{GRN}" stroke-width="10" '
            'stroke-linejoin="round" stroke-dasharray="3000" stroke-dashoffset="3000"/></svg>'
            '<div class="yr" style="left:30px">1965</div><div class="yr" style="right:30px">2024</div>'
            '<div class="cnt" id="cnt">$1</div></div></div>')
        self.pop_in("#c3 .chart", a + d * 0.25)
        self.pop_in("#avg", a + d * 0.38)
        t0, dur = a + d * 0.45, d * 0.4
        self.draw("#cv", t0, dur)
        steps = ["$1", "$2", "$5", "$12", "$40", "$120", "$400", "$1,200", "$4,000", "$12,000", "$30,000", "$55,000"]
        for j, s in enumerate(steps):
            at = t0 + dur * j / (len(steps) - 1)
            self.js.append(f'tl.set("#cnt",{{innerHTML:"{s}"}},{T(at)});')
            if j % 2 == 0:
                self.sfx.append((pop(0.02, 1800 + 80 * j), at, 0.2))
        self.js.append(f'tl.to("#cnt",{{color:"{GRN}",scale:1.12,duration:0.2}},{T(t0 + dur)});')
        self.sfx.append((ding(), t0 + dur, 0.55))
        self.out("#c3", end)

    def c4(self, end):
        a, e = self.seg[3]
        d = e - a
        self.el.append('<div id="c4"><div class="ban">BUFFETT KE NIYAM</div>'
                       '<div class="row" id="r0"><b>01</b><span>Paisa mat <em>GANVAO</em></span></div>'
                       '<div class="row" id="r1"><b>02</b><span>Niyam 01 kabhi <em>mat bhoolo</em></span></div>'
                       '<div class="row" id="r2"><b>03</b><span>Samajh na aaye = <i>paisa nahi</i></span></div></div>')
        self.js.append(f'tl.fromTo("#c4 .ban",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:0.3,ease:"power4.out",'
                       f'immediateRender:false}},{T(a - 0.2)});')
        self.sfx.append((boom(), a - 0.2, 0.5))
        for j, f in enumerate((0.08, 0.38, 0.66)):
            self.pop_in(f"#r{j}", a + d * f)
        self.out("#c4", end)

    def c5(self, end):
        a, e = self.seg[4]
        d = e - a
        self.head(5, "TRADER KE LIYE SABAK", 'Jaldi ameer? <em>NAHI.</em>', end)
        self.el.append('<div id="c5"><div class="row x" id="q0"><b>✕</b><span>Ek trade mein double</span></div>'
                       '<div class="row" id="q1"><b>01</b><span><i>Chhota</i> risk (1%)</span></div>'
                       '<div class="row" id="q2"><b>02</b><span>Har trade <i>stop loss</i></span></div>'
                       '<div class="row" id="q3"><b>03</b><span><i>Dhairya</i> &gt; jaldbaazi</span></div></div>')
        self.pop_in("#q0", a + 0.05)
        self.js.append(f'tl.set("#q0 span",{{textDecoration:"line-through",color:"{MUT}"}},{T(a + d * 0.3)});')
        for j, f in enumerate((0.48, 0.66, 0.84)):
            self.pop_in(f"#q{j + 1}", a + d * f)
        self.out("#c5", end)

    def c6(self, end):
        a, e = self.seg[5]
        d = e - a
        self.el.append('<div id="c6"><div class="tt2">AAP KITNE SAAL<br><em>KA SOCHTE HO?</em></div>'
                       '<div class="ab"><div class="opt" id="oa"><b>A</b><span>1 SAAL</span></div><div class="vs" id="vs6">VS</div>'
                       '<div class="opt g" id="ob"><b>B</b><span>10 SAAL</span></div></div>'
                       '<div class="cm" id="cm">Comment me batao</div>'
                       '<div class="fl" id="fl">+ FOLLOW &nbsp;@tradewithcaptainpravin</div></div>')
        self.js.append(f'tl.fromTo("#c6 .tt2",{{opacity:0,y:-24}},{{opacity:1,y:0,duration:0.35,ease:"expo.out",'
                       f'immediateRender:false}},{T(a - 0.2)});')
        self.pop_in("#oa", a + d * 0.12)
        self.pop_in("#vs6", a + d * 0.2, sfx=False)
        self.pop_in("#ob", a + d * 0.28)
        self.pop_in("#cm", a + d * 0.45)
        self.pop_in("#fl", a + d * 0.65)
        self.js.append(f'tl.to("#fl",{{scale:1.06,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{T(a + d * 0.65 + 0.4)});')


CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Inter:wght@600;700;800;900&family=JetBrains+Mono:wght@700;800&display=block');
@font-face{{font-family:'HindiUI';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:700 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:{CREAM}}}
#root{{position:relative;width:100%;height:100%;overflow:hidden;font-family:'Inter','HindiUI',sans-serif;color:{INK}}}
#bg{{position:absolute;inset:0;background:{CREAM}}}
#grid{{position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#ffffff55,#00000008 80%)}}
#rule{{position:absolute;left:60px;right:60px;top:64px;height:3px;background:#d9d3c8}}
#rule i{{position:absolute;left:0;top:-1px;height:5px;width:100%;background:{RED};transform-origin:0 50%;transform:scaleX(0)}}
#foot{{position:absolute;left:60px;right:60px;top:1745px;border-top:3px solid #cfc8bc;padding-top:22px;text-align:center}}
#foot b{{display:block;font:800 30px 'Inter'}}
#foot span{{display:block;font:600 24px 'Inter';color:{MUT};margin-top:6px}}
.hd{{position:absolute;left:60px;right:60px;top:130px;text-align:center;opacity:0}}
.tg{{display:inline-block;font:800 32px 'Inter';letter-spacing:.2em;color:{RED};border-bottom:4px solid {RED};padding-bottom:4px}}
.tt{{font:400 92px/1.1 'DM Serif Display';margin-top:26px}}
.tt em,.tt2 em{{font-style:normal;color:{RED}}}
#c1{{position:absolute;left:0;right:0;top:150px;text-align:center}}
#c1 .kick{{font:400 64px 'DM Serif Display';letter-spacing:.03em;opacity:0}}
#c1 .big{{font:400 190px/1 'DM Serif Display';color:{RED};margin-top:10px;opacity:0}}
#c1 .sub1{{font:700 50px 'Inter';color:{MUT};margin-top:6px;opacity:0}}
#c1 .bars{{display:flex;justify-content:center;gap:120px;align-items:flex-end;height:640px;margin-top:20px;opacity:0}}
.bx{{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;width:240px}}
.bar{{width:200px;height:0;background:#bdb5a8;border-radius:10px 10px 0 0;order:2}}
.bar.red{{background:{RED}}}
.bx b{{font:800 80px 'JetBrains Mono';order:1;margin-bottom:10px}}
.bx b.r{{color:{RED}}}
.bx span{{font:800 40px 'Inter';order:3;margin-top:14px;border-top:4px solid {INK};padding-top:10px;width:100%}}
#c1 .q{{position:absolute;left:0;right:0;top:40px;font:400 170px 'DM Serif Display';color:{INK};opacity:0;
 background:{CREAM}}}
.chart{{position:relative;background:#fffdf8;border:3px solid #e3ddd2;border-radius:22px;box-shadow:0 12px 34px #00000012;
 padding:60px 0 20px;opacity:0}}
.lbl{{position:absolute;left:30px;top:20px;font:800 24px 'JetBrains Mono';color:{MUT};letter-spacing:.06em}}
#c2,#c3{{position:absolute;left:60px;right:60px;top:500px}}
#c2 svg,#c3 svg{{display:block;width:100%;height:auto}}
.pv{{position:absolute;font:800 48px 'JetBrains Mono';opacity:0}}
.pv.red{{color:{RED}}} .pv.grn{{color:{GRN};font-size:64px}}
.stp{{position:absolute;font:900 52px 'Inter';color:{RED};border:6px solid {RED};border-radius:12px;padding:6px 22px;opacity:0;
 background:#fffdf8cc;letter-spacing:.04em}}
.pill{{display:inline-block;background:{INK};color:#fff;font:800 40px 'Inter';padding:14px 34px;border-radius:50px;
 margin-bottom:30px;opacity:0}}
#c3{{text-align:center}}
.yr{{position:absolute;bottom:22px;font:800 30px 'JetBrains Mono';color:{MUT}}}
.cnt{{position:absolute;left:60px;top:110px;font:800 120px 'JetBrains Mono';color:{INK};transform-origin:0 50%}}
#c4{{position:absolute;left:70px;right:70px;top:330px;text-align:center}}
#c4 .ban{{display:inline-block;background:{RED};color:#fff;font:400 92px 'DM Serif Display';padding:22px 50px;opacity:0;
 margin-bottom:70px}}
.row{{display:flex;align-items:center;gap:30px;text-align:left;background:#fffaf6;border-radius:14px;padding:34px 40px;
 margin-bottom:30px;font:800 54px 'Inter';opacity:0;box-shadow:0 6px 20px #0000000c}}
.row b{{font:800 40px 'JetBrains Mono';color:{RED}}}
.row em{{font-style:normal;color:{RED}}}
.row i{{font-style:normal;color:{GRN}}}
#c5{{position:absolute;left:70px;right:70px;top:520px}}
.row.x b{{color:{RED};font-size:54px}}
#c6{{position:absolute;left:60px;right:60px;top:220px;text-align:center}}
.tt2{{font:400 104px/1.08 'DM Serif Display';opacity:0}}
.ab{{display:flex;justify-content:center;align-items:center;gap:30px;margin-top:80px}}
.opt{{width:380px;height:380px;background:#fffdf8;border:4px solid {INK};display:flex;flex-direction:column;align-items:center;
 justify-content:center;opacity:0}}
.opt b{{font:400 150px/1 'DM Serif Display'}}
.opt span{{font:900 64px 'Inter';color:{RED};margin-top:10px}}
.opt.g span{{color:{GRN}}}
.vs{{width:100px;height:100px;border-radius:50%;background:{INK};color:#fff;font:900 40px/100px 'Inter';opacity:0}}
.cm{{display:inline-block;margin-top:60px;background:{INK};color:#fff;font:800 56px 'Inter';padding:18px 40px;opacity:0}}
.fl{{display:inline-block;margin-top:40px;background:{RED};color:#fff;font:800 42px 'Inter';padding:20px 40px;border-radius:60px;
 opacity:0}}
.cap{{position:absolute;left:40px;right:40px;text-align:center;font-family:'HindiUI';font-weight:900;font-size:88px;
 line-height:1.2;color:#b8b2a8;opacity:0;text-shadow:0 4px 0 #ffffff,0 8px 24px #00000022}}
.cap span{{display:inline-block;margin:0 10px}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    r = Ed(folder, s)
    ends = r.frame()
    r.c1(ends[0]); r.c2(ends[1]); r.c3(ends[2]); r.c4(ends[3]); r.c5(ends[4]); r.c6(ends[5])
    r.captions()
    D.CSS = CSS
    r.write(music(folder))


if __name__ == "__main__":
    main()
