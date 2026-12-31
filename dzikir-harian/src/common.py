"""Mesin render bersama untuk seri Dzikir Harian (9:16, 1080x1920, 30 fps)."""
import os, math, wave, subprocess, multiprocessing as mp, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, SR = 1080, 1920, 30, 44100
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.environ.get("DZ_FONTS", os.path.join(ROOT, "src", "fonts"))
OUT = os.path.join(ROOT, "output")
HANDLE = "@alurziyadahku"

FONTS = {
    "amiri": "Amiri-Regular.ttf", "amiri_b": "Amiri-Bold.ttf", "quran": "AmiriQuran-Regular.ttf",
    "ruqaa": "ArefRuqaa-Regular.ttf", "kufi": "ReemKufi.ttf", "naskh": "NotoNaskhArabic.ttf",
    "serif": "CormorantGaramond.ttf", "sans": "Montserrat.ttf", "hand": "Caveat.ttf", "mono": "JetBrainsMono-Bold.ttf",
}
VAR_W = {"sans": True, "serif": True, "kufi": True, "naskh": True, "hand": True}


@functools.lru_cache(maxsize=256)
def font(name, size, weight=None):
    f = ImageFont.truetype(os.path.join(FONT_DIR, FONTS[name]), size, layout_engine=ImageFont.Layout.RAQM)
    if weight and VAR_W.get(name):
        try:
            axes = f.get_variation_axes()
            f.set_variation_by_axes([max(a["minimum"], min(a["maximum"], weight)) for a in axes])
        except Exception:
            pass
    return f


def is_ar(s):
    return any("\u0600" <= c <= "\u06ff" or "\u0750" <= c <= "\u08ff" or "\ufb50" <= c <= "\ufefc" for c in s)


def _wrap(text, f, max_w, d):
    out = []
    for para in text.split("\n"):
        words, line = para.split(" "), ""
        for w_ in words:
            cand = (line + " " + w_).strip()
            if max_w and line and f.getlength(cand, direction=d) > max_w:
                out.append(line); line = w_
            else:
                line = cand
        out.append(line)
    return out


@functools.lru_cache(maxsize=2048)
def text_img(text, fname="sans", size=40, color=(255, 255, 255, 255), max_w=None, align="center",
             gap=1.25, weight=None, track=0, shadow=0, shadow_col=(0, 0, 0, 160)):
    """Render teks (Arab otomatis RTL) ke gambar RGBA terpotong rapat."""
    f = font(fname, size, weight)
    ar = is_ar(text)
    d = "rtl" if ar else None
    if len(color) == 3:
        color = tuple(color) + (255,)
    lines = _wrap(text, f, max_w, d)
    asc, desc = f.getmetrics()
    lh = int((asc + desc) * gap)
    def lw(s):
        if track and not ar:
            return sum(f.getlength(c) for c in s) + track * max(0, len(s) - 1)
        return f.getlength(s, direction=d)
    widths = [lw(l) for l in lines]
    pad = int(size * 0.6) + shadow * 2
    Wd = int(max(widths + [1])) + pad * 2
    Hd = lh * len(lines) + pad * 2
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    for i, (l, wl) in enumerate(zip(lines, widths)):
        x = pad + (0 if align == "left" else (Wd - 2 * pad - wl) if align == "right" else (Wd - 2 * pad - wl) / 2)
        y = pad + i * lh
        if track and not ar:
            for c in l:
                dr.text((x, y), c, font=f, fill=color)
                x += f.getlength(c) + track
        else:
            dr.text((x, y), l, font=f, fill=color, direction=d)
    if shadow:
        a = im.getchannel("A").filter(ImageFilter.GaussianBlur(shadow))
        sh = Image.new("RGBA", im.size, shadow_col[:3] + (0,))
        sh.putalpha(a.point(lambda v: int(v * shadow_col[3] / 255)))
        sh.alpha_composite(im)
        im = sh
    bb = im.getbbox() or (0, 0, 1, 1)
    m = 4 + shadow * 2
    return im.crop((max(0, bb[0] - m), max(0, bb[1] - m), min(Wd, bb[2] + m), min(Hd, bb[3] + m)))


def fade(im, a):
    if a >= 0.999:
        return im
    arr = np.array(im)
    arr[..., 3] = (arr[..., 3].astype(np.float32) * max(0.0, a)).astype(np.uint8)
    return Image.fromarray(arr)


