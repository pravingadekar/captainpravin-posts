"""Catchy 9:16 cover for the RSI vs EMA reel (also the YouTube Shorts thumbnail). Key text inside the centre 1080x1440.

  python tools/thumb_rsi_ema.py reels/2026-12-05-rsi-vs-ema
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from html_render import screenshot  # noqa: E402
from rsi_ema_data import build  # noqa: E402

W, H = 1080, 1920
G, R, Y = "#22e58b", "#ff3b5c", "#fbbf24"
CS, EMA50, _ = build()
P0, P1, YT, YB = 4145, 4320, 660, 1040
CX0, CSTEP, CW = 70, 32, 22


def px(i):
    return CX0 + i * CSTEP


def py(p):
    return YB - (p - P0) / (P1 - P0) * (YB - YT)


def main():
    folder = sys.argv[1]
    fonts = os.path.join(HERE, "fonts").replace("\\", "/")
    cs = ""
    for i, (o, c, hi, lo) in enumerate(CS):
        col = G if c >= o else R
        x = px(i)
        top, bot = py(max(o, c)), py(min(o, c))
        cs += (f'<g style="filter:drop-shadow(0 0 8px {col})"><line x1="{x + CW / 2}" y1="{py(hi):.0f}" x2="{x + CW / 2}" '
               f'y2="{py(lo):.0f}" stroke="{col}" stroke-width="4"/><rect x="{x}" y="{top:.0f}" width="{CW}" '
               f'height="{max(bot - top, 5):.0f}" rx="4" fill="{col}"/></g>')
    em = " ".join(f"{px(i) + CW / 2:.0f},{py(v):.0f}" for i, v in enumerate(EMA50))
    svg = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">{cs}'
           f'<polyline points="{em}" fill="none" stroke="{Y}" stroke-width="9" stroke-linecap="round" '
           f'style="filter:drop-shadow(0 0 14px {Y})"/></svg>')
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'P';src:url('file:///{fonts}/Poppins-ExtraBold.ttf');font-weight:900}}
@font-face{{font-family:'H';src:local('Nirmala UI Bold'),local('NirmalaUI-Bold'),local('Nirmala UI');font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(circle at 50% 45%,#2a1f05 0%,#0a0804 55%,#000 100%);
 font-family:'P','H',sans-serif;position:relative;color:#fff}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 2px,transparent 2px),
 linear-gradient(90deg,#ffffff08 2px,transparent 2px);background-size:72px 72px}}
.top{{position:absolute;left:0;right:0;top:240px;text-align:center}}
.pill{{display:inline-block;padding:10px 30px;border-radius:40px;background:{Y};color:#111;font:900 40px 'P';letter-spacing:.06em}}
.l1{{font:900 96px/1.1 'H','P';margin-top:22px;text-shadow:0 6px 30px #000}}
.l2{{font:900 118px/1.1 'P','H';color:{Y};text-shadow:0 0 40px {Y}99}}
.tiles{{position:absolute;left:70px;right:70px;top:1090px;display:flex;gap:30px;align-items:center}}
.t{{flex:1;padding:22px 10px 26px;border-radius:36px;text-align:center}}
.t b{{display:block;font:900 130px/1.05 'P'}}
.t span{{font:900 52px 'H'}}
.e{{background:{Y};color:#111;box-shadow:0 0 60px {Y}88}}
.r{{background:#0e0e0e;border:7px solid #e2e8f0;box-shadow:0 0 50px #e2e8f088}}
.vs{{font:900 64px 'H';color:#ffffffaa}}
.mk{{position:absolute;left:0;right:0;top:1390px;text-align:center}}
.mk span{{display:inline-block;padding:10px 36px 16px;border-radius:24px;background:{R};font:900 58px 'H','P';
 transform:rotate(-2deg);box-shadow:0 0 50px {R}aa}}
.brand{{position:absolute;left:0;right:0;top:1560px;text-align:center;font:900 32px 'P';letter-spacing:.2em;color:#ffffff88}}
</style></head><body><div class="grid"></div>{svg}
<div class="top"><div class="pill">GOLD · XAUUSD</div>
<div class="l1">गोल्ड के लिए</div><div class="l2">BEST इंडिकेटर?</div></div>
<div class="tiles"><div class="t e"><b>EMA</b><span>ट्रेंड</span></div><div class="vs">या</div>
<div class="t r"><b>RSI</b><span>मोमेंटम</span></div></div>
<div class="mk"><span>10 इंडिकेटर = सबसे बड़ी गलती</span></div>
<div class="brand">TRADE WITH CAPTAIN PRAVIN</div>
</body></html>"""
    hp = os.path.join(folder, "thumb.html")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(doc)
    out = os.path.join(folder, "thumb.png")
    screenshot(hp, out, W, H)
    print("wrote", out)


if __name__ == "__main__":
    main()
