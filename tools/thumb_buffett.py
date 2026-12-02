"""Cover for the editorial Buffett wealth reel (cream paper, serif, red accent). Text only, no likeness of the person.
v3 (Pravin: "Buffett ki photo use karo"): public-domain photo (Wikimedia Commons, US ITA 2015 SelectUSA,
cropped) in photo/buffett_pd.jpg. v2 was: Hindi shock headline, hockey-stick wealth curve by age, red stamp.

  python tools/thumb_buffett.py reels/2026-12-02-buffett-wealth
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html_render import screenshot  # noqa: E402

W, H = 1080, 1920
RED, GRN, INK, MUT = "#d62f26", "#1f8a4c", "#141414", "#8a8580"


def curve():
    # illustrative wealth-by-age curve, ages 20..90, flat then a steep rise after 50
    x0, x1, y0, y1 = 70, 870, 520, 40
    pts = []
    for a in range(20, 91):
        v = 1.13 ** (a - 20)
        pts.append((x0 + (a - 20) / 70 * (x1 - x0), y0 - (y0 - y1) * v / 1.13 ** 70))
    line = " ".join(f"{x:.0f},{y:.1f}" for x, y in pts)
    area = f"{x0},{y0} {line} {x1},{y0}"
    x50 = x0 + 30 / 70 * (x1 - x0)
    return line, area, x50, y0


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    line, area, x50, y0 = curve()
    ticks = "".join(f'<text x="{70 + (a - 20) / 70 * 800:.0f}" y="{y0 + 48}" text-anchor="middle">{a}</text>'
                    for a in (20, 30, 40, 50, 60, 70, 80, 90))
    photo = os.path.abspath(os.path.join(folder, "photo", "buffett_pd.jpg")).replace("\\", "/")
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&display=block');
@font-face{{font-family:'P';src:url('file:///{fonts}/Poppins-ExtraBold.ttf');font-weight:900}}
@font-face{{font-family:'HI';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#f2eee6;color:{INK};position:relative;font-family:'P',sans-serif}}
#ph{{position:absolute;left:0;top:0;width:{W}px;height:1439px;background:url('file:///{photo}') center top/cover}}
#fade{{position:absolute;left:0;right:0;top:820px;height:640px;background:linear-gradient(#f2eee600,#f2eee6 78%)}}
#topfade{{position:absolute;left:0;right:0;top:0;height:300px;background:linear-gradient(#000000aa,#00000000)}}
#rule{{position:absolute;left:60px;right:60px;top:64px;height:6px;background:{RED}}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.pl{{top:110px}} .pl span{{display:inline-block;background:{INK};color:#fff;font:900 44px 'P';letter-spacing:.12em;
 padding:14px 42px;border-radius:50px;border:4px solid #fff}}
.stamp{{position:absolute;right:50px;top:760px;font:900 56px 'P','HI';color:#fff;background:{GRN};border:6px solid #fff;
 border-radius:18px;padding:8px 26px;transform:rotate(-6deg);box-shadow:0 12px 30px #00000055}}
.h0{{top:1080px;font:900 120px/1 'HI';text-shadow:0 4px 0 #ffffff}}
.big{{top:1185px;font:400 300px/1 'DM Serif Display';color:{RED};text-shadow:0 8px 0 #ffffff,0 14px 30px #00000030}}
.h2{{top:1500px;font:900 118px/1.1 'HI'}}
.h2 b{{background:{RED};color:#fff;padding:0 28px;border-radius:16px}}
.q{{top:1670px;font:900 70px/1.15 'HI'}}
.q b{{color:{RED}}}
.cr{{position:absolute;left:24px;top:1000px;font:700 20px 'P';color:#ffffffaa}}
.brand{{top:1830px;font:900 28px 'P';letter-spacing:.2em;color:#00000066}}
</style></head><body><div id="ph"></div><div id="topfade"></div><div id="fade"></div><div id="rule"></div>
<div class="c pl"><span>WARREN BUFFETT · 1930-2026</span></div>
<div class="stamp">$1 बना $55,000</div>
<div class="cr">Photo: US ITA, public domain</div>
<div class="c h0">दौलत का</div>
<div class="c big">99%</div>
<div class="c h2"><b>50 के बाद!</b></div>
<div class="c q">आप कितना <b>रुक</b> सकते हो?</div>
<div class="c brand">TRADE WITH CAPTAIN PRAVIN</div>
</body></html>"""
    hp = os.path.join(folder, "thumb.html")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(doc)
    out = os.path.join(folder, "thumb.png")
    screenshot(hp, out, W, H)
    print("wrote", out)


if __name__ == "__main__":
    main()