def paste(canvas, im, cx, cy, a=1.0, scale=1.0, anchor="c"):
    """Tempel gambar RGBA di (cx,cy) = titik tengah (anchor 'c'), dengan alpha dan skala."""
    if a <= 0.003 or im is None:
        return
    if abs(scale - 1) > 0.002:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BICUBIC)
    im = fade(im, a)
    x = int(cx - im.width / 2) if anchor in ("c", "t", "b") else int(cx) if anchor == "l" else int(cx - im.width)
    y = int(cy - im.height / 2) if anchor in ("c", "l", "r") else int(cy) if anchor == "t" else int(cy - im.height)
    canvas.alpha_composite(im, (x, y)) if (x >= 0 and y >= 0 and x + im.width <= canvas.width and y + im.height <= canvas.height) else _safe_paste(canvas, im, x, y)


def _safe_paste(canvas, im, x, y):
    l, t = max(0, -x), max(0, -y)
    r, b = min(im.width, canvas.width - x), min(im.height, canvas.height - y)
    if r <= l or b <= t:
        return
    canvas.alpha_composite(im.crop((l, t, r, b)), (x + l, y + t))


# ---------- easing ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def lin(t, a, b):
    return clamp((t - a) / (b - a)) if b > a else float(t >= a)

def ease(x):
    x = clamp(x); return x * x * (3 - 2 * x)

def ease_out(x):
    x = clamp(x); return 1 - (1 - x) ** 3

def ease_in(x):
    x = clamp(x); return x ** 3

def back_out(x, s=1.7):
    x = clamp(x) - 1; return 1 + x * x * ((s + 1) * x + s)

def window(t, a, b, fi=0.5, fo=0.5):
    """Opasitas fade-in di a, fade-out di b."""
    return ease(lin(t, a, a + fi)) * (1 - ease(lin(t, b - fo, b)))

def mix(c1, c2, k):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(len(c1)))


# ---------- gambar bantu ----------
def vgrad(w, h, stops):
    """Gradasi vertikal. stops: [(pos0..1,(r,g,b)),...]"""
    y = np.linspace(0, 1, h)[:, None]
    out = np.zeros((h, 1, 3), np.float32)
    ps = [s[0] for s in stops]
    for ch in range(3):
        out[:, 0, ch] = np.interp(y[:, 0], ps, [s[1][ch] for s in stops])
    return Image.fromarray(np.repeat(out, w, 1).astype(np.uint8)).convert("RGBA")


def radial_glow(r, color, power=2.0):
    s = 2 * r
    yy, xx = np.mgrid[0:s, 0:s]
    d = np.sqrt((xx - r + .5) ** 2 + (yy - r + .5) ** 2) / r
    a = np.clip(1 - d, 0, 1) ** power
    arr = np.zeros((s, s, 4), np.uint8)
    arr[..., :3] = color[:3]
    arr[..., 3] = (a * (color[3] if len(color) > 3 else 255)).astype(np.uint8)
    return Image.fromarray(arr)


def sphere(r, base, spec=(255, 255, 255), light=(-0.45, -0.55, 0.7), gloss=40, ambient=0.25, rim=0.25):
    """Sprite bola 3D (butir tasbih) dengan antialias."""
    s = 2 * r + 2
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    x = (xx - s / 2 + .5) / r; y = (yy - s / 2 + .5) / r
    d2 = x * x + y * y
    z = np.sqrt(np.clip(1 - d2, 0, 1))
    L = np.array(light, np.float32); L /= np.linalg.norm(L)
    nd = np.clip(x * L[0] + y * L[1] + z * L[2], 0, 1)
    hv = L + np.array([0, 0, 1.0]); hv /= np.linalg.norm(hv)
    sp = np.clip(x * hv[0] + y * hv[1] + z * hv[2], 0, 1) ** gloss
    rimv = (1 - z) ** 3 * rim
    col = np.array(base, np.float32)[None, None, :] * (ambient + (1 - ambient) * nd[..., None])
    col += np.array(spec, np.float32) * (sp[..., None] * 0.9 + rimv[..., None] * 0.5)
    alpha = np.clip((1 - np.sqrt(d2)) * r + 0.5, 0, 1)
    arr = np.zeros((s, s, 4), np.uint8)
    arr[..., :3] = np.clip(col, 0, 255)
    arr[..., 3] = (alpha * 255).astype(np.uint8)
    return Image.fromarray(arr)


