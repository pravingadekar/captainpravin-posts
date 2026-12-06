"""Lesson 1 thumbnail (1280x720) in the masterclass style: green money bg + paper strip + 3D title."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
from html_render import screenshot  # noqa: E402
from PIL import Image  # noqa: E402

FONT = "../../../tools/fonts/Poppins-ExtraBold.ttf"
HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=Anton&display=swap');
@font-face{font-family:P;src:url("%s")}
html,body{margin:0;width:1280px;height:720px;overflow:hidden}
body{background:radial-gradient(circle at 70%% 45%%,#2a9150 0%%,#14592f 45%%,#0a2e18 100%%);position:relative;font-family:Anton}
.d{position:absolute;font-family:Anton;color:#ffffff10;font-size:420px;line-height:1}
.strip{position:absolute;left:-20px;right:-20px;bottom:-20px;height:200px;background:#f3efe6;
 clip-path:polygon(0 22%%,6%% 14%%,12%% 24%%,19%% 12%%,27%% 22%%,34%% 10%%,42%% 20%%,50%% 9%%,58%% 21%%,66%% 11%%,74%% 23%%,82%% 12%%,90%% 22%%,100%% 10%%,100%% 100%%,0 100%%)}
.ystrip{position:absolute;left:-30px;top:-30px;width:520px;height:120px;background:#f7c51e;transform:rotate(-4deg);
 clip-path:polygon(0 0,100%% 0,97%% 30%%,100%% 55%%,96%% 80%%,99%% 100%%,0 100%%)}
.les{position:absolute;left:40px;top:22px;font-size:54px;color:#111;transform:skewX(-7deg)}
.t{position:absolute;left:44px;top:130px;font-size:170px;line-height:.98;color:#fff;transform:skewX(-7deg);
 text-shadow:4px 4px 0 #111,8px 8px 0 #111,12px 12px 0 #111,20px 24px 30px rgba(0,0,0,.45)}
.t b{font-weight:400;color:#f7c51e}
.num{position:absolute;right:40px;top:150px;text-align:right;font-size:150px;line-height:1;color:#4ade80;
 text-shadow:0 0 30px #22c55e,0 0 70px #22c55e88}
.num small{display:block;font-family:P;font-size:34px;color:#fff;text-shadow:none;margin-top:8px}
.note{position:absolute;width:230px;height:110px;border-radius:10px;background:linear-gradient(135deg,#86efac,#16a34a);
 border:4px solid #0a2e18;box-shadow:0 10px 20px #0006}
.note:after{content:"$";position:absolute;left:0;right:0;text-align:center;top:10px;font-size:70px;color:#0a2e18aa}
.k{position:absolute;left:44px;bottom:42px;font-size:70px;color:#111;transform:skewX(-7deg)}
.k span{background:#22c55e;padding:0 18px;box-shadow:6px 6px 0 #111}
.brand{position:absolute;right:40px;bottom:46px;font:800 26px P;color:#fff;background:#111;padding:10px 22px;border-radius:30px}
.brand i{color:#22c55e;font-style:normal}
</style></head><body>
<div class="d" style="left:560px;top:-60px">$</div><div class="d" style="left:960px;top:330px">$</div>
<div class="note" style="right:250px;top:420px;transform:rotate(-12deg)"></div>
<div class="note" style="right:110px;top:450px;transform:rotate(8deg)"></div>
<div class="ystrip"></div><div class="les">LESSON 1</div>
<div class="t">FOREX<br><b>KYA HAI?</b></div>
<div class="num">$9.6T<small>ROZ KA BAZAAR</small></div>
<div class="strip"></div>
<div class="k">ZERO SE <span>PRO</span></div>
<div class="brand"><i>/</i> CAPTAIN PRAVIN</div>
</body></html>""" % FONT

if __name__ == "__main__":
    h = os.path.join(HERE, "thumb.html")
    open(h, "w", encoding="utf-8").write(HTML)
    png = os.path.join(HERE, "thumb.png")
    screenshot(h, png, 1280, 720)
    Image.open(png).convert("RGB").resize((1280, 720)).save(os.path.join(HERE, "thumb.jpg"), quality=92)
    print("ok")
