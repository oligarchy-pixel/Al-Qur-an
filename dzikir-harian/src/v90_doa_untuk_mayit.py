"""90 · Doa untuk jenazah (HR. Muslim no. 963). Gaya: chiaroscuro — lampu minyak di ruang gelap, cahaya hangat melebar tiap doa."""
from common import *

NAME = "90_doa_untuk_jenazah"
INK = (250, 236, 210); ACC = (240, 180, 90)
PH = [("اللَّهُمَّ اغْفِرْ لَهُ وَارْحَمْهُ", "Allaahummaghfir lahu warhamhu", "Ya Allah, ampunilah dia dan rahmatilah dia", 108),
      ("وَعَافِهِ وَاعْفُ عَنْهُ", "wa ‘aafihi wa‘fu ‘anhu", "selamatkanlah dia dan maafkanlah dia", 116)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.9) for p in PH] * 3, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LX, LY = 540, 1290  # nyala api
_yy, _xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32) * 4
_dist = np.sqrt((_xx - LX) ** 2 + ((_yy - LY) * 1.1) ** 2)


_c = {}
def assets():
    if _c: return _c
    # ruangan: dinding bata plester, meja kayu, mushaf tertutup, tasbih — dalam terang penuh, nanti digelapkan per piksel
    im = Image.new("RGBA", (W, H), (150, 120, 90, 255)); d = ImageDraw.Draw(im)
    n = value_noise(W, H, 40, 3, 901)
    wall = np.array((170, 136, 100), np.float32)[None, None] * (0.85 + 0.25 * n[..., None])
    im = Image.fromarray(wall.clip(0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
    # relung jendela lengkung
    d.rounded_rectangle((300, 560, 780, 1180), 240, fill=(60, 52, 70))
    d.rectangle((300, 800, 780, 1180), fill=(60, 52, 70))
    for x in (420, 540, 660): d.line([(x, 600), (x, 1180)], fill=(110, 90, 70), width=10)
    d.line([(300, 880), (780, 880)], fill=(110, 90, 70), width=10)
    # bulan sabit di luar jendela
    d.ellipse((600, 640, 680, 720), fill=(230, 226, 200)); d.ellipse((622, 630, 702, 710), fill=(60, 52, 70))
    # meja
    d.rectangle((0, 1380, W, H), fill=(110, 70, 44))
    for y in range(1400, H, 26): d.line([(0, y), (W, y + 6)], fill=(96, 60, 38), width=3)
    # mushaf tertutup di atas rehal
    d.polygon([(660, 1470), (930, 1470), (890, 1410), (700, 1410)], fill=(80, 30, 30))
    d.polygon([(680, 1410), (910, 1410), (900, 1398), (690, 1398)], fill=(230, 220, 190))
    d.line([(795, 1410), (795, 1470)], fill=(200, 160, 80), width=4)
    # tasbih
    for i in range(33):
        a = i / 33 * 2 * math.pi
        x, y = 790 + 90 * math.cos(a), 1590 + 34 * math.sin(a)
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(120, 60, 40))
    _c["room"] = np.asarray(im.convert("RGB")).astype(np.float32)
    # lampu minyak tembaga
    lm = Image.new("RGBA", (320, 200), (0, 0, 0, 0)); dl = ImageDraw.Draw(lm)
    dl.ellipse((20, 80, 300, 180), fill=(180, 110, 50)); dl.ellipse((40, 70, 280, 130), fill=(210, 140, 70))
    dl.polygon([(240, 100), (318, 74), (318, 92), (250, 128)], fill=(190, 120, 60))
    dl.arc((-20, 70, 80, 160), 90, 270, fill=(170, 100, 40), width=12)
    dl.ellipse((120, 160, 200, 200), fill=(150, 90, 40))
    _c["lamp"] = lm
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    k = 1.0 if cov else sum(ease(lin(t, s, e + 0.5)) for s, e, _ in SEQ) / 6
    flick = 1 + 0.04 * math.sin(t * 11) + 0.03 * math.sin(t * 17.3 + 1)
    R = (260 + 700 * k) * flick
    light = np.exp(-(_dist / R) ** 2) * 1.15 + 0.04
    L = np.asarray(Image.fromarray((np.clip(light, 0, 1.3) / 1.3 * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255 * 1.3
    warm = np.array((1.0, 0.82, 0.6), np.float32)
    img = A["room"] * L[..., None] * warm[None, None]
    c = Image.fromarray(img.clip(0, 255).astype(np.uint8)).convert("RGBA")
    # lampu & api
    lamp = A["lamp"]
    c.alpha_composite(lamp, (LX - 308, LY - 43))
    paste(c, radial_glow(int(240 * flick), (255, 190, 90, 120), 1.5), LX, LY, 1)
    d = ImageDraw.Draw(c, "RGBA")
    fh = 70 * flick; sway = 6 * math.sin(t * 5)
    d.polygon([(LX - 18, LY + 40), (LX + 18, LY + 40), (LX + sway, LY + 40 - fh)], fill=(255, 200, 90, 255))
    d.polygon([(LX - 9, LY + 40), (LX + 9, LY + 40), (LX + sway * 0.5, LY + 40 - fh * 0.6)], fill=(255, 250, 220, 255))
    # asap tipis naik
    for j in range(6):
        ph = (t * 0.2 + j / 6) % 1
        x = LX + sway + 30 * math.sin(ph * 6 + t) * ph; y = LY - 40 - ph * 400
        paste(c, radial_glow(int(20 + 40 * ph), (220, 200, 180, int(40 * (1 - ph))), 1.0), x, y, 1)
    card_intro(c, t, 90, "Doa untuk Jenazah", "Untuk saudara yang telah wafat", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Hadiah terbaik untuk yang telah tiada:", "serif", 56, INK, weight=600, shadow=1), W / 2, 280, a)
        paste(c, text_img("doa yang tulus", "hand", 64, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= SEQ[i][0] for i in (0, 2, 4)), 3, 650, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Doa kita menjadi cahaya", "serif", 68, INK, weight=600, shadow=1), W / 2, 300, a)
            paste(c, text_img("bagi mereka, insya Allah", "serif", 68, ACC, weight=700, shadow=1), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (24, 16, 12), 244)
    card_text(c, t, *T_FAD, "‘Auf bin Malik radhiyallahu ‘anhu mendengar beliau menshalatkan jenazah dan berdoa: “Allaahummaghfir lahu warhamhu wa ‘aafihi wa‘fu ‘anhu...”",
              "HR. MUSLIM NO. 963", INK, ACC, y=880, size=48, label="DALIL", says="Doa Rasulullah dalam shalat jenazah:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    # derak api halus
    x = noise_bed(DUR, 800, 5000, seed=901, lfo=3.0, depth=0.8) * 0.006
    rng = np.random.default_rng(902)
    crack = np.zeros(m, np.float32)
    for tt in rng.uniform(0, DUR, int(DUR * 3)):
        i = int(tt * SR); n = 200
        if i + n < m: crack[i:i + n] += rng.normal(0, 1, n) * np.exp(-np.arange(n) / 40) * 0.02
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.5), (146.8, 0.35), (196, 0.2), (233.1, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad + crack, pad * 0.97 + crack * 0.8], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("sparkle", 903 + i), e + 0.3, 0.06)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa untuk Jenazah — Allaahummaghfir Lahu Warhamhu 🪔
Seri Dzikir Harian #90

{PH[0][0]} {PH[1][0]}

{PH[0][1]} {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Dalil
Dari 'Auf bin Malik radhiyallahu 'anhu, ia mendengar Rasulullah shallallahu 'alaihi wa sallam menshalatkan jenazah dan berdoa dengan doa ini. (HR. Muslim no. 963)

Catatan: untuk jenazah perempuan dibaca "lahaa, warhamhaa, wa ‘aafihaa, wa‘fu ‘anhaa". Doakan orang tua dan saudara kita yang telah wafat 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doauntukjenazah #doamayit #allahummaghfirlahu #shalatjenazah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 90", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa untuk", "serif", 124, INK, weight=600, shadow=1), W / 2, 335)
    paste(im, text_img("Jenazah", "serif", 124, INK, weight=600, shadow=1), W / 2, 460)
    paste(im, text_img("allaahummaghfir lahu warhamhu", "hand", 54, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