def value_noise(w, h, scale, octaves=4, seed=0):
    rng = np.random.default_rng(seed)
    out = np.zeros((h, w), np.float32); amp, tot = 1.0, 0.0
    for o in range(octaves):
        gw, gh = int(w / scale * 2 ** o) + 2, int(h / scale * 2 ** o) + 2
        g = rng.random((gh, gw)).astype(np.float32)
        im = Image.fromarray((g * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        out += np.asarray(im, np.float32) / 255 * amp; tot += amp; amp *= 0.5
    return out / tot


def watermark(canvas, a=0.55, y=H - 70, col=(255, 255, 255)):
    paste(canvas, text_img(HANDLE, "sans", 26, col + (255,), weight=500, track=2), W / 2, y, a)


# ---------- render ----------
_FN = None

def _work(i):
    im = _FN(i / FPS)
    return im.convert("RGB").tobytes()


def render(name, duration, frame_fn, audio, workers=4, crf=21):
    """Render frame_fn(t)->PIL ke mp4 + mux audio (np.float32 stereo)."""
    global _FN
    _FN = frame_fn
    os.makedirs(os.path.join(OUT, name), exist_ok=True)
    tmp_v = os.path.join(OUT, name, "_video.mp4")
    wav = os.path.join(OUT, name, "_audio.wav")
    write_wav(wav, audio)
    n = int(round(duration * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", str(crf),
                          "-pix_fmt", "yuv420p", "-tune", "animation", tmp_v], stdin=subprocess.PIPE)
    ctx = mp.get_context("fork")
    with ctx.Pool(workers) as pool:
        for k, b in enumerate(pool.imap(_work, range(n), chunksize=6)):
            p.stdin.write(b)
            if k % 300 == 0:
                print(f"  {name}: frame {k}/{n}", flush=True)
    p.stdin.close(); p.wait()
    final = os.path.join(OUT, name, f"{name}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp_v, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a",
                    "160k", "-shortest", "-movflags", "+faststart", final], check=True)
    os.remove(tmp_v); os.remove(wav)
    print("  ->", final, round(os.path.getsize(final) / 1e6, 1), "MB")
    return final


FLAGS = {"cover": False}

def save_cover(name, frame_fn, t, overlay_fn=None):
    FLAGS["cover"] = True
    try:
        im = frame_fn(t)
    finally:
        FLAGS["cover"] = False
    if overlay_fn:
        overlay_fn(im)
    path = os.path.join(OUT, name, f"{name}_cover.jpg")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.convert("RGB").save(path, quality=92)
    return path


def save_caption(name, text):
    path = os.path.join(OUT, name, f"{name}_caption.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text.strip() + "\n")
    return path


# ---------- audio (tanpa musik: suasana alam + efek hitungan) ----------
def silence(d):
    return np.zeros((int(d * SR), 2), np.float32)


def _fft_filter(x, lo=None, hi=None):
    X = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(x.shape[0], 1 / SR)
    m = np.ones_like(f)
    if hi: m *= 1 / (1 + (f / hi) ** 4)
    if lo: m *= 1 / (1 + (lo / np.maximum(f, 1e-3)) ** 4)
    return np.fft.irfft(X * m[:, None] if x.ndim > 1 else X * m, n=x.shape[0], axis=0).astype(np.float32)


def noise_bed(d, lo, hi, seed=1, lfo=0.08, depth=0.4):
    rng = np.random.default_rng(seed)
    n = int(d * SR)
    x = _fft_filter(rng.standard_normal((n, 2)).astype(np.float32), lo, hi)
    t = np.arange(n) / SR
    env = 1 - depth + depth * (0.5 + 0.5 * np.sin(2 * np.pi * lfo * t + rng.random() * 6))
    x *= env[:, None]
    return x / (np.abs(x).max() + 1e-9)


def ocean(d, seed=3, period=7.0):
    rng = np.random.default_rng(seed)
    n = int(d * SR); t = np.arange(n) / SR
    x = _fft_filter(rng.standard_normal((n, 2)).astype(np.float32), 80, 1800)
    ph = (t / period) % 1.0
    env = 0.25 + 0.75 * (np.sin(np.pi * ph) ** 3)
    x *= env[:, None]
    return x / (np.abs(x).max() + 1e-9)


def env_exp(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(t / max(attack, 1e-4), 1) * np.exp(-t / decay)


def sfx(kind, seed=0):
    rng = np.random.default_rng(seed + 7)
    if kind == "bead":   # dua butir kayu beradu
        n = int(0.12 * SR); t = np.arange(n) / SR
        x = rng.standard_normal(n) * env_exp(n, 0.0005, 0.008)
        x = _fft_filter(x, 900, 5000) * 1.4 + np.sin(2 * np.pi * 1450 * t) * env_exp(n, 0.0005, 0.02) * 0.5
    elif kind == "tick":
        n = int(0.08 * SR); t = np.arange(n) / SR
        x = np.sin(2 * np.pi * 2300 * t) * env_exp(n, 0.0003, 0.012) + rng.standard_normal(n) * env_exp(n, 0.0002, 0.003) * 0.4
    elif kind == "drop":  # tetes air
        n = int(0.25 * SR); t = np.arange(n) / SR
        f = 700 + 1100 * (1 - np.exp(-t / 0.02))
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.001, 0.04)
    elif kind == "thump":
        n = int(0.3 * SR); t = np.arange(n) / SR
        f = 90 * np.exp(-t / 0.15) + 45
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.002, 0.09) + _fft_filter(rng.standard_normal(n), 200, 2000) * env_exp(n, 0.0005, 0.01) * 0.3
    elif kind == "sparkle":
        n = int(0.6 * SR)
        x = _fft_filter(rng.standard_normal(n), 5000, 12000) * env_exp(n, 0.01, 0.15)
    elif kind == "whoosh":
        n = int(1.2 * SR); t = np.arange(n) / SR
        x = _fft_filter(rng.standard_normal(n), 300, 3000) * np.sin(np.pi * t / t[-1]) ** 2
    elif kind == "pop":
        n = int(0.15 * SR); t = np.arange(n) / SR
        f = 400 + 500 * np.exp(-t / 0.01)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.0005, 0.03)
    elif kind == "paper":
        n = int(0.35 * SR)
        x = _fft_filter(rng.standard_normal(n), 1500, 8000) * env_exp(n, 0.02, 0.08) * (0.6 + 0.4 * rng.random(n))
    elif kind == "pen":
        n = int(1.0 * SR); t = np.arange(n) / SR
        x = _fft_filter(rng.standard_normal(n), 2500, 9000) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 5 * t))) * np.sin(np.pi * t) ** 0.5 * 0.5
    else:
        raise ValueError(kind)
    x = x / (np.abs(x).max() + 1e-9)
    return np.stack([x, x], 1).astype(np.float32)


