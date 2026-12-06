"""Original, copyright-free background track with its own settings per video (user: never the same bg sound).

  python tools/masterclass_music.py OUT.wav SECONDS --style hiphop|corporate|lofi|house --key 0..11 --seed N

Each style = its own tempo range, chord progression, drum pattern and lead sound. key transposes, seed changes
the melody/arp pattern and small timing details. Log every track in masterclass/music_log.md so none repeats.
"""
import argparse, wave

import numpy as np

SR = 44100
PROG = {  # semitone offsets of chord roots from the key, + chord quality
    "pop": [(0, "maj"), (7, "maj"), (9, "min"), (5, "maj")],          # I V vi IV
    "minor": [(0, "min"), (8, "maj"), (3, "maj"), (10, "maj")],       # i VI III VII
    "jazzy": [(2, "min7"), (7, "dom7"), (0, "maj7"), (9, "min7")],    # ii V I vi
    "lift": [(5, "maj"), (0, "maj"), (7, "maj"), (9, "min")],         # IV I V vi
}
QUAL = {"maj": [0, 4, 7], "min": [0, 3, 7], "maj7": [0, 4, 7, 11], "min7": [0, 3, 7, 10], "dom7": [0, 4, 7, 10]}
STYLE = {  # bpm, progression, lead, kick pattern (16 steps), snare steps, hat density, swing
    "hiphop": dict(bpm=92, prog="jazzy", lead="keys", kick=[0, 7, 10], snare=[4, 12], hats=8, swing=.12),
    "corporate": dict(bpm=110, prog="pop", lead="pluck", kick=[0, 4, 8, 12], snare=[4, 12], hats=16, swing=0),
    "lofi": dict(bpm=80, prog="jazzy", lead="keys", kick=[0, 9], snare=[4, 12], hats=8, swing=.18),
    "house": dict(bpm=122, prog="lift", lead="pluck", kick=[0, 4, 8, 12], snare=[4, 12], hats=16, swing=0),
}


def hz(semi):  # semitones from A3 (220 Hz)
    return 220.0 * 2 ** (semi / 12)


def smooth(x, k):
    return np.convolve(x, np.ones(k) / k, "same")


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t * d)


def tone(f, dur, kind):
    n = int(dur * SR)
    t = np.arange(n) / SR
    if kind == "pluck":
        x = np.sign(np.sin(2 * np.pi * f * t)) * .35 + np.sin(2 * np.pi * f * t) * .65
        return smooth(x, 6) * env(n, .003, 9)
    if kind == "keys":  # soft electric-piano: sine + bell partial
        return (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 6)) * env(n, .005, 3.2)
    if kind == "pad":
        x = sum(np.sin(2 * np.pi * f * d * t) for d in (1, 1.004, .996))
        return x / 3 * np.minimum(1, t / .25) * np.minimum(1, (dur - t) / .3).clip(0)
    if kind == "bass":
        return np.tanh(2.2 * np.sin(2 * np.pi * f * t)) * env(n, .004, 2.5)
    raise ValueError(kind)


def drums(kind, rng):
    if kind == "kick":
        n = int(.35 * SR); t = np.arange(n) / SR  # noqa: E702
        return np.sin(2 * np.pi * 55 * t * (1 + 3 * np.exp(-t * 30))) * np.exp(-t * 9)
    if kind == "snare":
        n = int(.25 * SR); t = np.arange(n) / SR  # noqa: E702
        return (rng.normal(0, 1, n) * .6 + np.sin(2 * np.pi * 190 * t) * .5) * np.exp(-t * 18)
    n = int(.05 * SR)
    x = rng.normal(0, 1, n)
    return (x - smooth(x, 4)) * np.exp(-np.arange(n) / SR * 80)


def render(seconds, style, key, seed):
    st, rng = STYLE[style], np.random.default_rng(seed)
    beat = 60 / st["bpm"]; step = beat / 4; bar = beat * 4  # noqa: E702
    n = int(seconds * SR)
    mus, drm = np.zeros(n + SR * 3, np.float32), np.zeros(n + SR * 3, np.float32)

    def put(buf, sig, at, g):
        i = int(at * SR)
        if 0 <= i < len(buf):
            buf[i:i + len(sig)] += (sig[: len(buf) - i] * g).astype(np.float32)

    prog = PROG[st["prog"]]
    arp = rng.permutation([0, 1, 2, 1, 2, 0, 2, 1])
    octs = rng.choice([0, 12], 8)
    b, t = 0, 0.0
    while t < seconds:
        root, q = prog[b % len(prog)]
        notes = [key + root + iv for iv in QUAL[q]]
        for nt in notes:  # pad
            put(mus, tone(hz(nt - 12), bar, "pad"), t, .10)
        put(mus, tone(hz(key + root - 24), beat * 1.8, "bass"), t, .30)
        put(mus, tone(hz(key + root - 24), beat * 1.5, "bass"), t + beat * 2.5, .22)
        if b >= 1:  # lead arp from bar 2
            for s in range(0, 16, 2):
                k = arp[(s // 2) % 8] % len(notes)
                sw = st["swing"] * step if (s // 2) % 2 else 0
                put(mus, tone(hz(notes[k] + octs[s // 2]), step * 3, st["lead"]), t + s * step + sw, .13)
        if b >= 2:  # drums from bar 3
            for s in range(16):
                sw = st["swing"] * step if s % 2 else 0
                if s in st["kick"]:
                    put(drm, drums("kick", rng), t + s * step, .55)
                if s in st["snare"]:
                    put(drm, drums("snare", rng), t + s * step, .28)
                if (st["hats"] == 16 or s % 2 == 0) and s not in st["snare"]:
                    put(drm, drums("hat", rng), t + s * step + sw, .10 + .05 * (s % 4 == 2))
        b, t = b + 1, t + bar
    mix = (mus + drm)[:n]
    fade = int(1.5 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)
    return mix / (np.abs(mix).max() + 1e-9) * .8


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("seconds", type=float)  # noqa: E702
    ap.add_argument("--style", default="hiphop", choices=STYLE)
    ap.add_argument("--key", type=int, default=0)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    x = (render(a.seconds, a.style, a.key, a.seed) * 32767).astype(np.int16)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())  # noqa: E702


if __name__ == "__main__":
    main()
