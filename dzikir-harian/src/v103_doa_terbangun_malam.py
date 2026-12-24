"""103 · Dzikir ketika terbangun di malam hari (HR. Bukhari 1154). Gaya: flat duotone — siluet kota malam, jendela menyala satu per satu."""
from common import *

NAME = "103_dzikir_terbangun_di_malam_hari"
NAVY = (18, 26, 58); NAVY2 = (30, 42, 86); AMB = (255, 186, 82); INK = (246, 238, 222); ACC = (255, 186, 82)
PH = [("لَا إِلَهَ إِلَّا اللهُ وَحْدَهُ لَا شَرِيكَ لَهُ", "Laa ilaaha illallaahu wahdahu laa syariika lah", "Tiada sesembahan yang benar selain Allah semata, tiada sekutu bagi-Nya", 72),
      ("لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ", "lahul mulku wa lahul hamdu wa huwa ‘alaa kulli syai-in qadiir", "milik-Nya kerajaan dan pujian, dan Dia Mahakuasa atas segala sesuatu", 60),
      ("الْحَمْدُ لِلَّهِ وَسُبْحَانَ اللهِ وَلَا إِلَهَ إِلَّا اللهُ", "Alhamdulillaah, wa subhaanallaah, wa laa ilaaha illallaah", "Segala puji bagi Allah, Mahasuci Allah, tiada sesembahan yang benar selain Allah", 66),
      ("وَاللهُ أَكْبَرُ وَلَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللهِ", "wallaahu akbar, wa laa hawla wa laa quwwata illaa billaah", "Allah Mahabesar, tiada daya dan kekuatan kecuali dengan (pertolongan) Allah", 66),
      ("اللَّهُمَّ اغْفِرْ لِي", "Allaahummaghfir lii", "Ya Allah, ampunilah aku — lalu berdoalah", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
GROUND = 1720

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(1031)
    bld, wins = [], []
    x = -20
    while x < W:
        w = int(rng.uniform(110, 190)); h = int(rng.uniform(280, 720))
        bld.append((x, GROUND - h, x + w, GROUND))
        for yy in range(GROUND - h + 40, GROUND - 40, 56):
            for xx in range(x + 18, x + w - 30, 38):
                if rng.random() < 0.55:
                    wins.append((xx, yy, rng.random()))
        x += w + int(rng.uniform(4, 18))
    wins.sort(key=lambda p: p[2])
    _c["bld"], _c["wins"] = bld, wins
    sky = vgrad(W, H, [(0, (10, 14, 36)), (0.5, NAVY), (0.85, NAVY2), (1, NAVY2)])
    d = ImageDraw.Draw(sky)
    for _ in range(160):
        sx, sy, r = rng.uniform(0, W), rng.uniform(0, 1200), rng.uniform(0.8, 2.4)
        d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(220, 220, 240))
    _c["sky"] = sky
    return _c


def lit(t):
    if FLAGS["cover"]: return 0.8
    return sum(ease(lin(t, s, e + 0.5)) for s, e, _ in SEQ) / len(SEQ)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["sky"].copy(); d = ImageDraw.Draw(c, "RGBA")
    # bulan sabit
    mx, my = 820, 880
    paste(c, radial_glow(200, (255, 220, 160, 70), 1.8), mx, my, 1)
    mm = Image.new("L", (200, 200), 0); dm = ImageDraw.Draw(mm)
    dm.ellipse((30, 30, 170, 170), fill=255); dm.ellipse((60, 14, 196, 150), fill=0)
    c.paste(Image.new("RGBA", (200, 200), (255, 230, 180, 255)), (mx - 100, my - 100), mm)
    k = lit(t)
    for b in A["bld"]:
        d.rectangle(b, fill=(12, 16, 38))
    nwin = len(A["wins"])
    for j, (x, y, r) in enumerate(A["wins"]):
        on = clamp((k * nwin - j) / 6)
        col = mix((26, 34, 70), AMB, on)
        d.rectangle((x, y, x + 20, y + 30), fill=col)
        if on > 0.5:
            d.rectangle((x - 3, y - 3, x + 23, y + 33), outline=AMB + (40,), width=3)
    # rumah kecil di depan: jendela pertama yang menyala
    hx = 260
    d.rectangle((hx - 130, GROUND - 180, hx + 130, GROUND), fill=(8, 10, 26))
    d.polygon([(hx - 160, GROUND - 180), (hx, GROUND - 290), (hx + 160, GROUND - 180)], fill=(8, 10, 26))
    on0 = 1.0 if cov else ease(lin(t, SEQ[0][0] - 1.5, SEQ[0][0]))
    if on0 > 0:
        paste(c, radial_glow(130, AMB + (int(120 * on0),), 1.6), hx, GROUND - 100, 1)
    d.rectangle((hx - 50, GROUND - 140, hx + 50, GROUND - 60), fill=mix((26, 34, 70), AMB, on0))
    d.line([(hx, GROUND - 140), (hx, GROUND - 60)], fill=(8, 10, 26), width=6)
    d.rectangle((0, GROUND, W, H), fill=(8, 10, 24))
    # jam dinding digital kecil
    paste(c, text_img("03:12", "mono", 40, AMB, weight=700), 160, 830, 0.8)
    card_intro(c, t, 103, "Terbangun di Malam Hari", "Dzikir yang membuat doa dikabulkan", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Terjaga di tengah malam?", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("jangan langsung tidur lagi…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 360, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 5, 5, 700, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Lalu berdoalah,", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("niscaya dikabulkan", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (10, 14, 34), 245)
    card_text(c, t, *T_FAD, "“Barang siapa terbangun di malam hari lalu mengucapkan: Laa ilaaha illallaahu wahdahu… kemudian berkata: Allaahummaghfir lii, atau berdoa, niscaya dikabulkan. Jika ia berwudhu lalu shalat, shalatnya diterima.”",
              "HR. BUKHARI NO. 1154", INK, ACC, y=900, size=46, label="KEUTAMAAN", says="Dari ‘Ubadah bin ash-Shamit radhiyallahu ‘anhu, Nabi bersabda:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 800, seed=1031, lfo=0.04, depth=0.4) * 0.008
    crick = np.sin(2 * np.pi * 4600 * u) * (np.sin(2 * np.pi * 22 * u) > 0.7) * (np.sin(2 * np.pi * 0.33 * u + 1) > 0.4) * 0.002
    x += np.stack([crick * 0.6, crick], 1).astype(np.float32)
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((116.5, 0.5), (174.6, 0.35), (233.1, 0.2), (293.7, 0.1))) * 0.017 * np.clip(u / 6, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    place(s, sfx("tick", 1032), SEQ[0][0] - 1.4, 0.3)   # saklar lampu
    for i, (st, e, nm) in enumerate(SEQ):
        n = int(1.8 * SR); uu = np.arange(n) / SR
        f = (349.2, 392, 440, 523.3, 587.3)[i % 5]
        tone = (np.sin(2 * np.pi * f * uu) + 0.3 * np.sin(2 * np.pi * f * 2 * uu)) * np.exp(-uu * 2.5) * 0.024
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.1, 1.0, pan=(i % 5 - 2) * 0.2)
        for q in range(3):
            place(s, sfx("tick", 1040 + i * 3 + q), st + (e - st) * (q + 1) / 4, 0.05, pan=(q - 1) * 0.5)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.0, 0.24), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Dzikir Ketika Terbangun di Malam Hari 🌃
Seri Dzikir Harian #103

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}، {PH[3][0]}
{PH[4][0]}

{PH[0][1]}, {PH[1][1]}. {PH[2][1]}, {PH[3][1]}. {PH[4][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}. {PH[2][2]}, {PH[3][2]}. Ya Allah, ampunilah aku."

📖 Keutamaan
Dari 'Ubadah bin ash-Shamit radhiyallahu 'anhu, Nabi shallallahu 'alaihi wa sallam bersabda: "Barang siapa terbangun di malam hari lalu mengucapkan (dzikir ini), kemudian berkata 'Allaahummaghfir lii' atau berdoa, niscaya dikabulkan. Jika ia berwudhu lalu shalat, shalatnya diterima." (HR. Bukhari no. 1154)

Kalau terjaga di tengah malam, jangan sia-siakan. Bisa jadi itu undangan untuk berdoa 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#dzikirmalam #terbangunmalam #qiyamullail #doamustajab #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 103", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Terbangun di", "serif", 120, INK, weight=600), W / 2, 335)
    paste(im, text_img("Malam Hari", "serif", 120, ACC, weight=600), W / 2, 465)
    paste(im, text_img("dzikir lalu berdoa, niscaya dikabulkan", "hand", 54, INK), W / 2, 595)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
