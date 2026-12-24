"""100 · Doa qunut witir (HR. Abu Dawud 1425, Tirmidzi 464). Gaya: teater bayang (shadow play) — siluet hitam di kelir jingga yang diterangi lampu minyak."""
from common import *

NAME = "100_doa_qunut_witir"
SCR0 = (255, 196, 110); SCR1 = (214, 112, 40); INK = (250, 238, 220); ACC = (255, 196, 110); SH = (24, 14, 8)
PH = [("اللَّهُمَّ اهْدِنِي فِيمَنْ هَدَيْتَ", "Allaahummahdinii fiiman hadait", "Ya Allah, berilah aku petunjuk bersama orang yang Engkau beri petunjuk", 80),
      ("وَعَافِنِي فِيمَنْ عَافَيْتَ", "wa ‘aafinii fiiman ‘aafait", "berilah aku keselamatan bersama orang yang Engkau beri keselamatan", 86),
      ("وَتَوَلَّنِي فِيمَنْ تَوَلَّيْتَ", "wa tawallanii fiiman tawallait", "uruslah aku bersama orang yang Engkau urus", 84),
      ("وَبَارِكْ لِي فِيمَا أَعْطَيْتَ", "wa baarik lii fiimaa a‘thait", "berkahilah apa yang Engkau berikan kepadaku", 84),
      ("وَقِنِي شَرَّ مَا قَضَيْتَ", "wa qinii syarra maa qadhait", "lindungilah aku dari keburukan yang Engkau takdirkan", 88),
      ("فَإِنَّكَ تَقْضِي وَلَا يُقْضَى عَلَيْكَ", "fa innaka taqdhii wa laa yuqdhaa ‘alaik", "sesungguhnya Engkau yang menetapkan, dan tidak ada yang menetapkan atas-Mu", 78),
      ("وَإِنَّهُ لَا يَذِلُّ مَنْ وَالَيْتَ", "wa innahu laa yadzillu man waalait", "sungguh tidak akan hina orang yang Engkau bela", 84),
      ("تَبَارَكْتَ رَبَّنَا وَتَعَالَيْتَ", "tabaarakta rabbanaa wa ta‘aalait", "Mahaberkah Engkau, wahai Rabb kami, dan Mahatinggi", 86)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH], 10.0, 1.7)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
SX0, SY0, SX1, SY1 = 70, 820, 1010, 1640   # kelir
GX, GY = 540, 1560   # dasar siluet


