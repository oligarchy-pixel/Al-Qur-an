"""108 · Doa memohon 'afiyah pagi & petang (HR. Abu Dawud 5074, Ibnu Majah 3871). Gaya: cetak risograf dua warna — lapisan pink & biru yang bergeser lalu pas (registrasi), dengan butiran tinta."""
from common import *

NAME = "108_doa_memohon_afiyah"
PAPER = (246, 240, 228); PINK = (255, 72, 140); BLUE = (0, 120, 191); INK = (36, 40, 70); ACC = (220, 50, 120)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ الْعَافِيَةَ فِي الدُّنْيَا وَالْآخِرَةِ", "Allaahumma innii as-alukal ‘aafiyata fid dunyaa wal aakhirah", "Ya Allah, aku memohon keselamatan di dunia dan akhirat", 62),
      ("اللَّهُمَّ إِنِّي أَسْأَلُكَ الْعَفْوَ وَالْعَافِيَةَ", "Allaahumma innii as-alukal ‘afwa wal ‘aafiyah", "Ya Allah, aku memohon ampunan dan keselamatan", 74),
      ("فِي دِينِي وَدُنْيَايَ", "fii diinii wa dunyaaya", "dalam agamaku dan duniaku", 104),
      ("وَأَهْلِي وَمَالِي", "wa ahlii wa maalii", "keluargaku dan hartaku", 110)]
LAB = ["DUNIA & AKHIRAT", "AMPUNAN & AFIYAH", "AGAMA & DUNIA", "KELUARGA & HARTA"]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.5) for p in PH] * 2, 10.0, 1.7)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CELL = 400
POS = [(110, 800), (570, 800), (110, 1260), (570, 1260)]


def icon_layers(i):
    """Dua lapisan masker (pink, biru) untuk ikon ke-i, ukuran CELL x CELL."""
    a = Image.new("L", (CELL, CELL), 0); b = Image.new("L", (CELL, CELL), 0)
    da, db = ImageDraw.Draw(a), ImageDraw.Draw(b)
    C = CELL / 2
    if i == 0:   # matahari (dunia) & bulan sabit (akhirat)
        da.ellipse((60, 90, 220, 250), fill=255)
        for k in range(10):
            g = k * math.pi / 5
            da.line([(140 + 100 * math.cos(g), 170 + 100 * math.sin(g)), (140 + 125 * math.cos(g), 170 + 125 * math.sin(g))], fill=255, width=12)
        db.ellipse((180, 150, 340, 310), fill=255); db.ellipse((220, 120, 370, 270), fill=0)
        db.rectangle((30, 330, 370, 350), fill=255)
    elif i == 1:  # hati (ampunan) & perisai (afiyah)
        db.polygon([(C, 60), (330, 110), (310, 260), (C, 350), (90, 260), (70, 110)], fill=255)
        da.ellipse((130, 130, 205, 205), fill=255); da.ellipse((195, 130, 270, 205), fill=255)
        da.polygon([(135, 182), (265, 182), (C, 290)], fill=255)
    elif i == 2:  # kubah masjid (agama) & daun (dunia)
        da.rectangle((90, 210, 310, 340), fill=255)
        da.pieslice((110, 90, 290, 290), 180, 360, fill=255)
        da.rectangle((196, 40, 204, 100), fill=255)
        db.rectangle((165, 260, 235, 340), fill=255)
        db.pieslice((165, 230, 235, 300), 180, 360, fill=255)
        db.ellipse((280, 220, 380, 300), fill=255)
        db.line([(280, 300), (370, 225)], fill=0, width=5)
    else:         # rumah (keluarga) & koin (harta)
        da.polygon([(60, 190), (180, 80), (300, 190)], fill=255)
        da.rectangle((85, 190, 275, 330), fill=255)
        da.rectangle((155, 250, 205, 330), fill=0)
        for k in range(3):
            db.ellipse((250, 300 - k * 34, 370, 340 - k * 34), fill=255)
            db.ellipse((262, 304 - k * 34, 358, 334 - k * 34), fill=0)
            db.ellipse((268, 306 - k * 34, 352, 332 - k * 34), fill=255)
    return a, b


_c = {}
def assets():
    if _c: return _c
    _c["ic"] = [icon_layers(i) for i in range(4)]
    rng = np.random.default_rng(1081)
    _c["grain"] = [(rng.random((CELL, CELL)) > 0.12).astype(np.float32) for _ in range(4)]
    pg = np.asarray(Image.new("RGB", (W, H), PAPER)).astype(np.int16)
    pg += (rng.normal(0, 4, (H, W, 1))).astype(np.int16)
    _c["paper"] = Image.fromarray(pg.clip(0, 255).astype(np.uint8)).convert("RGBA")
    return _c


