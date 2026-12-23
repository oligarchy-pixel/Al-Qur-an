"""95 · Berlindung dari hilangnya nikmat (HR. Muslim no. 2739). Gaya: terarium kaca — taman mungil di dalam toples terlindung, embun & kilau kaca."""
from common import *

NAME = "95_berlindung_dari_hilangnya_nikmat"
BG = (226, 236, 232); INK = (40, 60, 56); ACC = (40, 140, 120)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ زَوَالِ نِعْمَتِكَ", "Allaahumma innii a‘uudzu bika min zawaali ni‘matik", "Ya Allah, aku berlindung kepada-Mu dari hilangnya nikmat-Mu", 70),
      ("وَتَحَوُّلِ عَافِيَتِكَ", "wa tahawwuli ‘aafiyatik", "dari berubahnya kesehatan (keselamatan) dari-Mu", 116),
      ("وَفُجَاءَةِ نِقْمَتِكَ", "wa fujaa-ati niqmatik", "dari datangnya siksa-Mu secara tiba-tiba", 116),
      ("وَجَمِيعِ سَخَطِكَ", "wa jamii‘i sakhathik", "dan dari segala kemurkaan-Mu", 120)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.6) for p in PH] * 2, 10.0, 1.5)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
JX, JY, JR = 540, 1280, 400   # toples bulat
SOIL = 1440


_c = {}
def assets():
    if _c: return _c
    g = np.linspace(0, 1, H)[:, None, None]
    bg = np.array(BG) * (1 - g) + np.array((200, 216, 210)) * g
    im = Image.fromarray(np.broadcast_to(bg, (H, W, 3)).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1700, W, H), fill=(170, 140, 110)); d.line([(0, 1700), (W, 1700)], fill=(140, 110, 84), width=6)
    # cahaya jendela miring di latar
    for k in range(3):
        d.polygon([(100 + k * 200, 0), (220 + k * 200, 0), (520 + k * 200, 1700), (400 + k * 200, 1700)], fill=(240, 248, 240))
    im = im.filter(ImageFilter.GaussianBlur(30))
    _c["bg"] = im
    # isi terarium (dalam lingkaran)
    inner = Image.new("RGBA", (JR * 2, JR * 2), (0, 0, 0, 0)); di = ImageDraw.Draw(inner)
    oy = SOIL - (JY - JR)
    for k, col in enumerate(((200, 180, 140), (150, 120, 90), (110, 84, 60), (70, 54, 40))):  # lapisan tanah & kerikil
        di.rectangle((0, oy + k * 60, JR * 2, JR * 2), fill=col)
    rng = np.random.default_rng(951)
    for _ in range(80):
        x, y = rng.uniform(0, JR * 2), rng.uniform(oy + 70, oy + 120)
        di.ellipse((x - 8, y - 6, x + 8, y + 6), fill=(180, 170, 160))
    di.ellipse((80, oy - 30, 720, oy + 40), fill=(110, 160, 90))  # lumut
    # batu kecil
    di.ellipse((480, oy - 70, 600, oy + 10), fill=(140, 140, 136)); di.ellipse((500, oy - 64, 560, oy - 30), fill=(170, 170, 166))
    m = Image.new("L", inner.size, 0); ImageDraw.Draw(m).ellipse((6, 6, JR * 2 - 6, JR * 2 - 6), fill=255)
    _c["inner_m"] = m; _c["inner"] = inner; _c["oy"] = oy
    return _c