def sil_path(i, d, x, y, k, t):
    """Siluet ke-i dengan skala k di titik dasar (x, y)."""
    f = SH + (255,)
    s = k
    if i == 0:   # jalan setapak & lentera
        d.polygon([(x - 260 * s, y), (x - 30 * s, y - 300 * s), (x + 30 * s, y - 300 * s), (x + 260 * s, y)], fill=f)
        d.line([(x + 120 * s, y - 330 * s), (x + 120 * s, y - 120 * s)], fill=f, width=int(10 * s) + 1)
        d.rectangle((x + 92 * s, y - 400 * s, x + 148 * s, y - 330 * s), fill=f)
    elif i == 1:  # pohon rindang sehat
        d.rectangle((x - 22 * s, y - 220 * s, x + 22 * s, y), fill=f)
        for (dx, dy, r) in ((0, -330, 130), (-110, -260, 90), (110, -260, 90), (-60, -420, 80), (70, -420, 80)):
            d.ellipse((x + (dx - r) * s, y + (dy - r) * s, x + (dx + r) * s, y + (dy + r) * s), fill=f)
    elif i == 2:  # induk burung melebarkan sayap menaungi anak-anaknya
        d.ellipse((x - 110 * s, y - 230 * s, x + 90 * s, y - 90 * s), fill=f)
        fl = 12 * s * math.sin(t * 2.5)
        d.polygon([(x - 60 * s, y - 210 * s), (x - 330 * s, y - 150 * s + fl), (x - 300 * s, y - 70 * s), (x - 40 * s, y - 110 * s)], fill=f)
        d.ellipse((x + 50 * s, y - 300 * s, x + 140 * s, y - 210 * s), fill=f)
        d.polygon([(x + 136 * s, y - 268 * s), (x + 190 * s, y - 255 * s), (x + 136 * s, y - 242 * s)], fill=f)
        d.polygon([(x - 100 * s, y - 180 * s), (x - 170 * s, y - 230 * s), (x - 150 * s, y - 160 * s)], fill=f)
        for q in (-250, -180, -110):
            d.ellipse((x + (q - 26) * s, y - 62 * s, x + (q + 26) * s, y - 10 * s), fill=f)
            d.ellipse((x + (q + 8) * s, y - 82 * s, x + (q + 34) * s, y - 56 * s), fill=f)
        d.rectangle((x - 360 * s, y - 14 * s, x + 220 * s, y), fill=f)
    elif i == 3:  # padi menunduk penuh bulir
        for q in range(-3, 4):
            bx = x + q * 60 * s
            pts = [(bx + 40 * s * u * u, y - 360 * s * u) for u in np.linspace(0, 1, 10)]
            d.line(pts, fill=f, width=int(8 * s) + 1)
            for j in range(6):
                px, py = pts[-1 - j]
                d.ellipse((px - 6 * s + 14 * s, py - 10 * s + 18 * s * j / 6, px + 14 * s + 14 * s, py + 10 * s + 18 * s * j / 6), fill=f)
    elif i == 4:  # payung di atas rumah dalam hujan
        d.rectangle((x - 120 * s, y - 160 * s, x + 120 * s, y), fill=f)
        d.polygon([(x - 150 * s, y - 160 * s), (x, y - 270 * s), (x + 150 * s, y - 160 * s)], fill=f)
        d.pieslice((x - 250 * s, y - 520 * s, x + 250 * s, y - 220 * s), 180, 360, fill=f)
        d.line([(x, y - 370 * s), (x, y - 290 * s)], fill=f, width=int(10 * s) + 1)
    elif i == 5:  # timbangan takdir
        d.rectangle((x - 12 * s, y - 380 * s, x + 12 * s, y), fill=f)
        d.rectangle((x - 120 * s, y - 20 * s, x + 120 * s, y), fill=f)
        d.line([(x - 220 * s, y - 360 * s), (x + 220 * s, y - 360 * s)], fill=f, width=int(12 * s) + 1)
        for dx in (-220, 220):
            d.line([(x + dx * s, y - 360 * s), (x + (dx - 60) * s, y - 220 * s)], fill=f, width=3)
            d.line([(x + dx * s, y - 360 * s), (x + (dx + 60) * s, y - 220 * s)], fill=f, width=3)
            d.pieslice((x + (dx - 80) * s, y - 260 * s, x + (dx + 80) * s, y - 180 * s), 0, 180, fill=f)
    elif i == 6:  # gunung kokoh menjulang
        d.polygon([(x - 400 * s, y), (x - 120 * s, y - 460 * s), (x, y - 360 * s), (x + 140 * s, y - 520 * s), (x + 420 * s, y)], fill=f)
    else:         # langit: bulan sabit & bintang
        d.ellipse((x - 120 * s, y - 520 * s, x + 120 * s, y - 280 * s), fill=f)
        d.ellipse((x - 70 * s, y - 540 * s, x + 150 * s, y - 320 * s), fill=SCR0 + (255,))
        for q in range(7):
            sx = x + (q - 3) * 110 * s; sy = y - 160 * s - 60 * s * math.sin(q * 1.7)
            r = 14 * s
            d.polygon([(sx, sy - r * 2), (sx + r * 0.6, sy - r * 0.6), (sx + r * 2, sy), (sx + r * 0.6, sy + r * 0.6), (sx, sy + r * 2), (sx - r * 0.6, sy + r * 0.6), (sx - r * 2, sy), (sx - r * 0.6, sy - r * 0.6)], fill=f)


