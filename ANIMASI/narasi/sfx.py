"""Efek suara lembut yang sesuai dengan isi setiap episode.

Aturan (lihat CLAUDE.md):
- Hanya bunyi pendek yang sesuai adegan: langkah, derap kuda, air, jangkrik, halaman kitab, denting lembut, dll.
- TANPA musik latar, pad, dengung (drone), dentuman rendah, atau angin/desis yang terus-menerus.
- Semua bunyi di bawah 150 Hz dibuang; tidak ada nada yang bertahan lebih dari ~1 detik.
- Pelan: puncak jendela 50 ms sekitar SFX_PUNCAK_DB (−30 dBFS) sebelum dicampur; narasi sekitar −19 dBFS RMS,
  dan efek diredam lagi ketika narasi berbunyi (lihat inti.campur).
"""
import os, json
import numpy as np

SR = 48000   # sama dengan inti.SR
SFX_PUNCAK_DB = float(os.environ.get("SFX_PUNCAK_DB", "-30"))
HERE = os.path.dirname(os.path.abspath(__file__))


class Lapis:
    def __init__(self, total, seed=1):
        self.n = int(total * SR); self.buf = np.zeros(self.n); self.rng = np.random.default_rng(seed)

    # --- alat dasar
    def seg(self, d): return np.arange(int(d * SR)) / SR

    def filt(self, x, lo=None, hi=None):
        X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
        if hi: g *= 1 / np.sqrt(1 + (f / hi) ** 4)
        if lo: g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** 4)
        return np.fft.irfft(X * g, len(x))

    def noise(self, d, lo=None, hi=None):
        x = self.filt(self.rng.standard_normal(int(d * SR) + 64), lo, hi)[:int(d * SR)]
        return x / (np.abs(x).max() + 1e-9)

    def add(self, sig, t0, g=1.0):
        i0 = int(t0 * SR)
        if i0 < 0 or i0 >= self.n: return
        e = min(self.n, i0 + len(sig)); self.buf[i0:e] += g * sig[:e - i0]

    # --- bunyi
    def ting(self, t0, g=0.5, f=1760):
        lt = self.seg(0.9)
        self.add((np.sin(2 * np.pi * f * lt) + 0.35 * np.sin(2 * np.pi * f * 2.01 * lt)) * np.exp(-lt / 0.18) * np.clip(lt / 0.004, 0, 1), t0, g)

    def whoosh(self, t0, d=0.6, g=0.5, lo=500, hi=5000):
        lt = self.seg(d); self.add(self.noise(d, lo, hi) * np.sin(np.pi * lt / d) ** 2, t0, g)

    def step(self, t0, g=0.5):
        lt = self.seg(0.12); self.add(self.noise(0.12, 250, 2200) * np.exp(-lt / 0.022), t0, g)

    def hoof(self, t0, g=0.5):
        lt = self.seg(0.09); self.add((0.7 * np.sin(2 * np.pi * 320 * lt) + self.noise(0.09, 300, 2500)) * np.exp(-lt / 0.016), t0, g)

    def gallop(self, t0, t1, g=0.5, rate=2.2):
        t = t0
        while t < t1:
            for o, k in ((0, 1.0), (0.08, 0.7), (0.16, 0.8), (0.23, 0.6)): self.hoof(t + o, g * k)
            t += 1 / rate

    def camel_bell(self, t0, g=0.35):
        lt = self.seg(0.5); k = self.rng.uniform(0.9, 1.15)          # nada berbeda tiap bunyi, cepat hilang
        s = sum(a * np.sin(2 * np.pi * f * k * lt) for f, a in ((980, 1), (1530, 0.5), (2310, 0.3))) * np.exp(-lt / 0.09)
        self.add(s * np.clip(lt / 0.003, 0, 1), t0, g)

    def page(self, t0, g=0.5):
        lt = self.seg(0.35); self.add(self.noise(0.35, 1500, 7000) * np.exp(-((lt - 0.12) / 0.07) ** 2), t0, g)

    def water(self, t0, d=1.0, g=0.4):
        for k in range(int(d * 9)):
            tt = t0 + self.rng.uniform(0, d); lt = self.seg(0.06); f = self.rng.uniform(700, 1500)
            self.add(np.sin(2 * np.pi * (f + 900 * lt / 0.06) * lt) * np.exp(-lt / 0.018), tt, g * self.rng.uniform(0.4, 1))

    def drip(self, t0, g=0.5):
        lt = self.seg(0.15); self.add(np.sin(2 * np.pi * (1100 + 1400 * lt / 0.15) * lt) * np.exp(-lt / 0.03), t0, g)

    def crickets(self, t0, d=2.0, g=0.18):
        t = t0
        while t < t0 + d:
            lt = self.seg(0.05)
            for j in range(3): self.add(np.sin(2 * np.pi * 4300 * lt) * np.sin(np.pi * lt / 0.05), t + j * 0.06, g)
            t += self.rng.uniform(0.6, 1.1)

    def birds(self, t0, d=2.0, g=0.2):
        t = t0
        while t < t0 + d:
            lt = self.seg(0.12); f = self.rng.uniform(2500, 3600)
            self.add(np.sin(2 * np.pi * (f + 900 * np.sin(np.pi * lt / 0.12)) * lt) * np.sin(np.pi * lt / 0.12), t, g)
            t += self.rng.uniform(0.5, 1.2)

    def crowd(self, t0, d=2.0, g=0.18):
        """Gumam pasar: semburan suara lembut (bukan desis terus-menerus)."""
        for k in range(int(d * 4)):
            tt = t0 + self.rng.uniform(0, d); dd = self.rng.uniform(0.2, 0.45); lt = self.seg(dd)
            self.add(self.noise(dd, 300, 1800) * np.sin(np.pi * lt / dd) ** 2, tt, g * self.rng.uniform(0.4, 1))

    def coins(self, t0, g=0.3):
        for i in range(3):
            lt = self.seg(0.18); f = self.rng.uniform(2800, 4200)
            self.add(np.sin(2 * np.pi * f * lt) * np.exp(-lt / 0.04), t0 + i * 0.11, g)

    def clink(self, t0, g=0.3):
        """Denting logam halus (pedang/timbangan) — tanpa benturan keras."""
        lt = self.seg(0.5)
        self.add((np.sin(2 * np.pi * 2600 * lt) + 0.5 * np.sin(2 * np.pi * 3900 * lt)) * np.exp(-lt / 0.09), t0, g)

    def drum(self, t0, g=0.35):
        lt = self.seg(0.25); self.add((np.sin(2 * np.pi * (190 + 90 * np.exp(-lt / 0.02)) * lt) + 0.3 * self.noise(0.25, 300, 1500)) * np.exp(-lt / 0.06), t0, g)

    def arrow(self, t0, g=0.35):
        self.whoosh(t0, 0.35, g, 1800, 8000)

    def flag(self, t0, d=1.5, g=0.25):
        for k in range(int(d * 5)):
            lt = self.seg(0.15); self.add(self.noise(0.15, 600, 3000) * np.sin(np.pi * lt / 0.15), t0 + k * 0.2 + self.rng.uniform(0, 0.05), g * self.rng.uniform(0.5, 1))

    def door(self, t0, g=0.3):
        lt = self.seg(0.7); f = 420 + 160 * np.sin(np.pi * lt / 0.7)
        self.add(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * lt / 0.7) * (0.6 + 0.4 * self.noise(0.7, 200, 900)), t0, g)

    def shovel(self, t0, g=0.35):
        lt = self.seg(0.3); self.add(self.noise(0.3, 400, 3500) * np.exp(-lt / 0.07), t0, g)

    # --- keluaran
    def hasil(self):
        x = self.filt(self.buf, 150, 9000)[: self.n]              # buang < 150 Hz: tidak ada dengung/dentuman rendah
        w = int(0.05 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same"))
        pk = e.max()
        if pk < 1e-9: return x
        return x * (10 ** (SFX_PUNCAK_DB / 20) / pk)


# ---------------------------------------------------------------- per jenis adegan (seri kisah sahabat)
def adegan(L, tpl, prm, t0, d):
    if tpl == "ride": L.gallop(t0 + 0.3, t0 + d - 0.3, 0.5)
    elif tpl in ("walk",):
        for k in np.arange(t0 + 0.2, t0 + d - 0.3, 0.55): L.step(k, 0.45)
        L.birds(t0 + 1.5, 2.0, 0.12)
    elif tpl == "run":
        for k in np.arange(t0 + 0.2, t0 + d - 0.3, 0.32): L.step(k, 0.55)
    elif tpl == "caravan":
        for k in np.arange(t0 + 0.2, t0 + d - 0.3, 0.6): L.step(k, 0.35)
        for k in (0.6, 2.6, 4.6): L.camel_bell(t0 + k, 0.3)
    elif tpl == "armies":
        for k in np.arange(t0 + 0.4, t0 + d - 0.4, 0.75): L.drum(k, 0.4)
        L.flag(t0 + 1, 2, 0.2)
    elif tpl == "swords":
        for k in (1.0, 2.6, 4.2): L.clink(t0 + k, 0.3)
    elif tpl == "shield":
        for k in (0.8, 2.4, 4.0): L.arrow(t0 + k, 0.35)
    elif tpl == "trench":
        for k in np.arange(t0 + 0.4, t0 + d - 0.4, 0.9): L.shovel(k, 0.4)
    elif tpl == "storm": L.whoosh(t0 + 0.5, 2.0, 0.5, 400, 3000); L.whoosh(t0 + 3.5, 2.0, 0.4, 400, 3000)
    elif tpl == "hill": L.whoosh(t0 + 0.6, 1.2, 0.3, 600, 4000); L.birds(t0 + 2.5, 2.5, 0.12)
    elif tpl == "cave":
        for k in (1.0, 2.7, 4.3, 5.8): L.drip(t0 + k, 0.4)
    elif tpl == "well": L.water(t0 + 0.8, 2.0, 0.35); L.drip(t0 + 4, 0.35)
    elif tpl == "sea": L.water(t0 + 0.4, 2.5, 0.3); L.whoosh(t0 + 3.2, 1.6, 0.3, 300, 1800)
    elif tpl == "tree": L.birds(t0 + 0.5, d - 1.5, 0.18)
    elif tpl in ("market", "city"):
        L.crowd(t0 + 0.4, 3.0, 0.16)
        if tpl == "market": L.coins(t0 + 3.8, 0.25)
        else: L.birds(t0 + 3.6, 2.0, 0.12)
    elif tpl == "give":
        for k in (1.2, 2.6, 4.0): L.coins(t0 + k, 0.28)
    elif tpl == "banner": L.flag(t0 + 0.5, 3.0, 0.3)
    elif tpl == "fortress":
        if prm.get("open"): L.door(t0 + 1.5, 0.35)
        else: L.flag(t0 + 1, 2, 0.2)
    elif tpl == "night": L.crickets(t0 + 0.4, d - 1.0, 0.16)
    elif tpl == "sunrock": L.whoosh(t0 + 0.8, 1.6, 0.25, 800, 4000)
    elif tpl == "scroll": L.page(t0 + 0.8, 0.5); L.page(t0 + 3.5, 0.4)
    elif tpl == "kaaba": L.crowd(t0 + 0.6, 3.0, 0.12)
    elif tpl == "embrace": L.ting(t0 + 1.0, 0.25, 1320)
    elif tpl == "plague": L.whoosh(t0 + 1.0, 1.8, 0.2, 500, 2500)
    elif tpl == "quote": L.ting(t0 + 0.8, 0.25, 1320)
    # prayer, adzan: dibiarkan hening (hormat)


def sfx_seri(n, total):
    import sys
    sys.path.insert(0, os.path.join(HERE, "..", "seri"))
    from episodes import EPISODES
    from jalankan import T_HOOK, S0, T_SC, QS, LS, ES
    ep = next(e for e in EPISODES if e["no"] == n)
    L = Lapis(total, seed=n)
    L.whoosh(T_HOOK - 0.45, 0.55, 0.35)           # peralihan pembuka -> judul
    L.ting(T_HOOK + 0.3, 0.4)                       # judul
    for i, (tpl, prm, _) in enumerate(ep["scenes"]):
        t0 = S0 + i * T_SC
        if i: L.whoosh(t0 - 0.3, 0.45, 0.2)
        adegan(L, tpl, prm, t0, T_SC)
    L.ting(QS + 0.3, 0.4, 1320)                     # kutipan
    L.ting(LS + 0.2, 0.25, 1760)                    # pelajaran
    L.ting(ES + 0.3, 0.2, 2093)                     # ajakan mengikuti
    return L.hasil()


# ---------------------------------------------------------------- video 01-08 (bukan seri)
TEMA = {  # (bunyi tiap awal bagian, bunyi suasana ringan)
    1: ("ting_rendah", "jangkrik"),   # Malam pertama di alam barzakh
    2: ("whoosh", None),              # Saat sangkakala ditiup
    3: ("halaman", None),             # Catatan amal
    4: ("denting", None),             # Mizan
    5: ("ting", None),                # Nama-nama malaikat
    6: ("tik", None),                 # Silsilah
    7: ("whoosh", None),              # Titian sirat
    8: ("derap", None),               # Salamah bin al-Akwa'
}

def _awal_bagian(n, lines):
    if lines:
        return [t0 for t0, _, en, _ in lines if en]
    # voice-over asli: awal bagian = isyarat sesudah jeda panjang (> 0.9 s)
    cues = json.load(open(os.path.join(HERE, "waktu_vo_asli.json")))[f"{n:02d}"]
    out = [cues[0][0]]
    for a, b in zip(cues, cues[1:]):
        if b[0] - a[1] > 0.9: out.append(b[0])
    return out

def sfx_lain(n, total, lines=None):
    L = Lapis(total, seed=n); bunyi, suasana = TEMA.get(n, ("ting", None))
    ts = _awal_bagian(n, lines)
    for i, t in enumerate(ts):
        t = max(0.05, t - 0.35)
        if bunyi == "ting": L.ting(t, 0.3, 1760)
        elif bunyi == "ting_rendah": L.ting(t, 0.3, 1175)
        elif bunyi == "tik": L.ting(t, 0.15, 2350)
        elif bunyi == "whoosh": L.whoosh(t, 0.5, 0.3)
        elif bunyi == "halaman": L.page(t, 0.45)
        elif bunyi == "denting": L.clink(t, 0.3)
        elif bunyi == "derap":
            if i % 3 == 0: L.gallop(t, min(total, t + 2.5), 0.4)
            else: L.whoosh(t, 0.5, 0.2)
    if suasana == "jangkrik":
        for t in np.arange(1.0, total - 3, 9.0): L.crickets(t, 3.0, 0.12)
    return L.hasil()
