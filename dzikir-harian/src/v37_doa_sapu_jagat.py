"""37 · Doa sapu jagat (QS Al-Baqarah 201; HR. Bukhari 6389, Muslim 2690). Gaya: kosmik — planet dunia, cahaya akhirat, dan perisai dari api."""
from common import *

NAME = "37_doa_sapu_jagat"
SKY0 = (8, 8, 30); SKY1 = (34, 18, 60); LIGHT = (236, 240, 255); GOLD = (246, 208, 120); CYAN = (150, 230, 255)
PH = [("اللَّهُمَّ رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً", "Allaahumma rabbanaa aatinaa fid dunyaa hasanah", "Ya Allah, Tuhan kami, berilah kami kebaikan di dunia", 70),
      ("وَفِي الْآخِرَةِ حَسَنَةً", "wa fil aakhirati hasanah", "dan kebaikan di akhirat", 76),
      ("وَقِنَا عَذَابَ النَّارِ", "wa qinaa ‘adzaaban naar", "dan lindungilah kami dari azab neraka", 76),
      ("رَبَّنَا آتِنَا فِي الدُّنْيَا حَسَنَةً، وَفِي الْآخِرَةِ حَسَنَةً، وَقِنَا عَذَابَ النَّارِ",
       "Rabbanaa aatinaa fid dunyaa hasanah, wa fil aakhirati hasanah, wa qinaa ‘adzaaban naar",
       "Ya Tuhan kami, berilah kami kebaikan di dunia dan kebaikan di akhirat, dan lindungilah kami dari azab neraka", 58)]
SEQ, t1 = seq(["sapu1", "sapu2", "sapu3", "sapu", "sapu"], 5.2, 1.8)
PHS = [PH[0], PH[1], PH[2], PH[3], PH[3]]
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
P1 = (W / 2, 930, 200)     # planet dunia
P2 = (W / 2, 1400, 140)    # cahaya akhirat
SHY = 1660                 # garis perisai


def k_on(i):
    if FLAGS["cover"]: return 1.0
    return lambda t: ease(lin(t, SEQ[i][0], SEQ[i][0] + 1.4))