_c = {}
def frame(t):
    cov = FLAGS["cover"]
    if "bg" not in _c:
        bg = Image.new("RGBA", (W, H), (16, 10, 8, 255)); d0 = ImageDraw.Draw(bg)
        d0.rectangle((SX0 - 26, SY0 - 26, SX1 + 26, SY1 + 26), fill=(70, 40, 24))
        _c["bg"] = bg
        g = vgrad(SX1 - SX0, SY1 - SY0, [(0, SCR1), (0.45, SCR0), (1, SCR1)])
        _c["scr"] = g
    c = _c["bg"].copy()
    # kelir dengan cahaya lampu minyak yang berkedip
    flick = 0.88 + 0.08 * math.sin(t * 9.1) + 0.04 * math.sin(t * 23.7)
    scr = _c["scr"].copy()
    arr = np.asarray(scr, np.float32); arr[..., :3] *= flick
    scr = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(scr, "RGBA")
    # siluet aktif sesuai frasa
    if cov:
        cur, k = 1, 1.0
    else:
        cur = max([i for i, (s, e, _) in enumerate(SEQ) if t >= s - 0.4] or [0])
        s0 = SEQ[cur][0]; nxt = SEQ[cur + 1][0] if cur + 1 < len(SEQ) else T_MSG[1]
        k = ease(lin(t, s0 - 0.4, s0 + 0.8)) * (1 - ease(lin(t, nxt - 0.6, nxt - 0.1)) if cur + 1 < len(SEQ) else 1)
    # bayangan berpendar (puppet sedikit jauh dari kelir -> buram) lalu tajam
    if k > 0:
        lay = Image.new("RGBA", scr.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay, "RGBA")
        sil_path(cur, dl, GX - SX0 + 20 * math.sin(t * 0.8), GY - SY0, 0.75 + 0.25 * k, t)
        blur = (1 - k) * 14
        if blur > 0.5: lay = lay.filter(ImageFilter.GaussianBlur(blur))
        a = np.asarray(lay).copy(); a[..., 3] = (a[..., 3] * min(1, k * 1.2)).astype(np.uint8)
        scr.alpha_composite(Image.fromarray(a))
    # tepi bawah: tanah gelap
    d.rectangle((0, GY - SY0, SX1 - SX0, SY1 - SY0), fill=SH + (255,))
    c.alpha_composite(scr, (SX0, SY0))
    dd = ImageDraw.Draw(c, "RGBA")
    # lampu minyak (blencong) di depan kelir
    paste(c, radial_glow(140, (255, 180, 80, int(150 * flick)), 1.6), 540, 1730, 1)
    dd.ellipse((490, 1715, 590, 1760), fill=(120, 80, 30))
    fl = 30 + 6 * math.sin(t * 11)
    dd.polygon([(530, 1720), (540, 1720 - fl), (550, 1720)], fill=(255, 220, 120))
    card_intro(c, t, 100, "Doa Qunut Witir", "Diajarkan Rasulullah kepada cucunya", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Di penghujung malam, dalam witir…", "serif", 60, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("doa yang diajarkan kepada al-Hasan", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, nq - 1, 8, 730, ACC, gap=34, r=7)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Tidak akan hina", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("orang yang dibela Allah", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (20, 12, 8), 245)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam mengajariku beberapa kalimat yang aku ucapkan dalam shalat witir: “Allaahummahdinii fiiman hadait, wa ‘aafinii fiiman ‘aafait…”",
              "HR. ABU DAWUD NO. 1425 · TIRMIDZI NO. 464", INK, ACC, y=900, size=48, label="DALIL", says="Dari al-Hasan bin ‘Ali radhiyallahu ‘anhuma:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 900, seed=1001, lfo=0.05, depth=0.4) * 0.008   # malam
    crick = np.sin(2 * np.pi * 4200 * u) * (np.sin(2 * np.pi * 18 * u) > 0.6) * (np.sin(2 * np.pi * 0.4 * u) > 0.3) * 0.0025
    x += np.stack([crick, crick * 0.6], 1).astype(np.float32)
    drone = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.5), (146.8, 0.35), (196, 0.2))) * 0.018 * np.clip(u / 6, 0, 1)
    x += np.stack([drone, drone], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("whoosh", 1002 + i), st - 0.6, 0.05, pan=-0.3 + 0.6 * (i % 2))
        n = int(2.0 * SR); uu = np.arange(n) / SR
        f = (220, 246.9, 261.6, 293.7, 329.6, 349.2, 392, 440)[i]
        gong = (np.sin(2 * np.pi * f * uu) + 0.5 * np.sin(2 * np.pi * f * 2.01 * uu)) * np.exp(-uu * 1.6) * 0.03
        place(s, np.stack([gong, gong], 1).astype(np.float32), e + 0.1, 1.0)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Qunut Witir 🌙
Seri Dzikir Harian #100

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}، {PH[3][0]}، {PH[4][0]}، {PH[5][0]}، {PH[6][0]}، {PH[7][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}, {PH[4][1]}, {PH[5][1]}, {PH[6][1]}, {PH[7][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}, {PH[3][2]}, {PH[4][2]}. {PH[5][2].capitalize()}. {PH[6][2].capitalize()}. {PH[7][2]}."

📖 Dalil
Dari al-Hasan bin 'Ali radhiyallahu 'anhuma: "Rasulullah shallallahu 'alaihi wa sallam mengajariku beberapa kalimat yang aku ucapkan dalam shalat witir…" (HR. Abu Dawud no. 1425, Tirmidzi no. 464)

Episode ke-100 seri ini 🎉 Semoga Allah memberi kita petunjuk, keselamatan, dan berkah dalam setiap pemberian-Nya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#qunutwitir #doaqunut #shalatwitir #qiyamullail #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 100", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Qunut", "serif", 128, INK, weight=600), W / 2, 340)
    paste(im, text_img("Witir", "serif", 128, ACC, weight=600), W / 2, 470)
    paste(im, text_img("Allaahummahdinii fiiman hadait", "hand", 58, INK), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 7.0, cover, DUR)
