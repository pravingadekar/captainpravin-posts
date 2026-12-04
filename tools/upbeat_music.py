"""Original, copyright-free UPBEAT background track for explainer reels (numpy synth).

120 BPM, C minor i-VI-III-VII (Cm - Ab - Eb - Bb): punchy kick, clap on 2 & 4, off-beat hats, side-chained detuned
saw chords (low-passed), 16th pluck arpeggio, sub bass. First 2 bars without drums (intro), then full groove.

  python tools/upbeat_music.py OUT.wav SECONDS
"""
import sys, wave

import numpy as np

SR = 44100
BPM = 120
BEAT = 60 / BPM
BAR = 4 * BEAT
CHORDS = [  # root (bass) Hz, chord tones Hz
    (65.41, [261.63, 311.13, 392.00]),   # Cm
    (51.91, [207.65, 261.63, 311.13]),   # Ab
    (77.78, [233.08, 311.13, 392.00]),   # Eb (Bb Eb G)
    (58.27, [233.08, 293.66, 349.23]),   # Bb
]


def lowpass(x, cut):
    a = np.exp(-2 * np.pi * cut / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(x.size):           # small one-pole filter; fine for ~1 min of audio
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def saw(f, t):
    return 2 * ((f * t) % 1.0) - 1


def render(seconds):
    n = int(seconds * SR)
    out = np.zeros(n, np.float32)
    rng = np.random.default_rng(5)

    def put(sig, at):
        i = int(at * SR)
        if i >= n:
            return
        j = min(n, i + sig.size)
        out[i:j] += sig[: j - i]

    # one-shot sounds
    tk = np.arange(int(0.35 * SR)) / SR
    kick = (np.sin(2 * np.pi * (45 * tk + 90 * (1 - np.exp(-tk * 30)) / 30)) * np.exp(-tk * 9)).astype(np.float32)
    tc = np.arange(int(0.2 * SR)) / SR
    clap = (rng.standard_normal(tc.size) * np.exp(-tc * 22)).astype(np.float32)
    clap = clap - lowpass(clap, 900)
    th = np.arange(int(0.08 * SR)) / SR
    hat = rng.standard_normal(th.size) * np.exp(-th * 60)
    hat = (hat - lowpass(hat, 6000)).astype(np.float32)

    # side-chain envelope (duck after every beat)
    t = np.arange(n) / SR
    pos = (t % BEAT) / BEAT
    duck = (0.35 + 0.65 * np.clip(pos / 0.45, 0, 1)).astype(np.float32)

    bars = int(np.ceil(seconds / BAR))
    pad = np.zeros(n, np.float32)
    bass = np.zeros(n, np.float32)
    arp = np.zeros(n, np.float32)
    for b in range(bars):
        root, tones = CHORDS[b % 4]
        a0 = b * BAR
        i0, i1 = int(a0 * SR), min(n, int((a0 + BAR) * SR))
        if i0 >= n:
            break
        tt = t[i0:i1] - a0
        chord = sum(saw(f * d, tt) for f in tones for d in (0.996, 1.004)) / 6
        env = np.minimum(1, tt / 0.03) * (0.85 + 0.15 * np.cos(2 * np.pi * tt / BAR))
        pad[i0:i1] += (chord * env).astype(np.float32)
        # bass: 8th notes on root
        for k in range(8):
            s = a0 + k * BEAT / 2
            tb = np.arange(int(BEAT / 2 * 0.9 * SR)) / SR
            note = np.sin(2 * np.pi * root * 2 * tb) * 0.8 + np.sign(np.sin(2 * np.pi * root * 2 * tb)) * 0.2
            sig = (note * np.exp(-tb * 4)).astype(np.float32)
            i = int(s * SR)
            j = min(n, i + sig.size)
            if i < n:
                bass[i:j] += sig[: j - i]
        # 16th pluck arpeggio, up the chord and an octave
        seq = tones + [tones[0] * 2, tones[1] * 2, tones[2] * 2, tones[1] * 2, tones[0] * 2]
        for k in range(16):
            s = a0 + k * BEAT / 4
            f = seq[k % len(seq)]
            tp = np.arange(int(0.22 * SR)) / SR
            sig = ((np.sin(2 * np.pi * f * tp) + 0.4 * np.sin(4 * np.pi * f * tp)) * np.exp(-tp * 16)).astype(np.float32)
            i = int(s * SR)
            j = min(n, i + sig.size)
            if i < n:
                arp[i:j] += sig[: j - i]
        # drums after a 2-bar intro
        if b >= 2:
            for k in range(4):
                put(kick * 0.95, a0 + k * BEAT)
                put(hat * 0.35, a0 + k * BEAT + BEAT / 2)
            put(clap * 0.55, a0 + BEAT)
            put(clap * 0.55, a0 + 3 * BEAT)
            for k in range(8):
                put(hat * 0.12, a0 + k * BEAT / 2)

    pad = lowpass(pad, 1800) * duck
    intro = np.clip(t / (2 * BAR), 0.35, 1).astype(np.float32)
    mix = out + pad * 0.32 * intro + lowpass(bass, 400) * duck * 0.45 + arp * 0.10
    fade = int(1.5 * SR)
    mix[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))
    mix[-fade:] *= np.linspace(1, 0, fade)
    mix /= max(np.abs(mix).max(), 1e-6) / 0.9
    return mix


def main(path, seconds):
    mix = render(seconds)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    print("wrote", path, seconds, "s")


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]))
