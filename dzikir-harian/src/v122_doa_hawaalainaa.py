"""122 · Doa ketika hujan terlalu deras "Allaahumma hawaalainaa wa laa 'alainaa…" (HR. Bukhari 1013, Muslim 897). Gaya: miniatur tilt-shift — lembah mungil dengan desa, bukit, sungai & hutan; awan hujan bergeser dari desa ke bukit dan lembah."""
from common import *

NAME = "122_doa_hujan_hawaalainaa_wa_laa_alainaa"
INK = (34, 44, 56); ACC = (34, 110, 150)
PH = [("اللَّهُمَّ حَوَالَيْنَا وَلَا عَلَيْنَا", "Allaahumma hawaalainaa wa laa ‘alainaa", "Ya Allah, (turunkan hujan) di sekitar kami, bukan di atas kami", 92),
      ("اللَّهُمَّ عَلَى الْآكَامِ وَالظِّرَابِ", "Allaahumma ‘alal aakaami wazh zhiraab", "Ya Allah, di atas bukit-bukit dan dataran tinggi", 92),
      ("وَبُطُونِ الْأَوْدِيَةِ وَمَنَابِتِ الشَّجَرِ", "wa buthuunil audiyati wa manaabitisy syajar", "di perut lembah dan tempat tumbuhnya pepohonan", 88)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.0) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
VIL = (540, 1450)
TARGETS = [(540, 1050), (240, 1020), (850, 1180)]   # frasa: di sekitar, bukit, lembah & pohon