def place(track, sample, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= len(track): return
    s = sample[: len(track) - i] * gain
    s = s * np.array([1 - max(0, pan), 1 + min(0, pan)], np.float32)
    track[i:i + len(s)] += s


def reverb(x, secs=1.6, mix_=0.25, seed=5):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    ir = rng.standard_normal((n, 2)).astype(np.float32) * np.exp(-np.arange(n) / (secs * SR / 6))[:, None]
    ir = _fft_filter(ir, None, 6000)
    L = x.shape[0] + n
    N = 1 << (L - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, N, axis=0) * np.fft.rfft(ir, N, axis=0), N, axis=0)[: x.shape[0]]
    y = y / (np.abs(y).max() + 1e-9) * np.abs(x).max()
    return (x * (1 - mix_) + y * mix_).astype(np.float32)


def fade_audio(x, fi=0.8, fo=1.5):
    n = len(x); a = np.ones(n, np.float32)
    k = int(fi * SR); a[:k] = np.linspace(0, 1, k)
    k = int(fo * SR); a[-k:] = np.linspace(1, 0, k)
    return x * a[:, None]


def master(x, target_db=-19.5):
    rms = np.sqrt(np.mean(x ** 2)) + 1e-9
    x = x * (10 ** (target_db / 20) / rms)
    x = np.tanh(x * 1.1) / 1.1          # limiter lembut
    pk = np.abs(x).max()
    if pk > 0.89: x *= 0.89 / pk
    return x.astype(np.float32)


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


# ---------- kartu standar (intro / fadhilah / outro) ----------
def card_intro(canvas, t, no, title, sub, col, accent, a_all=1.0, y=860, total=None):
    total = total or (10 if no <= 10 else 20 if no <= 20 else 40 if no <= 40 else 60 if no <= 60 else 70 if no <= 70 else 95 if no <= 95 else 120 if no <= 120 else 145 if no <= 145 else 170 if no <= 170 else 195 if no <= 195 else 220 if no <= 220 else 245 if no <= 245 else 270 if no <= 270 else 295 if no <= 295 else 320 if no <= 320 else 345 if no <= 345 else 370 if no <= 370 else 395)
    a = window(t, 0.2, 3.2, 0.6, 0.6) * a_all
    if a <= 0: return
    paste(canvas, text_img(f"DZIKIR HARIAN  ·  {no:02d}/{total}", "sans", 30, accent, weight=600, track=6), W / 2, y - 150, a)
    paste(canvas, text_img(title, "serif", 84, col, max_w=900, weight=600, gap=1.05), W / 2, y, a, 0.96 + 0.04 * ease_out(lin(t, 0.2, 1.4)))
    paste(canvas, text_img(sub, "sans", 34, col, max_w=860, weight=400), W / 2, y + 140, a * 0.85)


