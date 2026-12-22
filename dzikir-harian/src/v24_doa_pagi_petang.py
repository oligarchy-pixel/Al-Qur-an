"""24 · Allahumma bika ashbahna / amsaina (HR. Tirmidzi 3391, Abu Dawud 5068). Gaya: ilustrasi flat, roda langit matahari-bulan dalam bingkai bundar."""
from common import *

NAME = "24_allahumma_bika_ashbahna"
CREAM = (248, 240, 224); GOLD = (240, 196, 110); BG = (18, 24, 40)
PP = [("اللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا", "Allaahumma bika ashbahnaa, wa bika amsainaa", "Ya Allah, dengan-Mu kami memasuki pagi, dan dengan-Mu kami memasuki petang", 70),
      ("وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ النُّشُورُ", "Wa bika nahyaa, wa bika namuutu, wa ilaikan nusyuur", "dengan-Mu kami hidup, dengan-Mu kami mati, dan kepada-Mu kami dibangkitkan", 70)]
PS = [("اللَّهُمَّ بِكَ أَمْسَيْنَا، وَبِكَ أَصْبَحْنَا", "Allaahumma bika amsainaa, wa bika ashbahnaa", "Ya Allah, dengan-Mu kami memasuki petang, dan dengan-Mu kami memasuki pagi", 70),
      ("وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ الْمَصِيرُ", "Wa bika nahyaa, wa bika namuutu, wa ilaikal mashiir", "dengan-Mu kami hidup, dengan-Mu kami mati, dan kepada-Mu tempat kembali", 70)]
