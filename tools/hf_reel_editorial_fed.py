"""Editorial news reel (cream paper, serif, red accent, Hindi karaoke words): Fed hike of 9 Dec 2026 + US CPI today.
Same look as hf_reel_editorial_buffett.py (reuses its Ed class and CSS). Text, numbers and illustrative cards only.

  python tools/reel_voice_sarvam.py reels/<folder>
  python tools/hf_reel_editorial_fed.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
import hf_reel_editorial_buffett as B  # noqa: E402
from hf_reel_dark import T, pop, ding, boom, music  # noqa: E402

RED, GRN, INK, MUT, CREAM, PINK, MINT = B.RED, B.GRN, B.INK, B.MUT, B.CREAM, B.PINK, B.MINT
B.RED_W = ["बढ़ा", "बढ़ाया।", "हाइक।", "महंगाई,", "ऊपर", "दबाव", "नहीं,", "नहीं।", "बड़ा"]
B.GRN_W = ["सात", "सपोर्ट", "नियम,", "कमेंट", "डेटा"]


class Fed(B.Ed):
    def c1(self, end):
        a, e = self.seg[0]
        d = e - a
        self.el.append('<div id="c1"><div class="kick">BREAKING · US FED</div>'
                       '<div class="big">RATE <span class="ar">▲</span></div>'
                       '<div class="rng" id="rng1">4.00% – 4.25%</div>'
                       '<div class="nx" id="nx1"><b>AAJ 7:00 PM IST</b><span>US CPI DATA</span></div></div>')
        self.pop_in("#c1 .kick", 0.05, sfx=False)
        self.js.append(f'tl.fromTo("#c1 .big",{{opacity:0,scale:1.7}},{{opacity:1,scale:1,duration:0.35,ease:"power4.out",'
                       f'immediateRender:false}},{T(0.15)});')
        self.sfx.append((boom(), 0.15, 0.6))
        self.pop_in("#rng1", 0.6)
        self.pop_in("#nx1", a + d * 0.55)
        self.sfx.append((ding(), a + d * 0.55, 0.5))
        self.out("#c1", end)

    def c2(self, end):
        a, e = self.seg[1]
        d = e - a
        self.head(2, "9 DEC 2026 · FED KA FAISLA", 'Rate <em>+0.25%</em>', end)
        self.el.append(
            '<div id="c2"><div class="chart"><div class="lbl">FED FUNDS TARGET RANGE</div>'
            '<div class="steps"><div class="bx"><div class="bar" id="s1"></div><b>3.75–4.00%</b><span>pehle</span></div>'
            '<div class="bx"><div class="bar red" id="s2"></div><b class="r">4.00–4.25%</b><span>ab</span></div></div>'
            '<div class="stp" id="hike" style="right:60px;top:90px">HIKE</div></div>'
            '<div class="pills"><div class="pill" id="p1">Vote 12-0</div><div class="pill red" id="p2">2026 ka 2nd hike</div></div></div>')
        self.pop_in("#c2 .chart", a + 0.1)
        self.js.append(f'tl.fromTo("#s1",{{height:0}},{{height:330,duration:0.5,ease:"power3.out",immediateRender:false}},{T(a + 0.3)});')
        self.js.append(f'tl.fromTo("#s2",{{height:0}},{{height:400,duration:0.6,ease:"power3.out",immediateRender:false}},'
                       f'{T(a + d * 0.3)});')
        self.stamp("#hike", a + d * 0.42)
        self.pop_in("#p1", a + d * 0.66)
        self.pop_in("#p2", a + d * 0.82)
        self.out("#c2", end)

    def c3(self, end):
        a, e = self.seg[2]
        d = e - a
        self.head(3, "KYUN?", 'Mehngai <em>abhi bhi upar</em>', end)
        self.el.append(
            '<div id="c3"><div class="chart"><div class="lbl">US CPI (YoY) · SEP 2026 vs FED TARGET</div>'
            '<div class="steps"><div class="bx"><div class="bar red" id="i1"></div><b class="r">3.7%</b><span>mehngai</span></div>'
            '<div class="bx"><div class="bar grn" id="i2"></div><b class="g">2%</b><span>target</span></div></div></div>'
            '<div class="pill" id="dot3">Fed anuman 2027: aur hike (median 4.6%)</div></div>')
        self.pop_in("#c3 .chart", a + 0.1)
        self.js.append(f'tl.fromTo("#i1",{{height:0}},{{height:420,duration:0.7,ease:"power3.out",immediateRender:false}},'
                       f'{T(a + d * 0.2)});')
        self.js.append(f'tl.fromTo("#i2",{{height:0}},{{height:227,duration:0.5,ease:"power3.out",immediateRender:false}},'
                       f'{T(a + d * 0.38)});')
        self.sfx.append((ding(), a + d * 0.45, 0.4))
        self.pop_in("#dot3", a + d * 0.62)
        self.out("#c3", end)

    def c4(self, end):
        a, e = self.seg[3]
        d = e - a
        self.head(4, "FOREX PAR ASAR", 'Dollar aur <em>Gold</em>', end)
        self.el.append(
            '<div id="c4"><div class="cards">'
            '<div class="card" id="k1"><div class="sym">USD</div><div class="arw g">▲</div><div class="nt">aksar <i>SUPPORT</i></div></div>'
            '<div class="card" id="k2"><div class="sym">GOLD</div><div class="arw r">▼</div><div class="nt">aksar <em>PRESSURE</em></div></div>'
            '</div><div class="stp big2" id="nah">HAMESHA NAHI!</div>'
            '<div class="note" id="n4">Market kai baar pehle hi price kar leta hai</div></div>')
        self.pop_in("#k1", a + d * 0.12)
        self.pop_in("#k2", a + d * 0.38)
        self.stamp("#nah", a + d * 0.62, rot=-6)
        self.pop_in("#n4", a + d * 0.78, sfx=False)
        self.out("#c4", end)

    def c5(self, end):
        a, e = self.seg[4]
        d = e - a
        self.head(5, "AAJ · 10 DEC · 7:00 PM IST", 'US <em>CPI</em> data', end)
        self.el.append(
            '<div id="c5"><div class="tbl" id="tb">'
            '<div class="tr th"><span></span><b>Forecast</b><b>Pichhla</b></div>'
            '<div class="tr" id="t1"><span>Headline CPI</span><b class="r">~3.7%</b><b>3.7%</b></div>'
            '<div class="tr" id="t2"><span>Core CPI</span><b class="r">~2.9%</b><b>2.6%</b></div>'
            '<div class="src">YoY · Forecast: Dow Jones survey · Pichhla: Sep 2026 (BLS)</div></div>'
            '<div class="warn" id="w5">Forecast se bahut alag = <em>kisi bhi taraf</em> bada move</div></div>')
        self.pop_in("#tb", a + d * 0.12)
        self.pop_in("#t1", a + d * 0.35)
        self.pop_in("#t2", a + d * 0.45)
        self.pop_in("#w5", a + d * 0.68)
        self.sfx.append((boom(), a + d * 0.68, 0.4))
        self.out("#c5", end)

    def c6(self, end):
        a, e = self.seg[5]
        d = e - a
        self.el.append('<div id="c6"><div class="rule6" id="r6"><div class="rt">MERA NIYAM</div>'
                       '<div class="rb">News ± 15 min = <em>NO new trade</em></div></div>'
                       '<div class="ab"><div class="opt" id="oa"><b>A</b><span>TRADE</span></div><div class="vs" id="vs6">VS</div>'
                       '<div class="opt g" id="ob"><b>B</b><span>RUKO</span></div></div>'
                       '<div class="cm" id="cm">Comment me batao</div>'
                       '<div class="fl" id="fl">+ FOLLOW &nbsp;@tradewithcaptainpravin</div></div>')
        self.pop_in("#r6", a - 0.1)
        self.pop_in("#oa", a + d * 0.4)
        self.pop_in("#vs6", a + d * 0.46, sfx=False)
        self.pop_in("#ob", a + d * 0.52)
        self.pop_in("#cm", a + d * 0.66)
        self.pop_in("#fl", a + d * 0.8)
        self.js.append(f'tl.to("#fl",{{scale:1.06,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{T(a + d * 0.8 + 0.4)});')


CSS = B.CSS + f"""
#c1 .big{{font:400 230px/1 'DM Serif Display';color:{INK}}}
#c1 .big .ar{{color:{RED}}}
#c1 .rng{{display:inline-block;margin-top:40px;background:{RED};color:#fff;font:800 90px 'JetBrains Mono';padding:16px 40px;opacity:0}}
#c1 .nx{{margin:90px auto 0;width:760px;border:5px solid {INK};background:#fffdf8;padding:28px;opacity:0}}
#c1 .nx b{{display:block;font:900 72px 'Inter';color:{GRN}}}
#c1 .nx span{{display:block;font:800 52px 'Inter';margin-top:8px}}
#c2,#c3{{text-align:center}}
.steps{{display:flex;justify-content:center;gap:110px;align-items:flex-end;height:620px;padding-bottom:20px}}
.steps .bx{{width:320px}}
.steps .bx b{{font-size:58px}}
.bar.grn{{background:{GRN}}}
.bx b.g{{color:{GRN}}}
.pills{{display:flex;justify-content:center;gap:24px;margin-top:34px}}
.pill.red{{background:{RED}}}
#c3 .pill{{margin-top:34px;font-size:38px}}
#c4{{position:absolute;left:60px;right:60px;top:470px;text-align:center}}
.cards{{display:flex;gap:40px;justify-content:center}}
.card{{width:440px;background:#fffdf8;border:4px solid {INK};padding:40px 20px;opacity:0}}
.card .sym{{font:800 90px 'JetBrains Mono'}}
.card .arw{{font:400 170px/1 'DM Serif Display';margin:10px 0}}
.arw.g,.card i{{color:{GRN};font-style:normal}} .arw.r,.card em{{color:{RED};font-style:normal}}
.card .nt{{font:800 50px 'Inter'}}
.stp.big2{{position:relative;display:inline-block;margin-top:60px;font-size:84px}}
.note{{font:700 44px 'Inter';color:{MUT};margin-top:30px;opacity:0}}
#c5{{position:absolute;left:60px;right:60px;top:500px;text-align:center}}
.tbl{{background:#fffdf8;border:3px solid #e3ddd2;border-radius:22px;box-shadow:0 12px 34px #00000012;padding:30px 40px;opacity:0}}
.tr{{display:grid;grid-template-columns:1.5fr 1fr 1fr;align-items:center;padding:28px 0;border-bottom:3px solid #ece6dc}}
.tr span{{text-align:left;font:800 52px 'Inter'}}
.tr b{{font:800 62px 'JetBrains Mono'}} .tr b.r{{color:{RED}}}
.tr.th b{{font:800 34px 'Inter';color:{MUT};letter-spacing:.06em}}
#t1,#t2{{opacity:0}}
.src{{font:700 26px 'JetBrains Mono';color:{MUT};margin-top:20px}}
.warn{{display:inline-block;margin-top:50px;background:{INK};color:#fff;font:800 48px/1.3 'Inter';padding:24px 36px;opacity:0}}
.warn em{{font-style:normal;color:#ffd23f}}
#c6{{top:200px}}
.rule6{{display:inline-block;background:{RED};color:#fff;padding:26px 44px;opacity:0}}
.rule6 .rt{{font:800 40px 'Inter';letter-spacing:.2em}}
.rule6 .rb{{font:400 62px 'DM Serif Display';margin-top:6px}}
.rule6 em{{font-style:normal;color:#ffd23f}}
#c6 .ab{{margin-top:60px}}
#c6 .opt{{width:340px;height:340px}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    r = Fed(folder, s)
    ends = r.frame()
    r.c1(ends[0]); r.c2(ends[1]); r.c3(ends[2]); r.c4(ends[3]); r.c5(ends[4]); r.c6(ends[5])
    r.captions()
    D.CSS = CSS
    r.write(music(folder))


if __name__ == "__main__":
    main()