def lay():
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return L, ImageDraw.Draw(L)


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(122)
    c = vgrad(W, H, [(0, (190, 216, 236)), (0.45, (226, 238, 240)), (0.5, (150, 196, 120)), (1, (120, 176, 96))])
    d = ImageDraw.Draw(c)
    # bukit-bukit (aakaam) kiri
    for k, (x, y, r, col) in enumerate(((140, 1040, 300, (110, 160, 100)), (330, 1010, 240, (96, 148, 92)), (60, 1100, 220, (124, 172, 108)))):
        d.ellipse((x - r, y - r * 0.55, x + r, y + r * 0.55), fill=col)
    # dataran tinggi (zhiraab) — tebing datar
    d.polygon([(380, 1000), (470, 930), (640, 930), (700, 1000)], fill=(170, 150, 110))
    d.rectangle((380, 1000, 700, 1040), fill=(150, 128, 94))
    # lembah & sungai kanan
    d.polygon([(700, 1100), (1080, 1020), (1080, 1300), (700, 1250)], fill=(104, 156, 92))
    pts = [(1080, 1080)] + [(1080 - k * 40, 1110 + 30 * math.sin(k * 0.6) + k * 14) for k in range(1, 22)]
    d.line(pts, fill=(110, 170, 210), width=34, joint="curve")
    # hutan (manaabitisy syajar)
    for k in range(40):
        x = rng.uniform(720, 1060); y = rng.uniform(1130, 1330)
        r = rng.uniform(18, 30)
        d.rectangle((x - 3, y, x + 3, y + r * 0.9), fill=(90, 70, 50))
        d.ellipse((x - r, y - r * 1.4, x + r, y + r * 0.4), fill=mix((60, 130, 70), (90, 160, 80), rng.random()))
    # desa
    hs = []
    for k in range(9):
        x = 300 + (k % 5) * 110 + (k // 5) * 55; y = 1400 + (k // 5) * 110
        hs.append((x, y))
    for x, y in sorted(hs, key=lambda p: p[1]):
        roof = [(214, 96, 70), (230, 150, 70), (90, 120, 170)][int(x) % 3]
        d.rectangle((x - 40, y - 36, x + 40, y + 30), fill=(244, 236, 220))
        d.polygon([(x - 52, y - 34), (x, y - 80), (x + 52, y - 34)], fill=roof)
        d.rectangle((x - 10, y - 2, x + 10, y + 30), fill=(120, 84, 60))
        d.rectangle((x + 18, y - 22, x + 32, y - 8), fill=(150, 200, 230))
    # masjid kecil
    d.rectangle((720, 1440, 820, 1520), fill=(250, 246, 236)); d.ellipse((730, 1390, 810, 1470), fill=(70, 150, 140))
    d.rectangle((830, 1360, 846, 1520), fill=(250, 246, 236)); d.polygon([(826, 1360), (838, 1330), (850, 1360)], fill=(70, 150, 140))
    # jalan
    d.line([(540, 1920), (560, 1640), (520, 1560), (560, 1500)], fill=(214, 196, 160), width=40, joint="curve")
    for k in range(30):
        x = rng.uniform(40, 1040); y = rng.uniform(1600, 1900)
        d.ellipse((x - 26, y - 20, x + 26, y + 20), fill=mix((70, 140, 70), (110, 170, 90), rng.random()))
    arr = np.asarray(c).astype(np.float32)
    # warna miniatur: jenuh sedikit
    g = arr[..., :3].mean(2, keepdims=True); arr[..., :3] = np.clip(g + (arr[..., :3] - g) * 1.25, 0, 255)
    sharp = Image.fromarray(arr.astype(np.uint8))
    blur = sharp.filter(ImageFilter.GaussianBlur(9))
    yy = np.arange(H)[:, None].astype(np.float32)
    m = np.clip((np.abs(yy - 1300) - 230) / 260, 0, 1); m[yy[:, 0] < 900] = 1
    m = np.repeat(m, W, 1)
    out = np.asarray(sharp).astype(np.float32) * (1 - m[..., None]) + np.asarray(blur).astype(np.float32) * m[..., None]
    _c["bg"] = Image.fromarray(out.astype(np.uint8))
    _c["drops"] = rng.random((240, 3))
    return _c


def cloud_pos(t):
    if FLAGS["cover"]: return TARGETS[2], 1.0
    p = [VIL[0], 1240]
    for i, (s, e, _) in enumerate(SEQ):
        k = ease(lin(t, s, e + 1.0))
        tg = TARGETS[i % 3]
        if i == 3: tg = TARGETS[0]
        p = [p[0] + (tg[0] - p[0]) * k, p[1] + (tg[1] - 180 - p[1]) * k]
    rain = window(t, 6, T_MSG[1], 1.5, 2.0)
    return p, rain


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    (cx, cy), rain = cloud_pos(t)
    # bayangan awan & basah di bawah awan
    L, d = lay()
    shade = 70 * rain
    d.ellipse((cx - 260, cy + 180, cx + 260, cy + 360), fill=(30, 40, 60, int(shade)))
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(40)))
    # cahaya matahari di desa ketika awan menjauh
    sun = clamp((abs(cx - VIL[0]) + abs(cy - 1240) * 0.8 - 120) / 260)
    if sun > 0:
        g = radial_glow(420, (255, 236, 170, int(110 * sun)), 1.6); paste(c, g, VIL[0], VIL[1] - 20)
    L, d = lay()
    if rain > 0:
        for (x0, y0, s) in A["drops"][: int(240 * rain)]:
            x = cx - 220 + x0 * 440; y = cy + 40 + ((y0 * 340 + t * (700 + 300 * s)) % 340)
            d.line([(x, y), (x - 4, y + 22)], fill=(220, 232, 246, 170), width=2)
    # awan kapas mungil
    for j, (ox, oy, r) in enumerate(((-150, 30, 90), (-60, -20, 120), (60, -10, 130), (160, 30, 95), (0, 50, 110))):
        col = mix((250, 250, 252), (150, 160, 176), rain * 0.7)
        d.ellipse((cx + ox - r, cy + oy - r * 0.75, cx + ox + r, cy + oy + r * 0.75), fill=col + (245,))
    c.alpha_composite(L)
    card_intro(c, t, 122, "Doa Saat Hujan Deras", "Hawaalainaa wa laa ‘alainaa", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Ketika hujan terlalu lebat,", "serif", 62, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("mintalah agar hujan dialihkan…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 640, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Hujan tetap turun sebagai rahmat,", "serif", 62, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("tanpa menjadi bencana", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (244, 248, 250), 248)
    card_text(c, t, *T_FAD, "Hujan turun terus selama sepekan hingga seorang laki-laki berkata: “Rumah-rumah roboh dan jalan-jalan terputus, berdoalah kepada Allah agar menahannya.” Rasulullah tersenyum lalu berdoa: “Allaahumma hawaalainaa wa laa ‘alainaa…” Maka awan pun tersibak dari kota Madinah.",
              "HR. BUKHARI NO. 1013 · MUSLIM NO. 897", INK, ACC, y=920, size=44, label="DALIL", says="Anas bin Malik radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    xs = np.array([cloud_pos(tt)[0][0] for tt in np.arange(0, DUR, 0.1)])
    cxs = np.interp(u, np.arange(len(xs)) * 0.1, xs)
    rainv = np.array([cloud_pos(tt)[1] for tt in np.arange(0, DUR, 0.1)]); rainv = np.interp(u, np.arange(len(rainv)) * 0.1, rainv)
    near = 1 - np.clip(np.abs(cxs - 540) / 500, 0, 0.75)
    rn = noise_bed(DUR, 1200, 8000, seed=1221, lfo=0.1, depth=0.25)
    pan = (cxs - 540) / 540
    x = rn * (0.032 * rainv * near)[:, None] * np.stack([1 - np.clip(pan, 0, 1) * 0.6, 1 + np.clip(pan, -1, 0) * 0.6], 1)
    birds = np.zeros(m)
    rng = np.random.default_rng(1222)
    for k in range(40):
        st = rng.uniform(30, DUR - 8); a = int(st * SR); n = int(0.12 * SR)
        if a + n >= m: continue
        uu = np.arange(n) / SR; f = 3200 + 900 * np.sin(2 * np.pi * 18 * uu)
        birds[a:a + n] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * uu / uu[-1]) * 0.006
    birds *= np.clip((u - 28) / 10, 0, 1)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.4), (164.8, 0.3), (196, 0.25), (261.6, 0.1))) * 0.012 * np.clip(u / 5, 0, 1)
    x = x + np.stack([pad + birds, pad * 0.95 + birds * 0.8], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("whoosh", 1223 + i), st + 0.2, 0.06)
        place(s, sfx("drop", 1230 + i), st + 0.1, 0.1)
    place(s, sfx("sparkle", 1240), SEQ[-1][1] + 1.0, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Saat Hujan Terlalu Deras ☔🏡
Seri Dzikir Harian #122

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Anas bin Malik radhiyallahu 'anhu menceritakan, setelah hujan turun selama sepekan, seorang laki-laki berkata, "Wahai Rasulullah, rumah-rumah roboh dan jalan-jalan terputus, berdoalah kepada Allah agar menahannya." Rasulullah shallallahu 'alaihi wa sallam tersenyum, lalu berdoa dengan doa ini. Maka awan pun tersibak dari atas Madinah. (HR. Bukhari no. 1013, Muslim no. 897)

Kita tidak meminta hujan dihentikan, tetapi dialihkan ke tempat yang membutuhkannya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doahujan #hujanderas #banjir #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, (236, 244, 248), [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 122", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Hujan Deras", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("Di sekitar kami, bukan di atas kami", "serif", 64, ACC, weight=600), W / 2, 455)
    paste(im, text_img("اللَّهُمَّ حَوَالَيْنَا وَلَا عَلَيْنَا", "amiri", 80, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