SEQ_P, t1 = seq(["pagi1", "pagi2", "pagi1", "pagi2"], 6.2, 1.5)
T_TURN = (t1 + 0.2, t1 + 4.6)
SEQ_S, t2 = seq(["petang1", "petang2", "petang1", "petang2"], T_TURN[1] + 0.6, 1.5)
T_FAD = (t2 + 0.2, t2 + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY, R = W / 2, 820, 390
HZ = 900                      # garis cakrawala
WCX, WCY, WR = CX, 1010, 330  # roda langit


def sun_angle(t):
    if FLAGS["cover"]: return math.radians(232)
    a = 165 + 75 * ease(lin(t, 3.6, SEQ_P[1][0] + 1.0))
    a += 140 * ease(lin(t, *T_TURN))
    return math.radians(a)


def eve_k(t):
    if FLAGS["cover"]: return 0.0
    return ease(lin(t, T_TURN[0] + 0.6, T_TURN[1]))


def morn_k(t):
    return 1.0 if FLAGS["cover"] else ease(lin(t, 3.6, SEQ_P[0][0] + 2.0))


_c = {}
def assets():
    if _c: return _c
    S = 2
    m = Image.new("L", (W * S, H * S), 0)
    ImageDraw.Draw(m).ellipse(((CX - R) * S, (CY - R) * S, (CX + R) * S, (CY + R) * S), fill=255)
    _c["mask"] = m.resize((W, H), Image.LANCZOS)
    _c["sky_n"] = vgrad(W, H, [(0, (14, 18, 46)), (0.4, (40, 36, 90)), (0.48, (90, 60, 110)), (1, (20, 20, 40))])
    _c["sky_m"] = vgrad(W, H, [(0, (120, 180, 230)), (0.38, (190, 220, 240)), (0.47, (255, 214, 170)), (1, (255, 230, 190))])
    _c["sky_e"] = vgrad(W, H, [(0, (40, 40, 100)), (0.36, (150, 90, 140)), (0.47, (255, 150, 110)), (1, (255, 190, 140))])
    # bukit berlapis (bentuk) — warna diisi per fase
    hills = []
    for i, (yb, amp, fr, ph) in enumerate([(HZ - 30, 50, 2.3, 0.4), (HZ + 30, 40, 3.1, 1.9), (HZ + 110, 34, 2.0, 3.3), (HZ + 200, 26, 3.7, 0.7)]):
        hm = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(hm)
        pts = [(x * S, (yb - amp * (0.6 * math.sin(x / W * fr * math.pi + ph) + 0.4 * math.sin(x / W * fr * 2.7 * math.pi + ph * 2))) * S) for x in range(0, W + 10, 10)]
        d.polygon(pts + [(W * S, H * S), (0, H * S)], fill=255)
        if i == 1:   # siluet kubah & menara kecil
            bx = 640
            yb2 = yb - amp * 0.2
            d.ellipse(((bx - 46) * S, (yb2 - 70) * S, (bx + 46) * S, (yb2 + 20) * S), fill=255)
            d.rectangle(((bx - 46) * S, (yb2 - 26) * S, (bx + 46) * S, (yb2 + 40) * S), fill=255)
            d.rectangle(((bx + 70) * S, (yb2 - 120) * S, (bx + 82) * S, (yb2 + 40) * S), fill=255)
            d.polygon([((bx + 70) * S, (yb2 - 120) * S), ((bx + 82) * S, (yb2 - 120) * S), ((bx + 76) * S, (yb2 - 146) * S)], fill=255)
        hills.append(hm.resize((W, H), Image.LANCZOS))
    _c["hills"] = hills
    _c["hill_m"] = [(120, 170, 120), (86, 140, 100), (60, 112, 86), (40, 86, 70)]
    _c["hill_e"] = [(120, 80, 120), (90, 60, 104), (64, 44, 86), (42, 30, 64)]
    _c["hill_n"] = [(40, 46, 80), (30, 36, 66), (22, 28, 54), (14, 20, 40)]
    rng = np.random.default_rng(24)
    _c["stars"] = [(rng.uniform(CX - R, CX + R), rng.uniform(CY - R, HZ - 40), rng.uniform(1, 2.4), rng.uniform(0, 6)) for _ in range(60)]
    # bingkai luar: cincin + jarum jam
    fr = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
    for rr, wd, al in ((R + 6, 6, 255), (R + 28, 2, 150), (R + 70, 1, 70)):
        d.ellipse(((CX - rr) * S, (CY - rr) * S, (CX + rr) * S, (CY + rr) * S), outline=GOLD + (al,), width=wd * S)
    for k in range(48):
        a = k / 48 * 2 * math.pi
        r1, r2 = R + 36, R + (56 if k % 4 == 0 else 46)
        d.line([((CX + r1 * math.cos(a)) * S, (CY + r1 * math.sin(a)) * S), ((CX + r2 * math.cos(a)) * S, (CY + r2 * math.sin(a)) * S)], fill=GOLD + (200 if k % 4 == 0 else 110,), width=(3 if k % 4 == 0 else 2) * S)
    _c["ring"] = fr.resize((W, H), Image.LANCZOS)
    # bulan sabit
    Rm, SS = 46, 4
    mm = Image.new("L", (Rm * 2 * SS, Rm * 2 * SS), 0); d = ImageDraw.Draw(mm)
    d.ellipse((0, 0, Rm * 2 * SS - 1, Rm * 2 * SS - 1), fill=255)
    d.ellipse((int(Rm * 0.6 * SS), -int(Rm * 0.2 * SS), int(Rm * 2.5 * SS), int(Rm * 1.7 * SS)), fill=0)
    mm = mm.resize((Rm * 2, Rm * 2), Image.LANCZOS)
    moon = Image.new("RGBA", mm.size, (252, 240, 205, 0)); moon.putalpha(mm)
    _c["moon"] = moon
    _c["sun"] = sphere(54, (255, 214, 120), spec=(255, 250, 220), gloss=6, ambient=0.85, rim=0.0)
    _c["bg"] = vgrad(W, H, [(0, (16, 22, 38)), (0.5, (22, 30, 50)), (1, (12, 16, 28))])
    return _c


def frame(t):
    A = assets()
    mk, ek = morn_k(t), eve_k(t)
    # langit: malam -> pagi -> petang
    sky = Image.blend(A["sky_n"], A["sky_m"], mk) if mk < 1 else A["sky_m"]
    if ek > 0: sky = Image.blend(sky, A["sky_e"], ek)
    if ek > 0.6: sky = Image.blend(sky, A["sky_n"], (ek - 0.6) / 0.4 * 0.55)
    scene = sky.copy()
    d = ImageDraw.Draw(scene, "RGBA")
    sa = max(1 - mk, (ek - 0.6) / 0.4 * 0.8 if ek > 0.6 else 0)
    for x, y, r, ph in A["stars"]:
        v = 0.6 + 0.4 * math.sin(t * 1.3 + ph)
        if sa > 0: d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 250, 230, int(220 * sa * v)))
    ang = sun_angle(t)
    sx, sy = WCX + WR * math.cos(ang), WCY + WR * math.sin(ang)
    paste(scene, radial_glow(220, (255, 220, 150, 120), 1.6), sx, sy)
    paste(scene, A["sun"], sx, sy)
    ma = ang + math.radians(230)
    mx, my = WCX + WR * math.cos(ma), WCY + WR * math.sin(ma)
    paste(scene, radial_glow(140, (210, 220, 255, 80), 1.6), mx, my)
    paste(scene, A["moon"], mx, my)
    # bukit
    for i, hm in enumerate(A["hills"]):
        col = mix(A["hill_n"][i], A["hill_m"][i], mk)
        if ek > 0: col = mix(col, A["hill_e"][i], min(1, ek * 1.4))
        if ek > 0.7: col = mix(col, A["hill_n"][i], (ek - 0.7) / 0.3 * 0.6)
        lay = Image.new("RGBA", (W, H), col + (0,)); lay.putalpha(hm)
        scene.alpha_composite(lay)
    # lampu rumah di petang
    if ek > 0.5:
        d = ImageDraw.Draw(scene, "RGBA")
        for j, (x, y) in enumerate([(300, HZ + 70), (360, HZ + 84), (460, HZ + 150), (700, HZ + 160), (780, HZ + 60), (560, HZ + 230), (620, HZ + 236)]):
            d.rectangle((x - 4, y - 5, x + 4, y + 5), fill=(255, 210, 130, int(230 * (ek - 0.5) * 2)))
    c = A["bg"].copy()
    gl = mix((255, 200, 140), (255, 150, 120), ek)
    paste(c, radial_glow(R + 160, gl + (40,), 1.6), CX, CY)
    scene.putalpha(A["mask"])
    c.alpha_composite(scene)
    c.alpha_composite(A["ring"])
    # penanda PAGI / PETANG pada cincin
    for lbl, a0, on in (("PAGI", 215, 1 - ek), ("PETANG", 325, ek)):
        a = math.radians(a0)
        paste(c, text_img(lbl, "sans", 26, GOLD, weight=700, track=4), CX + (R + 100) * math.cos(a), CY + (R + 100) * math.sin(a), 0.35 + 0.65 * on)

    card_intro(c, t, 24, "Doa Pagi & Petang", "Menitipkan hidup dan mati kepada Allah", CREAM, GOLD, y=1530)
    if not FLAGS["cover"]:
        a = window(t, SEQ_P[0][0] - 0.8, t1 + 0.2, 0.5, 0.5)
        paste(c, text_img("DIBACA DI PAGI HARI", "sans", 34, GOLD, weight=700, track=8), W / 2, 170, a)
        a = window(t, SEQ_S[0][0] - 0.8, t2 + 0.2, 0.5, 0.5)
        paste(c, text_img("DIBACA DI PETANG HARI", "sans", 34, GOLD, weight=700, track=8), W / 2, 170, a)
        show_seq(c, t, SEQ_P, PP + PP, 1430, CREAM, GOLD, t1 + 0.2, shadow=3)
        show_seq(c, t, SEQ_S, PS + PS, 1430, CREAM, GOLD, t2 + 0.2, shadow=3)
        for SQ in (SEQ_P, SEQ_S):
            paste(c, text_img("Ulangi bersama", "hand", 44, GOLD), W / 2, 1320, window(t, SQ[2][0] - 0.3, SQ[3][1] + 0.4, 0.4, 0.4))
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 300, W - 60, 1520), BG, 232)
    card_text(c, t, *T_FAD, "“Apabila kalian memasuki pagi, ucapkanlah: Allaahumma bika ashbahnaa, wa bika amsainaa, wa bika nahyaa, wa bika namuutu, wa ilaikan nusyuur. Dan apabila memasuki petang, ucapkanlah: Allaahumma bika amsainaa, wa bika ashbahnaa, wa bika nahyaa, wa bika namuutu, wa ilaikal mashiir.”",
              "HR. TIRMIDZI NO. 3391 · ABU DAWUD NO. 5068", CREAM, GOLD, y=930, size=40, label="DALIL")
    card_outro(c, t, *T_OUT, CREAM, GOLD, dy=620)
    watermark(c)
    return c


