"""70 · Doa untuk saudara seiman (QS. Al-Hasyr: 10). Gaya: sulam silang (cross-stitch) — barisan saudara bergandengan & hati tersulam."""
from common import *

NAME = "70_doa_untuk_saudara_seiman"
FAB = (244, 238, 226); INK = (60, 48, 44); ACC = (178, 58, 72)
PH = [("رَبَّنَا اغْفِرْ لَنَا وَلِإِخْوَانِنَا الَّذِينَ سَبَقُونَا بِالْإِيمَانِ", "Rabbanaghfir lanaa wa li ikhwaaninal ladziina sabaquunaa bil iimaan",
       "Ya Rabb kami, ampunilah kami dan saudara-saudara kami yang telah beriman lebih dahulu", 66),
      ("وَلَا تَجْعَلْ فِي قُلُوبِنَا غِلًّا لِلَّذِينَ آمَنُوا", "wa laa taj‘al fii quluubinaa ghillal lilladziina aamanuu",
       "dan janganlah Engkau jadikan dalam hati kami kedengkian terhadap orang-orang beriman", 70),
      ("رَبَّنَا إِنَّكَ رَءُوفٌ رَحِيمٌ", "rabbanaa innaka ra-uufur rahiim", "Ya Rabb kami, sungguh Engkau Maha Penyantun, Maha Penyayang", 96)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq(["ikhwan1", "ikhwan2", "ikhwan3"] * 2, 10.0, 1.6)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CS = 18; GX0, GY0 = 36, 760; COLS, ROWS = 56, 54

PERSON = ["..XXX..", ".XXXXX.", ".XXXXX.", "..XXX..", "...X...", "BBBBBBB", "BBBBBBB", ".BBBBB.", ".BBBBB.", ".B...B.", ".B...B."]
HEART = ["..XX...XX..", ".XXXX.XXXX.", "XXXXXXXXXXX", "XXXXXXXXXXX", "XXXXXXXXXXX", ".XXXXXXXXX.", "..XXXXXXX..", "...XXXXX...", "....XXX....", ".....X....."]
SKIN = [(196, 140, 108), (150, 100, 74), (220, 176, 140), (170, 116, 86), (210, 160, 120)]
CLOTH = [(60, 110, 170), (70, 150, 110), (210, 140, 60), (150, 80, 150), (60, 140, 160)]


def build():
    st = []  # (col, row, color, group)
    # bingkai berlian (grup 0)
    for c in range(COLS):
        for r in (0, ROWS - 1):
            if (c + r) % 2 == 0: st.append((c, r, (60, 120, 110), 0))
        for r in (2, ROWS - 3):
            if c % 4 == 1: st.append((c, r, ACC, 0))
    for r in range(ROWS):
        for c in (0, COLS - 1):
            if r % 2 == 0: st.append((c, r, (60, 120, 110), 0))
    # lima orang bergandengan (grup 1–2), tanpa wajah
    base_r = 34
    for k in range(5):
        c0 = 5 + k * 10
        g = 1 if k < 3 else 2
        for r, row in enumerate(PERSON):
            for cc, ch in enumerate(row):
                if ch == "X": st.append((c0 + cc, base_r + r, SKIN[k], g))
                elif ch == "B": st.append((c0 + cc, base_r + r, CLOTH[k], g))
        # tangan bergandengan (grup 4)
        if k < 4:
            for cc in range(7, 10): st.append((c0 + cc, base_r + 6, SKIN[k], 4))
    # tanah (grup 4)
    for c in range(3, COLS - 3):
        st.append((c, base_r + 12, (120, 150, 90), 4))
    # hati besar (grup 3)
    hc, hr = COLS // 2 - 5, 12
    for r, row in enumerate(HEART):
        for cc, ch in enumerate(row):
            if ch == "X": st.append((hc + cc, hr + r, ACC if (r + cc) % 7 else (210, 90, 100), 3))
    # hati & bintang kecil (grup 5)
    for (c, r) in ((8, 8), (46, 9), (12, 24), (42, 24), (6, 16), (49, 17)):
        for dc, dr in ((0, 0), (2, 0), (-1, 1), (0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (1, 2), (2, 2), (1, 3)):
            st.append((c + dc, r + dr, (230, 120, 130), 5))
    for (c, r) in ((20, 5), (34, 6), (27, 27), (4, 28), (51, 27)):
        for dc, dr in ((0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)):
            st.append((c + dc, r + dr, (214, 170, 70), 5))
    # urutkan dalam grup: kiri-atas ke kanan-bawah (meniru arah menyulam)
    st.sort(key=lambda s: (s[3], s[1], s[0] if s[1] % 2 == 0 else -s[0]))
    return st


STITCH = build()
GROUPS = [[s for s in STITCH if s[3] == g] for g in range(6)]


def gk(g, t):
    if FLAGS["cover"]: return 1.0
    s, e, n = SEQ[g]
    return clamp((t - s + 0.2) / (e - s + 0.8))


_c = {}
def assets():
    if _c: return _c
    im = Image.new("RGBA", (W, H), FAB + (255,)); d = ImageDraw.Draw(im)
    n = value_noise(W // 4, H // 4, 20, 2, 701)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)) / 255.0
    arr = np.asarray(im).astype(np.float32); arr[..., :3] *= (0.96 + 0.06 * n[..., None]); im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    # anyaman kain aida: lubang kecil di sudut sel
    for r in range(ROWS + 1):
        for c in range(COLS + 1):
            x, y = GX0 + c * CS, GY0 + r * CS
            d.ellipse((x - 1.6, y - 1.6, x + 1.6, y + 1.6), fill=(214, 204, 186, 255))
    # ram sulaman (lingkar kayu) samar di tepi
    _c["bg"] = im
    return _c


def stitch(d, c, r, col, k):
    x, y = GX0 + c * CS, GY0 + r * CS
    sh = tuple(int(v * 0.78) for v in col)
    m = 2
    d.line([(x + m, y + m), (x + CS - m, y + CS - m)], fill=sh + (255,), width=5)
    if k >= 1:
        d.line([(x + CS - m, y + m), (x + m, y + CS - m)], fill=col + (255,), width=5)
        d.line([(x + CS - m - 3, y + m + 2), (x + m + 4, y + CS - m - 5)], fill=tuple(min(255, v + 40) for v in col) + (255,), width=1)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy(); d = ImageDraw.Draw(c)
    last = None
    for g in range(6):
        k = gk(g, t)
        if k <= 0: continue
        G = GROUPS[g]; n = len(G); upto = k * n
        for j, (cc, rr, col, _) in enumerate(G):
            if j >= upto: break
            stitch(d, cc, rr, col, 1 if j + 1 <= upto - 0.5 else 0.5)
            last = (cc, rr)
    # jarum & benang mengikuti jahitan terakhir
    if last and not cov and any(0 < gk(g, t) < 1 for g in range(6)):
        x, y = GX0 + last[0] * CS + CS / 2, GY0 + last[1] * CS + CS / 2
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.line([(x, y), (x + 60, y - 160), (x + 200, y - 260)], fill=(178, 58, 72, 200), width=3, joint="curve")
        ld.line([(x + 6, y - 6), (x + 90, y - 90)], fill=(200, 200, 210, 255), width=5)
        ld.ellipse((x + 78, y - 102, x + 94, y - 86), outline=(150, 150, 160, 255), width=3)
        c.alpha_composite(lay)
    card_intro(c, t, 70, "Doa untuk Saudara Seiman", "Hati yang bersih dari dengki", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Doakan saudaramu seiman,", "serif", 60, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("yang dahulu maupun yang kini…", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            n = sum(t >= SEQ[i][0] for i in range(6))
            counter_dots(c, (n - 1) % 3 + 1, 3, 690, ACC)
            paste(c, text_img(f"BACAAN {1 if n <= 3 else 2} DARI 2", "sans", 24, INK, weight=700, track=6), W / 2, 732, 0.7)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Ukhuwah dirajut dengan doa,", "serif", 64, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("bukan dengan prasangka", "serif", 68, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (252, 248, 240), 250)
    card_text(c, t, *T_FAD, "“Dan orang-orang yang datang sesudah mereka berdoa: Ya Rabb kami, ampunilah kami dan saudara-saudara kami yang telah beriman lebih dahulu dari kami, dan janganlah Engkau jadikan dalam hati kami kedengkian terhadap orang-orang yang beriman. Ya Rabb kami, sungguh Engkau Maha Penyantun, Maha Penyayang.”",
              "QS. AL-HASYR: 10", INK, ACC, y=880, size=42, label="DALIL", says="Allah ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2400, seed=701, lfo=0.05, depth=0.2) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((164.8, 0.5), (207.7, 0.3), (246.9, 0.3), (329.6, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    # bunyi tarikan benang
    for g in range(6):
        st, e, n = SEQ[g]
        for k in range(int((e - st + 0.8) / 0.45)):
            place(s, sfx("tick", 700 + g * 20 + k), st - 0.2 + k * 0.45, 0.035, pan=0.3 * math.sin(k))
    place(s, sfx("sparkle", 799), SEQ[-1][1] + 0.6, 0.22)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa untuk Saudara Seiman 🤲
Seri Dzikir Harian #70

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}. {PH[2][2]}."

📖 Dalil
Doa orang-orang beriman yang datang setelah generasi Muhajirin dan Anshar, diabadikan dalam Al-Qur'an (QS. Al-Hasyr: 10).

Doa yang menjaga ukhuwah: memohon ampun untuk saudara seiman dan membersihkan hati dari dengki 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaukhuwah #rabbanaghfirlana #alhasyr10 #ukhuwahislamiyah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 70", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa untuk", "serif", 120, INK, weight=600), W / 2, 335)
    paste(im, text_img("Saudara Seiman", "serif", 112, INK, weight=600), W / 2, 458)
    paste(im, text_img("hati bersih dari dengki", "hand", 58, ACC), W / 2, 585)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
