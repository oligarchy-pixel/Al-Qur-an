"""Pembantu kecil untuk episode 246+ (audio standar & progres per-frasa)."""
from common import *
from rich2 import *


def ep_audio(DUR, SEQ, T, E, seed, notes, kinds=("bead", "tick"), noise=(800, 3000, 0.003), gain=0.010, rv=None):
    x = pad_bed(DUR, notes, gain, noise, seed)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx(kinds[i % len(kinds)], seed + 1 + i), st + 0.3, 0.05, ((-1) ** i) * 0.3)
    rich_sfx2(s, T, E, seed + 29)
    return finish(x, s, SEQ, rv) if rv else finish(x, s, SEQ)


def gprog(t, SEQ, n, reps):
    g = [0.0] * n
    for i, (s, e, _) in enumerate(SEQ):
        g[i % n] += clamp((t - s) / (e - s)) / reps
    return g


def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def blur_shape(size, draw_fn, radius, col, a=255):
    m = Image.new("L", size, 0); draw_fn(ImageDraw.Draw(m))
    m = m.filter(ImageFilter.GaussianBlur(radius))
    im = Image.new("RGBA", size, col + (0,)); im.putalpha(m.point(lambda v: v * a // 255))
    return im