def multiply_layer(base, mask, col, ox, oy, alpha):
    """Tinta riso: dicampur multiply di atas kertas."""
    if alpha <= 0: return
    box = (ox, oy, ox + mask.width, oy + mask.height)
    reg = np.asarray(base.crop(box)).astype(np.float32)
    m = np.asarray(mask).astype(np.float32)[..., None] / 255 * alpha
    ink = np.array(col, np.float32)[None, None, :] / 255
    reg[..., :3] = reg[..., :3] * (1 - m + m * ink)
    base.paste(Image.fromarray(reg.clip(0, 255).astype(np.uint8)), box[:2])


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["paper"].copy()
    for i, (x, y) in enumerate(POS):
        # frasa ke-i (dan ulangannya) memicu cetakan
        hits = [k for k, _ in enumerate(SEQ) if k % 4 == i]
        p = 1.0 if cov else max(ease(lin(t, SEQ[k][0], SEQ[k][1] + 0.3)) for k in hits)
        p2 = 1.0 if cov else ease(lin(t, SEQ[hits[-1]][0], SEQ[hits[-1]][1] + 0.3))
        a_m, b_m = A["ic"][i]
        g = A["grain"][i]
        mis = 46 * (1 - p) + 6 * (1 - p2)   # salah registrasi -> pas
        am = Image.fromarray((np.asarray(a_m) * g).astype(np.uint8))
        bm = Image.fromarray((np.asarray(b_m) * g[::-1]).astype(np.uint8))
        # bingkai kartu cetak
        d = ImageDraw.Draw(c, "RGBA")
        d.rectangle((x, y, x + CELL, y + CELL), outline=(200, 190, 170), width=3)
        multiply_layer(c, bm, BLUE, int(x - mis * 0.6), int(y + mis * 0.4), 0.25 + 0.75 * p)
        multiply_layer(c, am, PINK, int(x + mis * 0.6), int(y - mis * 0.4), 0.25 + 0.75 * p)
        col = mix((170, 160, 150), INK, p)
        paste(c, text_img(LAB[i], "mono", 26, col, weight=700), x + CELL / 2, y + CELL + 30)
    # tanda registrasi di sudut
    d = ImageDraw.Draw(c, "RGBA")
    for (x, y) in ((70, 760), (1010, 760), (70, 1740), (1010, 1740)):
        d.ellipse((x - 16, y - 16, x + 16, y + 16), outline=INK, width=2)
        d.line([(x - 24, y), (x + 24, y)], fill=INK, width=2); d.line([(x, y - 24), (x, y + 24)], fill=INK, width=2)
    card_intro(c, t, 108, "Memohon ‘Afiyah", "Doa yang tak pernah ditinggalkan Nabi pagi & petang", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Keselamatan yang menyeluruh:", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("agama, dunia, keluarga, harta…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 360, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 4, 4, 690, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Tak ada yang lebih baik", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("setelah yakin selain ‘afiyah", "serif", 64, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (252, 248, 240), 248)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam tidak pernah meninggalkan doa-doa ini di waktu pagi dan petang: “Allaahumma innii as-alukal ‘aafiyata fid dunyaa wal aakhirah. Allaahumma innii as-alukal ‘afwa wal ‘aafiyata fii diinii wa dunyaaya wa ahlii wa maalii…”",
              "HR. ABU DAWUD NO. 5074 · IBNU MAJAH NO. 3871", INK, ACC, y=900, size=44, label="DALIL", says="Dari ‘Abdullah bin ‘Umar radhiyallahu ‘anhuma:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 150, 1500, seed=1081, lfo=0.05, depth=0.4) * 0.007
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((196, 0.5), (246.9, 0.35), (293.7, 0.25), (392, 0.08))) * 0.015 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        # mesin riso: putaran drum berirama
        tt = st; k = 0
        while tt < e:
            place(s, sfx("paper", 1082 + (i * 7 + k) % 19), tt, 0.035, pan=(-0.2, 0.2)[k % 2]); tt += 0.36; k += 1
        place(s, sfx("thump", 1090 + i), e + 0.1, 0.1)
        n = int(1.6 * SR); uu = np.arange(n) / SR
        f = (392, 440, 493.9, 587.3)[i % 4]
        tone = np.sin(2 * np.pi * f * uu) * np.exp(-uu * 2.6) * 0.022
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.2, 1.0)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Memohon ‘Afiyah (Pagi & Petang) 🖨️
Seri Dzikir Harian #108

{PH[0][0]}
{PH[1][0]} {PH[2][0]} {PH[3][0]}

{PH[0][1]}. {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]}. {PH[1][2]} {PH[2][2]}, {PH[3][2]}."

📖 Dalil
Dari 'Abdullah bin 'Umar radhiyallahu 'anhuma: Rasulullah shallallahu 'alaihi wa sallam tidak pernah meninggalkan doa-doa ini di waktu pagi dan petang. (HR. Abu Dawud no. 5074, Ibnu Majah no. 3871)

Video ini memuat bagian awal doa tersebut. Doa lengkapnya masih berlanjut dengan permohonan agar Allah menutup aurat, menenangkan rasa takut, dan menjaga dari segala arah.

‘Afiyah: keselamatan yang menyeluruh untuk agama, dunia, keluarga, dan harta 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#afiyah #dzikirpagipetang #doakeselamatan #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 108", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Memohon", "serif", 128, INK, weight=600), W / 2, 340)
    paste(im, text_img("‘Afiyah", "serif", 136, ACC, weight=600), W / 2, 470)
    paste(im, text_img("as-alukal ‘aafiyata fid dunyaa wal aakhirah", "hand", 50, INK), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