def card_text(canvas, t, t0, t1, quote, source, col, accent, y=900, size=50, label="KEUTAMAAN",
              says="Rasulullah shallallahu ‘alaihi wa sallam bersabda:"):
    a = window(t, t0, t1, 0.7, 0.6)
    if a <= 0: return
    q = text_img(quote, "serif", size, col, max_w=860, gap=1.22, weight=500)
    paste(canvas, text_img(label, "sans", 28, accent, weight=600, track=8), W / 2, y - q.height / 2 - 150, a)
    if says:
        paste(canvas, text_img(says, "serif", 40, accent, max_w=880, weight=600, gap=1.1), W / 2, y - q.height / 2 - 70, a)
    paste(canvas, q, W / 2, y, a, 0.98 + 0.02 * ease_out(lin(t, t0, t0 + 1.5)))
    paste(canvas, text_img(source, "sans", 28, accent, weight=600, track=3), W / 2, y + q.height / 2 + 60, a)


def card_outro(canvas, t, t0, t1, col, accent, line="Simpan · Bagikan · Amalkan", dy=0):
    a = window(t, t0, t1, 0.6, 0.7)
    if a <= 0: return
    paste(canvas, text_img("Jadikan kebiasaan harian", "serif", 64, col, weight=600), W / 2, 830 + dy, a)
    paste(canvas, text_img(line, "sans", 34, accent, weight=600, track=4), W / 2, 930 + dy, a)
    paste(canvas, text_img("Follow " + HANDLE, "sans", 38, col, weight=700), W / 2, 1060 + dy, a)
    paste(canvas, text_img("untuk dzikir harian berikutnya", "sans", 28, col, weight=400), W / 2, 1115 + dy, a * 0.8)


def main(name, frame_fn, audio_fn, caption, cover_t, cover_fn, dur):
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        ts = [float(v) for v in sys.argv[2:]]
        ims = [frame_fn(t).convert("RGB").resize((360, 640)) for t in ts]
        sheet = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims): sheet.paste(im, (360 * i, 0))
        sheet.save("/tmp/claude-0/s/617338305754/scratchpad/prev.jpg", quality=85)
    elif len(sys.argv) > 1 and sys.argv[1] == "cover":
        save_cover(name, frame_fn, cover_t, cover_fn)
    else:
        save_caption(name, caption)
        save_cover(name, frame_fn, cover_t, cover_fn)
        render(name, dur, frame_fn, audio_fn())


def cover_overlay(im, top_col, lines, h=780):
    """Gradasi gelap di atas + baris judul. lines: [(teks,font,size,color,weight,y), ...]"""
    a = np.zeros((h, W, 4), np.uint8); a[..., :3] = top_col
    a[..., 3] = (np.linspace(245, 0, h) ** 1.0)[:, None].astype(np.uint8)
    im.alpha_composite(Image.fromarray(a), (0, 0))
    for txt, fn, sz, col, wt, y in lines:
        paste(im, text_img(txt, fn, sz, col, max_w=900, weight=wt, gap=0.98, track=7 if fn == "sans" and txt.isupper() else 0), W / 2, y)


# ---------- suara bacaan ----------
VOICE_DIR = os.path.join(ROOT, "src", "voice")

@functools.lru_cache(maxsize=32)
def voice(name):
    """Klip suara (wav mono 44.1k) -> array stereo float32, ternormalisasi."""
    with wave.open(os.path.join(VOICE_DIR, name + ".wav")) as w:
        ch, n = w.getnchannels(), w.getnframes()
        x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
    if ch == 2:
        x = x.reshape(-1, 2).mean(1)
    x = x / (np.abs(x).max() + 1e-9)
    return np.stack([x, x], 1)


def voice_len(name):
    if isinstance(name, (int, float)): return float(name)
    return len(voice(name)) / SR


def rlen(ar, k=0.62, base=1.0):
    """Lama tampil satu bacaan (tanpa suara): sesuai jumlah kata Arab."""
    return max(2.4, base + k * len(ar.replace("،", " ").split()))