def plant_k(i, t):
    if FLAGS["cover"]: return 1.0
    return sum(ease(lin(t, s, e + 0.5)) for j, (s, e, _) in enumerate(SEQ) if j % 4 == i) / 2


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    inner = A["inner"].copy(); d = ImageDraw.Draw(inner)
    oy = A["oy"]
    sw = 6 * math.sin(t * 0.8)
    # 4 tanaman, masing-masing tumbuh dengan satu frasa
    # 1. pakis
    k = plant_k(0, t)
    if k > 0:
        bx = 220
        for q in range(5):
            a = -math.pi / 2 + (q - 2) * 0.35
            L = 230 * k * (0.8 + 0.2 * (q % 2))
            pts = [(bx + L * u * math.cos(a) + sw * u, oy - 10 + L * u * math.sin(a) + 30 * u * u) for u in np.linspace(0, 1, 12)]
            d.line(pts, fill=(60, 120, 70), width=6)
            for j, (x, y) in enumerate(pts[2:], 2):
                lw = 26 * (1 - j / 12) * k + 4
                d.ellipse((x - lw, y - 6, x, y + 6), fill=(80, 150, 80)); d.ellipse((x, y - 6, x + lw, y + 6), fill=(80, 150, 80))
    # 2. kaktus bulat kecil berbunga
    k = plant_k(1, t)
    if k > 0:
        cx = 540; r = 70 * k
        d.ellipse((cx - r, oy - 2 * r, cx + r, oy), fill=(90, 160, 110))
        for q in range(5):
            x = cx - r + q * r / 2
            d.line([(x, oy - 2 * r + 10), (x, oy - 6)], fill=(70, 130, 90), width=3)
        if k > 0.8:
            fr = 22 * (k - 0.8) / 0.2
            d.ellipse((cx - fr, oy - 2 * r - fr, cx + fr, oy - 2 * r + fr), fill=(250, 130, 150))
    # 3. sukulen roset
    k = plant_k(2, t)
    if k > 0:
        cx, cy = 380, oy - 10
        for ring in range(3):
            n = 8 + ring * 2; L = (80 - ring * 22) * k
            for q in range(n):
                a = q * 2 * math.pi / n + ring * 0.3
                d.ellipse((cx + L * 0.6 * math.cos(a) - 18, cy + L * 0.25 * math.sin(a) - L * 0.5 - 10, cx + L * 0.6 * math.cos(a) + 18, cy + L * 0.25 * math.sin(a) + 10), fill=mix((120, 180, 150), (170, 210, 170), ring / 2))
    # 4. bunga kecil tinggi + jamur
    k = plant_k(3, t)
    if k > 0:
        for q, bx in enumerate((640, 690)):
            h = (180 + 40 * q) * k
            d.line([(bx, oy), (bx + sw, oy - h)], fill=(70, 130, 70), width=5)
            fr = 20 * k
            for p in range(5):
                a = p * 2 * math.pi / 5 + t * 0.2
                d.ellipse((bx + sw + fr * math.cos(a) - 10, oy - h + fr * math.sin(a) - 10, bx + sw + fr * math.cos(a) + 10, oy - h + fr * math.sin(a) + 10), fill=(255, 220, 120))
        d.ellipse((140, oy - 50 * k, 200, oy - 30 * k), fill=(220, 120, 90)); d.rectangle((164, oy - 34 * k, 176, oy), fill=(240, 230, 210))
    # embun di dalam kaca
    for j in range(30):
        x = 40 + (j * 113) % (JR * 2 - 80); y = 80 + (j * 71) % (oy - 120)
        r = 3 + (j % 4)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 90))
    jar = Image.new("RGBA", inner.size, (0, 0, 0, 0)); jar.paste(inner, (0, 0), A["inner_m"])
    # bayangan toples & alas
    paste(c, radial_glow(JR, (60, 70, 60, 70), 1.2), JX + 30, 1700, 1)
    c.alpha_composite(jar, (JX - JR, JY - JR))
    dd = ImageDraw.Draw(c, "RGBA")
    # kaca: kilau & tepi
    dd.ellipse((JX - JR, JY - JR, JX + JR, JY + JR), outline=(255, 255, 255, 170), width=8)
    dd.arc((JX - JR + 40, JY - JR + 40, JX + JR - 40, JY + JR - 40), 200, 250, fill=(255, 255, 255, 200), width=18)
    dd.arc((JX - JR + 70, JY - JR + 70, JX + JR - 70, JY + JR - 70), 210, 225, fill=(255, 255, 255, 230), width=10)
    # leher & tutup toples (perlindungan)
    dd.rounded_rectangle((JX - 140, JY - JR - 60, JX + 140, JY - JR + 20), 16, fill=(230, 240, 236, 160), outline=(255, 255, 255, 200), width=5)
    dd.rounded_rectangle((JX - 160, JY - JR - 110, JX + 160, JY - JR - 50), 18, fill=(150, 110, 70, 255))
    for x in range(JX - 150, JX + 150, 20):
        dd.line([(x, JY - JR - 104), (x, JY - JR - 56)], fill=(130, 92, 56, 255), width=3)
    # kilau perisai berputar tiap selesai bacaan
    pk = 1.0 if cov else sum(ease(lin(t, e, e + 1.2)) * (1 - ease(lin(t, e + 1.2, e + 2.4))) for s, e, _ in SEQ)
    if pk > 0.02:
        dd.ellipse((JX - JR - 24, JY - JR - 24, JX + JR + 24, JY + JR + 24), outline=ACC + (int(120 * min(1, pk)),), width=6)
    card_intro(c, t, 95, "Berlindung dari Hilangnya Nikmat", "Menjaga nikmat yang ada", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Nikmat yang ada hari ini…", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("mohonlah agar Allah menjaganya", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nn = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nn - 1) % 4 + 1, 4, 670, ACC)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Syukuri, jaga,", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("dan mohon perlindungan-Nya", "serif", 66, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (240, 246, 244), 250)
    card_text(c, t, *T_FAD, "Di antara doa Rasulullah shallallahu ‘alaihi wa sallam: “Allaahumma innii a‘uudzu bika min zawaali ni‘matik, wa tahawwuli ‘aafiyatik, wa fujaa-ati niqmatik, wa jamii‘i sakhathik.”",
              "HR. MUSLIM NO. 2739", INK, ACC, y=880, size=48, label="DALIL", says="Dari ‘Abdullah bin ‘Umar radhiyallahu ‘anhuma:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 3000, seed=951, lfo=0.08, depth=0.4) * 0.008
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((174.6, 0.5), (261.6, 0.35), (329.6, 0.25), (440, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.97], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        # denting kaca lembut tiap frasa selesai
        n = int(2.0 * SR); uu = np.arange(n) / SR
        f = (1046.5, 1174.7, 1318.5, 1568)[i % 4]
        ding = (np.sin(2 * np.pi * f * uu) + 0.3 * np.sin(2 * np.pi * f * 2.76 * uu)) * np.exp(-uu * 2.2) * 0.022
        place(s, np.stack([ding, ding], 1).astype(np.float32), e + 0.1, 1.0, pan=(-0.5, -0.15, 0.15, 0.5)[i % 4])
        place(s, sfx("drop", 952 + i), st + 0.5, 0.05)
    place(s, sfx("sparkle", 959), SEQ[-1][1] + 0.6, 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Hilangnya Nikmat 🌱
Seri Dzikir Harian #95

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}، {PH[3][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}, {PH[3][2]}."

📖 Dalil
Dari 'Abdullah bin 'Umar radhiyallahu 'anhuma, di antara doa Rasulullah shallallahu 'alaihi wa sallam adalah doa ini. (HR. Muslim no. 2739)

Nikmat sehat, iman, keluarga, dan rezeki bisa berubah kapan saja. Syukuri dan mohon Allah menjaganya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaberlindung #zawalinimatik #syukurnikmat #doanabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 95", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Berlindung dari", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Hilangnya Nikmat", "serif", 112, INK, weight=600), W / 2, 460)
    paste(im, text_img("min zawaali ni‘matik", "hand", 62, ACC), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
