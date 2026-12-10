"""Fill the pre-made US CPI result reel kit with the actual numbers (10 Dec 2026, Nov CPI).

  python tools/cpi_result_prep.py reels/2026-12-10-cpi-result --headline 3.8 --core 3.0 [--source "BLS, CNBC"]
  python tools/reel_voice_sarvam.py reels/2026-12-10-cpi-result        # voices only c2 + c3 (the rest is pre-recorded)
  python tools/hf_reel_editorial_cpi.py reels/2026-12-10-cpi-result
  cd reels/2026-12-10-cpi-result/hf && npx --yes hyperframes@0.9.52 render --quality delivery -o out.mp4

Scenario comes from headline YoY vs forecast 3.7%: hot (above), cool (below), inline (equal).
Pre-recorded voices are in <folder>/kit/voice (c1_*, c4_*, c5, c6).
"""
import argparse, json, os, shutil, sys
sys.stdout.reconfigure(encoding="utf-8")

H_FC, C_FC = 3.7, 2.9
H_PREV, C_PREV = 3.7, 2.6
DIG = "शून्य एक दो तीन चार पांच छह सात आठ नौ".split()


def words(v):
    a, b = f"{v:.1f}".split(".")
    return f"{DIG[int(a)]} दशमलव {DIG[int(b)]}" if int(a) < 10 else f"{a}.{b}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--headline", type=float, required=True, help="headline CPI YoY %%")
    ap.add_argument("--core", type=float, required=True, help="core CPI YoY %%")
    ap.add_argument("--source", default="BLS")
    a = ap.parse_args()
    h, c = round(a.headline, 1), round(a.core, 1)
    sc = "hot" if h > H_FC else "cool" if h < H_FC else "inline"
    c2 = (f"हेडलाइन सीपीआई, {words(h)} प्रतिशत आया, ठीक अनुमान जितना।" if sc == "inline" else
          f"हेडलाइन सीपीआई, {words(h)} प्रतिशत आया। अनुमान था, तीन दशमलव सात प्रतिशत।")
    c3 = f"कोर सीपीआई, यानी खाना और एनर्जी हटाकर, {words(c)} प्रतिशत। अनुमान था, दो दशमलव नौ प्रतिशत।"
    kit = json.load(open(os.path.join(a.folder, "kit", "script.json"), encoding="utf-8"))
    kt = {ch["id"]: ch["text"] for ch in kit["chapters"]}
    s = {
        "topic": f"US CPI November 2026 result (10 Dec 2026): headline {h}% vs {H_FC}% forecast, core {c}% vs {C_FC}%",
        "facts": [f"Actual (source: {a.source}): headline CPI {h}% YoY, core {c}% YoY.",
                  f"Forecast (Dow Jones survey, 4 Dec 2026): headline {H_FC}%, core {C_FC}%. Previous (Sep 2026, BLS): {H_PREV}% / {C_PREV}%.",
                  "Fed 9 Dec 2026: +0.25% to 4.00-4.25%, vote 12-0 (federalreserve.gov)."],
        "data": {"headline": h, "core": c, "scenario": sc, "h_fc": H_FC, "c_fc": C_FC, "source": a.source},
        "sarvam": kit["sarvam"],
        "chapters": [{"id": "c1", "text": kt[f"c1_{sc}"]}, {"id": "c2", "text": c2}, {"id": "c3", "text": c3},
                     {"id": "c4", "text": kt[f"c4_{sc}"]}, {"id": "c5", "text": kt["c5"]}, {"id": "c6", "text": kt["c6"]}],
    }
    json.dump(s, open(os.path.join(a.folder, "script.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    vd = os.path.join(a.folder, "voice")
    os.makedirs(vd, exist_ok=True)
    for dst, src in (("c1", f"c1_{sc}"), ("c4", f"c4_{sc}"), ("c5", "c5"), ("c6", "c6")):
        shutil.copy(os.path.join(a.folder, "kit", "voice", f"{src}.wav"), os.path.join(vd, f"{dst}.wav"))
    for k in ("c2", "c3"):
        p = os.path.join(vd, f"{k}.wav")
        if os.path.exists(p):
            os.remove(p)

    word = {"hot": "zyada", "cool": "kam", "inline": "barabar"}[sc]
    hook = {"hot": "US mehngai forecast se ZYADA aayi! 🔺", "cool": "US mehngai forecast se KAM aayi! 🔻",
            "inline": "US mehngai bilkul forecast ke BARABAR aayi! ⚖️"}[sc]
    fed = {"hot": "Kal hi Fed ne rate badhaya tha. Mehngai zyada rahi to aage aur sakhti ki charcha tez ho sakti hai.",
           "cool": "Kal hi Fed ne rate badhaya tha. Mehngai kam rahi to Fed par dabav thoda kam ho sakta hai.",
           "inline": "Kal hi Fed ne rate badhaya tha. Forecast jaisa data, yaani aaj koi bada surprise nahi."}[sc]
    cap = f"""{hook} US CPI (November) ka result aa gaya 👇

📌 Headline CPI: {h}% (forecast {H_FC}%, pichhla {H_PREV}%)
📌 Core CPI: {c}% (forecast {C_FC}%, pichhla {C_PREV}%)
Yaani headline mehngai forecast se {word}.

1️⃣ Core CPI = khana aur energy hata ke mehngai. Fed ise dhyan se dekhta hai.
2️⃣ {fed}
3️⃣ Aise bade data ke baad USD aur Gold mein kuch minute tez utaar-chadhaav aur zyada spread aata hai.

Mera niyam: news ke baad 15 minute ruko, phir chart dekho.

Aapne aaj trade liya ya ruke? Comment mein batao 👇

Follow + Subscribe karo @tradewithcaptainpravin
🔴 Hum roz raat 9 baje YouTube par LIVE aate hain, live mein hamare saath judo!

AI generated video (AI voice, illustrative charts). Source: {a.source} (CPI Nov 2026); forecast: Dow Jones economist survey; Fed statement 9 Dec 2026. Koi prediction ya buy/sell call nahi.
Disclaimer: Sirf shaikshik content. Ye financial salah nahi hai. Forex/CFD trading mein bahut zyada risk hai, aapka paisa doob sakta hai.

#USCPI #CPIData #Inflation #FederalReserve #ForexNews #Dollar #Gold #XAUUSD #ForexIndia #forextrading #tradinghindi #tradewithcaptainpravin
"""
    open(os.path.join(a.folder, "caption.txt"), "w", encoding="utf-8").write(cap)
    print("scenario", sc, "| c2:", c2, "| c3:", c3)


if __name__ == "__main__":
    main()