def audio():
    x = noise_bed(DUR, 150, 900, seed=241, lfo=0.05, depth=0.3) * 0.03
    tt = np.arange(len(x)) / SR
    kb = np.clip((tt - 4) / 3, 0, 1) * (1 - np.clip((tt - T_TURN[0]) / 3, 0, 1))
    x += noise_bed(DUR, 2500, 7000, seed=242, lfo=0.5, depth=0.8) * (0.012 * kb)[:, None]
    s = np.zeros_like(x)
    rng = np.random.default_rng(7)
    t0 = 5.0
    while t0 < T_TURN[0]:          # kicau burung pagi
        m = int(0.16 * SR); u = np.arange(m) / SR
        f = 2800 + 1200 * np.sin(np.pi * u / u[-1]) + rng.uniform(-400, 400)
        ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * u / u[-1]) ** 2
        place(s, np.stack([ch, ch], 1).astype(np.float32), t0, 0.06, pan=rng.uniform(-0.7, 0.7)); t0 += rng.uniform(1.4, 3.5)
    cr = np.sin(2 * np.pi * 4200 * tt) * (np.sin(2 * np.pi * 26 * tt) > 0.6) * (np.sin(2 * np.pi * 0.6 * tt) > 0.1)
    ke = np.clip((tt - T_TURN[1] + 1) / 3, 0, 1)
    x += np.stack([cr, np.roll(cr, 700)], 1).astype(np.float32) * (ke * 0.005)[:, None]
    place(s, sfx("whoosh", 3), T_TURN[0] + 0.4, 0.18)
    place(s, sfx("sparkle", 1), 4.2, 0.2); place(s, sfx("sparkle", 2), T_TURN[1] - 0.3, 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    ev = [(st, nm) for st, e, nm in SEQ_P + SEQ_S]
    return master(fade_audio(with_voice(reverb(x, 1.8, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Pagi & Petang: Allaahumma Bika Ashbahnaa 🌅🌙
Seri Dzikir Harian #24

Pagi hari:
{PP[0][0]}، {PP[1][0]}
{PP[0][1]}, {PP[1][1]}.
Artinya: "{PP[0][2]}, {PP[1][2]}."

Petang hari:
{PS[0][0]}، {PS[1][0]}
{PS[0][1]}, {PS[1][1]}.
Artinya: "{PS[0][2]}, {PS[1][2]}."

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam mengajarkan: "Apabila kalian memasuki pagi, ucapkanlah: Allaahumma bika ashbahnaa, wa bika amsainaa, wa bika nahyaa, wa bika namuutu, wa ilaikan nusyuur. Dan apabila memasuki petang, ucapkanlah: Allaahumma bika amsainaa, wa bika ashbahnaa, wa bika nahyaa, wa bika namuutu, wa ilaikal mashiir." (HR. Tirmidzi no. 3391, Abu Dawud no. 5068)

Satu doa singkat untuk membuka pagi dan menutup hari 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#dzikirpagi #dzikirpetang #doapagi #dzikir #dzikirharian #amalanharian #sunnah #muslim #islam #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 24", "sans", 32, GOLD, weight=700, track=7), W / 2, 130)
    paste(im, text_img("Doa Pagi & Petang", "serif", 100, CREAM, weight=600, shadow=6), W / 2, 250)
    paste(im, text_img("اللَّهُمَّ بِكَ أَصْبَحْنَا وَبِكَ أَمْسَيْنَا", "amiri_b", 74, CREAM, shadow=6), W / 2, 1470)
    paste(im, text_img("Allaahumma bika ashbahnaa", "serif", 50, GOLD, weight=600), W / 2, 1600)
    paste(im, text_img("hidup & mati kita bersama Allah", "sans", 36, CREAM, weight=500), W / 2, 1690)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