def with_voice(bed, sfx_track, events, sfx_gain=0.45, voice_gain=1.0, duck=0.45):
    """events: [(t, nama_klip)]. Tanpa suara AI: hanya latar + SFX, ditambah
    ketukan biji tasbih lembut setiap bacaan muncul sebagai penanda hitungan."""
    tick = np.zeros_like(bed)
    for j, (t, name) in enumerate(events):
        place(tick, sfx("bead", 3000 + j), t, 0.22)
    tick = reverb(tick, 0.9, 0.12, seed=11)
    return bed + sfx_track * sfx_gain + tick


def _with_voice_old(bed, sfx_track, events, sfx_gain=0.45, voice_gain=1.0, duck=0.45):
    v = np.zeros_like(bed)
    env = np.zeros(len(bed), np.float32)
    for t, name in events:
        clip = voice(name)
        place(v, clip, t, voice_gain)
        i0, i1 = int(t * SR), min(len(env), int(t * SR) + len(clip))
        env[max(0, i0):i1] = 1
    k = int(0.25 * SR)
    pad = k // 2
    cs = np.cumsum(np.concatenate([[0.0], np.pad(env, (pad, k - 1 - pad))]))
    env = ((cs[k:] - cs[:-k]) / k).astype(np.float32)
    bed = bed * (1 - duck * env)[:, None]
    v = reverb(v, 1.1, 0.14, seed=9)
    rms_v = np.sqrt(np.mean(v[v != 0] ** 2)) if np.any(v) else 1
    rms_b = np.sqrt(np.mean((bed + sfx_track) ** 2)) + 1e-9
    # suara ±8 dB di atas latar
    v = v * (rms_b * 2.5 / (rms_v + 1e-9))
    return bed + sfx_track * sfx_gain + v


def seq(names, t0, gap, lead=0.0):
    """Urutan klip berurutan. -> [(mulai, selesai_suara, nama)], waktu akhir."""
    out, t = [], t0
    for n in names:
        L = voice_len(n)
        out.append((t, t + L, n)); t += L + gap
    return out, t


def phrase_block(canvas, ar, la, me, y, a, col, accent, ar_font="amiri", ar_size=70, shadow=0, max_w=960):
    """Teks Arab + latin + arti, berpusat di y (tengah blok Arab)."""
    if a <= 0: return
    im = text_img(ar, ar_font, ar_size, col, max_w=max_w, gap=1.45, shadow=shadow)
    paste(canvas, im, W / 2, y, a)
    y2 = y + im.height / 2 + 34
    li = text_img(la, "serif", 38, accent, max_w=940, weight=700, shadow=shadow)
    paste(canvas, li, W / 2, y2 + li.height / 2 - 10, a)
    y3 = y2 + li.height + 10
    mi = text_img(me, "sans", 30, col, max_w=900, weight=400, shadow=shadow)
    paste(canvas, mi, W / 2, y3 + mi.height / 2 - 10, a * 0.88)


def dark_panel(canvas, a, box=(60, 100, W - 60, 960), col=(0, 0, 0), alpha=225, r=36):
    """Panel gelap membulat untuk kartu dalil."""
    if a <= 0: return
    pnl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(pnl).rounded_rectangle(box, r, fill=tuple(col) + (int(alpha * a),))
    canvas.alpha_composite(pnl)


def counter_dots(canvas, i, n, y, col, x0=None, gap=40, r=8):
    d = ImageDraw.Draw(canvas)
    x0 = W / 2 - (n - 1) * gap / 2 if x0 is None else x0
    for j in range(n):
        x = x0 + j * gap
        d.ellipse((x - r, y - r, x + r, y + r), fill=col if j <= i else None, outline=col, width=2)


def show_seq(canvas, t, SEQ, PH, y, col, accent, t_end, ar_size=70, shadow=0, ar_font="amiri", pre=0.3):
    """Tampilkan PH[i] selama klip SEQ[i] (hingga klip berikutnya)."""
    for i, (s, e, _) in enumerate(SEQ):
        nxt = SEQ[i + 1][0] if i + 1 < len(SEQ) else t_end
        a = window(t, s - pre, nxt, 0.4, 0.4)
        if a > 0:
            p = PH[i]
            phrase_block(canvas, p[0], p[1], p[2], y, a, col, accent, ar_font=ar_font,
                         ar_size=p[3] if len(p) > 3 else ar_size, shadow=shadow)
