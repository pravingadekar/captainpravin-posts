"""Voice each chapter of a dark hook reel with Sarvam bulbul "ratan".

  python tools/reel_voice_sarvam.py reels/<folder>

Reads <folder>/script.json chapters [{id, text}] (+ optional "sarvam" overrides) and writes <folder>/voice/<id>.wav.
Existing wavs are reused (delete one to redo it). Needs SARVAM_API_KEY (never printed).
"""
import json, os, sys, wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from longform_tts_sarvam import tts  # noqa: E402


def main():
    folder = sys.argv[1]
    s = json.load(open(os.path.join(folder, "script.json"), encoding="utf-8"))
    cfg = {"speaker": "ratan", "model": "bulbul:v3", "pace": 1.1, "temperature": 0.9, **s.get("sarvam", {})}
    out = os.path.join(folder, "voice")
    os.makedirs(out, exist_ok=True)
    total = 0.0
    for c in s["chapters"]:
        p = os.path.join(out, f"{c['id']}.wav")
        if not os.path.exists(p):
            with open(p, "wb") as f:
                f.write(tts(c["text"], cfg))
        with wave.open(p) as w:
            d = w.getnframes() / w.getframerate()
        total += d
        print(c["id"], round(d, 2), flush=True)
    print("total", round(total, 1), "s")


if __name__ == "__main__":
    main()
