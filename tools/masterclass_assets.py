"""Voice (Sarvam sunny_hi_reels) + background images for a masterclass lesson.

  python tools/masterclass_assets.py masterclass/<folder> voice    # Sarvam sunny_hi_reels, voice/<id>.wav
  python tools/masterclass_assets.py masterclass/<folder> images   # 1920x1080 AI backgrounds, img/<file>

Reads <folder>/script.json (scenes[id, kind, img, prompt, say]). Existing files are reused.
"""
import json, os, sys, wave

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def main():
    folder, what = sys.argv[1], sys.argv[2]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    if "parts" in s:  # full lesson: flatten the parts
        s["scenes"] = [sc for part in s["parts"] for sc in part["scenes"]]
    if what == "voice":
        from longform_tts_sarvam import tts
        # masterclass voice locked 6 Dec 2026: Sunny hi_reels (bulbul:v4-flash)
        cfg = {"speaker": "sunny_hi_reels", "model": "bulbul:v4-flash", "pace": 1.1, "temperature": 0.9, **s.get("sarvam", {})}
        os.makedirs(os.path.join(folder, "voice"), exist_ok=True)
        for sc in s["scenes"]:
            p = os.path.join(folder, "voice", sc["id"] + ".wav")
            if not os.path.exists(p):
                open(p, "wb").write(tts(sc["say"], cfg))
            with wave.open(p) as w:
                print(sc["id"], round(w.getnframes() / w.getframerate(), 2), flush=True)
    else:
        import backgrounds
        backgrounds.STYLE = (", cinematic film still, dramatic lighting, rich contrast, shallow depth of field, "
                             "no text, no letters, no logos, no watermark")
        for i, sc in enumerate(s["scenes"]):
            if sc.get("img"):
                p = os.path.join(folder, "img", sc["img"])
                r = backgrounds.fetch(sc["prompt"], p, w=1920, h=1180, seed=11 + i)
                print(sc["id"], "OK" if r else "FAILED", flush=True)


if __name__ == "__main__":
    main()
