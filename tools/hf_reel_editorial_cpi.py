"""Editorial news reel: US CPI result (10 Dec 2026, Nov CPI), same cream look as hf_reel_editorial_fed.py.
Reads script.json "data" written by tools/cpi_result_prep.py (headline, core, scenario hot/cool/inline).

  python tools/hf_reel_editorial_cpi.py reels/<folder>
  cd reels/<folder>/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hf_reel_dark as D  # noqa: E402
import hf_reel_editorial_buffett as B  # noqa: E402
import hf_reel_editorial_fed as F  # noqa: E402
from hf_reel_dark import T, ding, boom, music  # noqa: E402

RED, GRN, INK, MUT = B.RED, B.GRN, B.INK, B.MUT
B.RED_W = ["ज़्यादा", "बढ़ाया", "सख्ती", "उतार-चढ़ाव,", "स्प्रेड", "सरप्राइज़"]
B.GRN_W = ["कम", "बराबर", "रुको,", "चार्ट", "जितना।"]
SC = {"hot": ("FORECAST SE ZYADA", "ZYADA!", RED, "▲"), "cool": ("FORECAST SE KAM", "KAM!", GRN, "▼"),
      "inline": ("FORECAST KE BARABAR", "BARABAR", INK, "=")}
FED = {"hot": ('Mehngai zyada', 'aage aur <em>sakhti</em> ki charcha?'),
       "cool": ('Mehngai kam', 'Fed par <i>dabav thoda kam</i>?'),
       "inline": ('Forecast jaisa', 'aaj <b>koi bada surprise nahi</b>')}


def hb(v):
    return round(v * 105)


class Cpi(B.Ed):
    def c1(self, end):
        a, e = self.seg[0]
        d = e - a
        dt = self.s["data"]
        lab, stamp, col, ar = SC[dt["scenario"]]
        self.el.append(f'<div id="c1"><div class="kick">US CPI · NOVEMBER · RESULT</div>'
                       f'<div class="big" style="color:{col}">{dt["headline"]:.1f}%</div>'
                       f'<div class="sub1">forecast {dt["h_fc"]:.1f}%</div>'
                       f'<div class="lab" id="lab1" style="background:{col}">{ar} {lab}</div></div>')
        self.pop_in("#c1 .kick", 0.05, sfx=False)
        self.js.append(f'tl.fromTo("#c1 .big",{{opacity:0,scale:1.7}},{{opacity:1,scale:1,duration:0.35,ease:"power4.out",'
                       f'immediateRender:false}},{T(0.15)});')
        self.sfx.append((boom(), 0.15, 0.6))
        self.pop_in("#c1 .sub1", 0.55, sfx=False)
        self.pop_in("#lab1", a + d * 0.45)
        self.sfx.append((ding(), a + d * 0.45, 0.5))
        self.out("#c1", end)

    def bars(self, k, title_tag, title, act, fc, note, end):
        a, e = self.seg[k - 1]
        d = e - a
        sc = self.s["data"]["scenario"] if k == 2 else ("hot" if act > fc else "cool" if act < fc else "inline")
        _, stamp, col, _ = SC[sc]
        self.head(k, title_tag, title, end)
        cid = f"c{k}"
        self.el.append(
            f'<div id="{cid}" class="cx"><div class="chart"><div class="lbl">{note}</div>'
            f'<div class="steps"><div class="bx"><div class="bar" id="{cid}f"></div><b>{fc:.1f}%</b><span>forecast</span></div>'
            f'<div class="bx"><div class="bar" id="{cid}a" style="background:{col}"></div><b style="color:{col}">{act:.1f}%</b>'
            f'<span>asli</span></div></div>'
            f'</div><div class="stp big2" id="{cid}s" style="color:{col};border-color:{col}">{stamp}</div></div>')
        self.pop_in(f"#{cid} .chart", a + 0.1)
        self.js.append(f'tl.fromTo("#{cid}f",{{height:0}},{{height:{hb(fc)},duration:0.5,ease:"power3.out",immediateRender:false}},'
                       f'{T(a + d * 0.2)});')
        self.js.append(f'tl.fromTo("#{cid}a",{{height:0}},{{height:{hb(act)},duration:0.6,ease:"power3.out",immediateRender:false}},'
                       f'{T(a + d * 0.42)});')
        self.stamp(f"#{cid}s", a + d * 0.6)
        self.out(f"#{cid}", end)

    def c2(self, end):
        dt = self.s["data"]
        self.bars(2, "HEADLINE CPI · YoY", 'Asli vs <em>Forecast</em>', dt["headline"], dt["h_fc"],
                  "US CPI NOV 2026 · YoY", end)

    def c3(self, end):
        dt = self.s["data"]
        self.bars(3, "CORE CPI · YoY", 'Khana + energy <em>hata ke</em>', dt["core"], dt["c_fc"],
                  "CORE CPI NOV 2026 · YoY", end)

    def c4(self, end):
        a, e = self.seg[3]
        d = e - a
        t1, t2 = FED[self.s["data"]["scenario"]]
        self.head(4, "FED SE LINK", 'Kal <em>rate badha</em>, aaj CPI', end)
        self.el.append(
            '<div id="c4"><div class="card wide" id="k1"><div class="dt">9 DEC · FED</div>'
            '<div class="nt">Rate <em>+0.25%</em> = <span style="white-space:nowrap">4.00–4.25%</span></div></div>'
            f'<div class="card wide" id="k2"><div class="dt">10 DEC · CPI</div><div class="nt">{t1}:<br>{t2}</div></div></div>')
        self.pop_in("#k1", a + d * 0.05)
        self.pop_in("#k2", a + d * 0.45)
        self.out("#c4", end)

    def c5(self, end):
        a, e = self.seg[4]
        d = e - a
        self.head(5, "DATA KE BAAD", 'Kuch minute <em>tufaan</em>', end)
        self.el.append(
            '<div id="c5"><div class="cards">'
            '<div class="card" id="m1"><div class="sym">USD</div><div class="arw r">⇅</div><div class="nt">tez <em>UTAAR-CHADHAAV</em></div></div>'
            '<div class="card" id="m2"><div class="sym">GOLD</div><div class="arw r">⇅</div><div class="nt">tez <em>UTAAR-CHADHAAV</em></div></div>'
            '</div><div class="stp big2" id="spr">SPREAD ▲</div></div>')
        self.pop_in("#m1", a + d * 0.15)
        self.pop_in("#m2", a + d * 0.3)
        self.stamp("#spr", a + d * 0.72, rot=-6)
        self.out("#c5", end)

    def c6(self, end):
        a, e = self.seg[5]
        d = e - a
        self.el.append('<div id="c6"><div class="rule6" id="r6"><div class="rt">MERA NIYAM</div>'
                       '<div class="rb">News ke baad <em>15 min RUKO</em></div></div>'
                       '<div class="ab"><div class="opt" id="oa"><b>A</b><span>TRADE LIYA</span></div><div class="vs" id="vs6">VS</div>'
                       '<div class="opt g" id="ob"><b>B</b><span>RUKE</span></div></div>'
                       '<div class="cm" id="cm">Comment me batao</div>'
                       '<div class="fl" id="fl">+ FOLLOW &nbsp;@tradewithcaptainpravin</div></div>')
        self.pop_in("#r6", a - 0.1)
        self.pop_in("#oa", a + d * 0.42)
        self.pop_in("#vs6", a + d * 0.48, sfx=False)
        self.pop_in("#ob", a + d * 0.54)
        self.pop_in("#cm", a + d * 0.66)
        self.pop_in("#fl", a + d * 0.8)
        self.js.append(f'tl.to("#fl",{{scale:1.06,duration:0.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{T(a + d * 0.8 + 0.4)});')


CSS = F.CSS + f"""
#c1 .big{{font:400 260px/1 'DM Serif Display';margin-top:30px}}
#c1 .sub1{{font:800 60px 'JetBrains Mono'}}
#c1 .lab{{display:inline-block;margin-top:70px;color:#fff;font:900 72px 'Inter';padding:20px 44px;opacity:0}}
.cx{{position:absolute;left:60px;right:60px;top:500px;text-align:center}}
.cx .steps .bx span{{font-size:44px}}
.cx .stp.big2{{margin-top:40px}}
.card.wide{{width:auto;margin:0 0 40px;text-align:left;padding:36px 44px}}
.card .dt{{font:800 36px 'JetBrains Mono';color:{MUT};letter-spacing:.06em}}
.card.wide .nt{{font:800 54px/1.25 'Inter';margin-top:10px}}
.card .nt b{{color:{INK}}}
#c4{{position:absolute;left:70px;right:70px;top:520px}}
#c6 .opt span{{font-size:54px}}
"""


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    r = Cpi(folder, s)
    ends = r.frame()
    r.c1(ends[0]); r.c2(ends[1]); r.c3(ends[2]); r.c4(ends[3]); r.c5(ends[4]); r.c6(ends[5])
    r.captions()
    D.CSS = CSS
    r.write(music(folder))


if __name__ == "__main__":
    main()
