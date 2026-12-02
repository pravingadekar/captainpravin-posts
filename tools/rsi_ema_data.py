"""Illustrative gold-style series with real EMA50 and RSI14 (Wilder) math, for hf_reel_rsi_ema.py and its cover."""
import random

N_WARM, N_SHOW = 80, 30


def ema(xs, n):
    k, out = 2 / (n + 1), [xs[0]]
    for x in xs[1:]:
        out.append(out[-1] + k * (x - out[-1]))
    return out


def rsi(xs, n=14):
    out = [None] * len(xs)
    g = [max(xs[i] - xs[i - 1], 0) for i in range(1, len(xs))]
    l = [max(xs[i - 1] - xs[i], 0) for i in range(1, len(xs))]
    ag, al = sum(g[:n]) / n, sum(l[:n]) / n
    for i in range(n, len(xs)):
        if i > n:
            ag = (ag * (n - 1) + g[i - 1]) / n
            al = (al * (n - 1) + l[i - 1]) / n
        out[i] = 100 if al == 0 else 100 - 100 / (1 + ag / al)
    return out


def build(seed=1):
    rng = random.Random(seed)
    closes, p = [], 4200.0
    for i in range(N_WARM + N_SHOW):
        j = i - N_WARM
        if j < 0:
            drift = 0.6
        elif j < 13:
            drift = -6.5
        elif j < 16:
            drift = 2
        else:
            drift = 8.5
        p += drift + rng.uniform(-9, 9)
        closes.append(p)
    e, r = ema(closes, 50), rsi(closes)
    candles = []
    for i in range(N_WARM, N_WARM + N_SHOW):
        o, c = closes[i - 1], closes[i]
        hi = max(o, c) + rng.uniform(1.5, 6)
        lo = min(o, c) - rng.uniform(1.5, 6)
        candles.append((o, c, hi, lo))
    return candles, e[N_WARM:], r[N_WARM:]


if __name__ == "__main__":
    for s in range(1, 30):
        cs, e, r = build(s)
        lo_i = min(range(15), key=lambda i: r[i]); hi_i = max(range(15, 30), key=lambda i: r[i])
        cross = next((i for i in range(30) if cs[i][1] > e[i] and i > 5), None)
        print(s, round(r[lo_i], 1), lo_i, round(r[hi_i], 1), hi_i, "cross", cross)