_c = {}
def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = yy / H
    sky = np.zeros((H, W, 3), np.float32)
    for ch in range(3): sky[..., ch] = SKY0[ch] * (1 - v) + SKY1[ch] * v
    neb = value_noise(W, H, 260, 4, seed=37)
    sky += (np.clip(neb - 0.5, 0, 1) * 70)[..., None] * np.array([0.6, 0.3, 1.0])
    _c["sky"] = Image.fromarray(sky.clip(0, 255).astype(np.uint8)).convert("RGBA")
    rng = np.random.default_rng(37)
    _c["stars"] = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0.6, 2.2), rng.uniform(0, 6.28)) for _ in range(260)]
    # peta permukaan planet (equirectangular)
    MW, MH = 1024, 512
    m = value_noise(MW, MH, 70, 5, seed=371)
    m = (m + np.roll(m, MW // 2, axis=1)[:, ::-1] * 0) # noise
    _c["map"] = m
    R = P1[2]; g = np.mgrid[-R:R, -R:R].astype(np.float32) / R
    ny, nx = g[0], g[1]
    rr = nx ** 2 + ny ** 2
    inside = rr < 1
    nz = np.sqrt(np.clip(1 - rr, 0, 1))
    _c["sph"] = (nx, ny, nz, inside, rr)
    # tekstur api
    _c["fire"] = value_noise(W, 900, 60, 4, seed=372)
    return _c


def planet(t, k):
    A = assets()
    nx, ny, nz, inside, rr = A["sph"]
    rot = t * 0.12
    lon = np.arctan2(nx, nz) + rot
    lat = np.arcsin(np.clip(ny, -1, 1))
    MW = A["map"].shape[1]; MH = A["map"].shape[0]
    u = ((lon / (2 * np.pi)) % 1.0 * (MW - 1)).astype(np.int32)
    vv = ((lat / np.pi + 0.5) * (MH - 1)).astype(np.int32)
    h = A["map"][vv, u]
    land = np.clip((h - 0.55) * 14, 0, 1)
    ocean = np.array([30, 96, 176], np.float32); landc = np.array([86, 168, 104], np.float32); ice = np.array([236, 244, 250], np.float32)
    col = ocean[None, None] * (1 - land[..., None]) + landc[None, None] * land[..., None]
    polar = np.clip((np.abs(ny) - 0.82) * 8, 0, 1)[..., None]
    L = np.array([-0.5, -0.55, 0.67]); L = L / np.linalg.norm(L)
    sh = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    col = col * (0.18 + 0.95 * sh[..., None])
    gray = col.mean(-1, keepdims=True)
    col = gray * (1 - (0.3 + 0.7 * k)) + col * (0.3 + 0.7 * k)
    col *= 0.45 + 0.55 * k
    rim = np.clip((rr - 0.8) / 0.2, 0, 1) ** 2
    col += rim[..., None] * np.array([90, 160, 255]) * (0.3 + 0.7 * k)
    a = np.clip((1 - rr) * P1[2] * 0.8, 0, 1) * 255
    img = np.dstack([col.clip(0, 255), a]).astype(np.uint8)
    return Image.fromarray(img)


def frame(t):
    A = assets()
    c = A["sky"].copy()
    cov = FLAGS["cover"]
    k1 = 1.0 if cov else ease(lin(t, SEQ[0][0], SEQ[0][0] + 1.6))
    k2 = 1.0 if cov else ease(lin(t, SEQ[1][0], SEQ[1][0] + 1.4))
    k3 = 1.0 if cov else ease(lin(t, SEQ[2][0], SEQ[2][0] + 1.2))
    d = ImageDraw.Draw(c, "RGBA")
    for x, y, r, ph in A["stars"]:
        a = int(120 + 120 * math.sin(t * 1.3 + ph))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, max(0, a)))
    # garis orbit penghubung
    for j in range(16):
        y = P1[1] + P1[2] + 30 + j * ((P2[1] - P2[2] - 30) - (P1[1] + P1[2] + 30)) / 15
        d.ellipse((W / 2 - 3, y - 3, W / 2 + 3, y + 3), fill=LIGHT + (int(50 + 120 * k2),))
    # api di bawah
    fire = A["fire"]
    off = int(t * 90) % 600
    band = fire[off:off + 300] if off + 300 <= 900 else fire[300:600]
    hgt = 300
    yy = np.linspace(0, 1, hgt)[:, None]
    inten = np.clip(band * 1.6 - 0.35 - (1 - yy) * 0.9, 0, 1) * (1 - 0.82 * k3)
    fc = np.zeros((hgt, W, 4), np.float32)
    fc[..., 0] = 255; fc[..., 1] = 80 + 140 * inten; fc[..., 2] = 30 * inten
    fc[..., 3] = inten * 230
    c.alpha_composite(Image.fromarray(fc.astype(np.uint8)), (0, H - hgt))
    # perisai
    if k3 > 0:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        w2 = 560 * ease_out(k3)
        sd.arc((W / 2 - w2, SHY - 120, W / 2 + w2, SHY + 260), 190, 350, fill=CYAN + (230,), width=8)
        glow = sh.filter(ImageFilter.GaussianBlur(14))
        c.alpha_composite(glow); c.alpha_composite(glow); c.alpha_composite(sh)
    # cahaya akhirat
    x2, y2, r2 = P2
    paste(c, radial_glow(int(r2 * 2.6), GOLD + (int(40 + 180 * k2),), 1.3), x2, y2, 1)
    orb = Image.new("RGBA", (r2 * 4, r2 * 4), (0, 0, 0, 0)); od = ImageDraw.Draw(orb)
    od.ellipse((0, 0, r2 * 4 - 1, r2 * 4 - 1), fill=(255, 255, 255, 255))
    orb = orb.resize((r2 * 2, r2 * 2), Image.LANCZOS)
    g = np.mgrid[-r2:r2, -r2:r2].astype(np.float32) / r2
    q = np.sqrt(g[0] ** 2 + g[1] ** 2)
    lo = np.array(mix((50, 42, 40), (214, 150, 60), k2), np.float32); hi = np.array(mix((80, 70, 60), (255, 248, 220), k2), np.float32)
    oc = hi * (1 - q[..., None] ** 1.6) + lo * q[..., None] ** 1.6
    oa = np.dstack([oc.clip(0, 255), np.asarray(orb.getchannel("A"), np.float32)]).astype(np.uint8)
    orb = Image.fromarray(oa)
    c.alpha_composite(orb, (int(x2 - r2), int(y2 - r2)))
    paste(c, radial_glow(int(r2 * 1.7), (255, 255, 240, int(220 * k2)), 1.8), x2, y2, 1)
    d = ImageDraw.Draw(c, "RGBA")
    for i in range(14):   # taman cahaya kecil di dalam
        a = i * 2.4 + t * 0.4
        rr = r2 * (0.25 + 0.6 * ((i * 0.37) % 1))
        px, py = x2 + rr * math.cos(a), y2 + rr * math.sin(a) * 0.6
        s = 3 + (i % 3)
        d.ellipse((px - s, py - s, px + s, py + s), fill=GOLD + (int(220 * k2 * (0.5 + 0.5 * math.sin(t * 2 + i))),))
    # planet dunia
    x1, y1, r1 = P1
    paste(c, radial_glow(int(r1 * 2.7), (110, 170, 255, int(30 + 110 * k1)), 1.4), x1, y1, 1)
    pl = planet(t, k1)
    c.alpha_composite(pl, (int(x1 - r1), int(y1 - r1)))
    # label
    for (x, y, r), lab, k in ((P1, "DUNIA", k1), (P2, "AKHIRAT", k2)):
        paste(c, text_img(lab, "sans", 26, LIGHT, weight=700, track=8), x + r + 40, y, 0.4 + 0.6 * k, anchor="l")
    paste(c, text_img("NERAKA", "sans", 22, (255, 190, 160), weight=700, track=8), W / 2, H - 120, 0.0 if cov else 0.7 * (1 - k3))
    card_intro(c, t, 37, "Doa Sapu Jagat", "Doa yang paling sering dibaca Nabi", LIGHT, GOLD, y=320)
    if not cov:
        show_seq(c, t, SEQ, PHS, 300, LIGHT, GOLD, t1 + 0.1)
        counter_dots(c, sum(t >= s for s, e, n in SEQ[3:]), 2, 520, GOLD) if SEQ[3][0] - 0.3 < t < t1 + 0.1 else None
        paste(c, text_img("Ulangi bersama", "hand", 46, GOLD), W / 2, 130, window(t, SEQ[3][0] - 0.3, t1 + 0.1, 0.4, 0.4))
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Satu doa", "serif", 70, LIGHT, weight=600), W / 2, 260, a)
            paste(c, text_img("untuk seluruh kebaikan", "serif", 64, GOLD, weight=600), W / 2, 350, a)
            paste(c, text_img("dunia & akhirat", "serif", 64, GOLD, weight=600), W / 2, 430, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 220, W - 60, 1560), SKY0, 245)
    card_text(c, t, *T_FAD, "“Doa yang paling banyak dibaca oleh Nabi shallallahu ‘alaihi wa sallam adalah: Allaahumma rabbanaa aatinaa fid dunyaa hasanah, wa fil aakhirati hasanah, wa qinaa ‘adzaaban naar.”",
              "HR. BUKHARI NO. 6389 · MUSLIM NO. 2690", LIGHT, GOLD, y=880, size=46, label="DALIL", says="Anas bin Malik radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, LIGHT, GOLD, dy=-260)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 80, 700, seed=371, lfo=0.04, depth=0.4) * 0.04
    m = int(DUR * SR); u = np.arange(m) / SR
    pad = sum(np.sin(2 * np.pi * f * u + np.sin(u * 0.2 * (i + 1))) * a for i, (f, a) in enumerate(((110, 0.5), (164.8, 0.35), (220, 0.25), (329.6, 0.12))))
    pad *= 0.03 * (0.6 + 0.4 * np.sin(2 * np.pi * u / 14) ** 2)
    x += np.stack([pad, pad * 0.95], 1).astype(np.float32)
    s = np.zeros_like(x)
    place(s, sfx("sparkle", 1), SEQ[0][0], 0.25)
    place(s, sfx("sparkle", 2), SEQ[1][0], 0.3)
    place(s, sfx("whoosh", 3), SEQ[2][0], 0.25)
    place(s, sfx("thump", 1), SEQ[2][0] + 0.3, 0.2)
    place(s, sfx("sparkle", 4), T_MSG[0], 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.3), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Sapu Jagat — Doa yang Paling Sering Dibaca Nabi 🌍✨
Seri Dzikir Harian #37

{PH[0][0]}، {PH[1][0]}، {PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "Ya Allah, Tuhan kami, berilah kami kebaikan di dunia dan kebaikan di akhirat, dan lindungilah kami dari azab neraka." (QS. Al-Baqarah: 201)

📖 Dalil
Anas bin Malik radhiyallahu 'anhu berkata: "Doa yang paling banyak dibaca oleh Nabi shallallahu 'alaihi wa sallam adalah: Allaahumma rabbanaa aatinaa fid dunyaa hasanah, wa fil aakhirati hasanah, wa qinaa 'adzaaban naar." (HR. Bukhari no. 6389, Muslim no. 2690)

Pendek, ringkas, tapi mencakup seluruh kebaikan. Jadikan doa harian di setiap sujud dan akhir shalat 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doasapujagat #rabbanaatina #doaharian #doamustajab #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 37", "sans", 32, GOLD, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Sapu Jagat", "serif", 124, LIGHT, weight=600), W / 2, 340)
    paste(im, text_img("kebaikan dunia & akhirat", "sans", 44, GOLD, weight=600), W / 2, 460)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
