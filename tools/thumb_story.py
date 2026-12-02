"""Cover in the cream "Market Story" format (matches hf_reel_story.py). First use: Swiss Franc Shock 2015.

  python tools/thumb_story.py reels/2026-12-02-franc-shock
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html_render import screenshot  # noqa: E402

W, H = 1080, 1920
RED, INK, GREY = "#e63946", "#111111", "#8a8580"


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    arcs = "".join(f'<circle cx="980" cy="260" r="{r}" fill="none" stroke="#e4dfd6" stroke-width="{w}"/>'
                   for r, w in [(520, 26), (610, 14), (700, 8)])
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'P';src:url('file:///{fonts}/Poppins-ExtraBold.ttf');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#f2efe9;font-family:'P',sans-serif;color:{INK};position:relative}}
svg{{position:absolute;left:0;top:0}}
#tb{{position:absolute;left:60px;right:60px;top:70px;display:flex;justify-content:space-between;align-items:center}}
#bl{{font:900 28px 'P';letter-spacing:.04em;position:relative}}
#bl i{{position:absolute;left:0;top:44px;width:70px;height:6px;background:{RED};border-radius:3px}}
#sr{{background:{RED};color:#fff;font:900 24px 'P';letter-spacing:.06em;padding:8px 22px;border-radius:30px}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.pl{{display:inline-block;background:{INK};color:#fff;font:900 34px 'P';letter-spacing:.05em;padding:10px 30px;border-radius:30px}}
.old{{top:420px;font:900 200px/1 'P';color:#b9b3a9;letter-spacing:-.05em}}
.old span{{position:relative;display:inline-block}}
.old span:after{{content:'';position:absolute;left:-10px;right:-10px;top:50%;height:16px;background:{RED};transform:rotate(-8deg)}}
.new{{top:640px;font:900 330px/1 'P';color:{RED};letter-spacing:-.05em}}
.bd{{position:absolute;left:660px;top:960px;background:{INK};color:#fff;font:900 90px/1 'P';padding:14px 30px 20px;border-radius:26px;
 transform:rotate(-6deg)}}
.h1{{top:1130px;font:900 96px/1.1 'P';letter-spacing:-.02em}}
.h1 b{{color:{RED}}}
.brand{{top:1560px;font:900 30px 'P';letter-spacing:.2em;color:#00000066}}
</style></head><body><svg width="{W}" height="{H}">{arcs}</svg>
<div id="tb"><div id="bl">CAPTAIN PRAVIN<i></i></div><div id="sr">THE FRANC SHOCK · 2015</div></div>
<div class="c" style="top:260px"><span class="pl">15 JAN 2015 · EUR/CHF</span></div>
<div class="c old"><span>1.20</span></div>
<div class="c new">0.85</div>
<div class="bd">-30%</div>
<div class="c h1">KUCH <b>MINUTE</b> MEIN!<br>STOP LOSS BHI FAIL?</div>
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
