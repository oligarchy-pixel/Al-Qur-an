"""63 · Doa saat mendengar ayam berkokok (HR. Bukhari 3303, Muslim 2729). Gaya: cetak cukil kayu (linocut) — desa saat fajar."""
from common import *
from PIL import ImageChops

NAME = "63_doa_mendengar_ayam_berkokok"
PAPER = (240, 230, 208); INK = (28, 24, 22); RED = (196, 54, 40)
PH = [("اللَّهُمَّ إِنِّي أَسْأَلُكَ مِنْ فَضْلِكَ", "Allaahumma innii as-aluka min fadhlik", "Ya Allah, sungguh aku memohon karunia-Mu", 92)]
T_CUE = (4.6, 9.6)
SEQ, t1 = seq(["fadhl"] * 3, 10.4, 3.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 13.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
RC = (300, 1430)  # posisi ayam jantan di pagar


def crow(t):
    """0..1 kuat kokok (ayam berkokok tepat sebelum tiap doa)."""
    if FLAGS["cover"]: return 1.0
    v = 0
    for s, e, n in SEQ:
        v = max(v, window(t, s - 1.3, s - 0.1, 0.2, 0.3))
    return v


def rooster(c, x, y, s, open_k, col=INK):
    S = 3
    im = Image.new("RGBA", (int(320 * S), int(360 * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def P(pts): return [(px * S, py * S) for px, py in pts]
    # ekor bulu melengkung
    for k, (ang, L) in enumerate(((-150, 150), (-125, 165), (-100, 150), (-170, 120))):
        a = math.radians(ang)
        cx, cy = 110, 170
        pts = [(cx, cy)]
        for u in np.linspace(0, 1, 14):
            r = L * u; aa = a + 0.9 * u * u
            pts.append((cx + r * math.cos(aa) + 0, cy + r * math.sin(aa)))
        for u in np.linspace(1, 0, 14):
            r = L * u; aa = a + 0.9 * u * u - 0.18 * (1 - u) - 0.08
            pts.append((cx + r * math.cos(aa) + 8, cy + r * math.sin(aa) + 10))
        d.polygon(P(pts), fill=col + (255,))
    # badan
    d.ellipse(P([(90, 140, ), (250, 250)]), fill=col + (255,))
    d.polygon(P([(200, 160), (232, 70), (262, 70), (250, 190)]), fill=col + (255,))  # leher
    d.ellipse(P([(222, 46), (276, 96)]), fill=col + (255,))  # kepala
    # paruh (membuka saat berkokok)
    o = 10 * open_k
    d.polygon(P([(272, 66), (300, 70 - o * 0.6), (274, 74)]), fill=(214, 160, 60, 255))
    d.polygon(P([(272, 76), (298, 80 + o), (272, 82)]), fill=(214, 160, 60, 255))
    # jengger & gelambir merah
    for k in range(4):
        d.ellipse(P([(226 + k * 11, 30 - (k % 2) * 6), (244 + k * 11, 52)]), fill=RED + (255,))
    d.ellipse(P([(262, 84), (278, 108)]), fill=RED + (255,))
    # mata
    d.ellipse(P([(252, 60), (260, 68)]), fill=PAPER + (255,))
    # sayap: guratan putih (ukiran)
    for k in range(5):
        d.arc(P([(130 + k * 6, 160 + k * 8), (230 - k * 4, 240)]), 200, 340, fill=PAPER + (255,), width=2 * S)
    for k in range(6):
        d.line(P([(150 + k * 14, 150), (140 + k * 14, 175)]), fill=PAPER + (255,), width=2 * S)
    # kaki
    for lx in (165, 195):
        d.line(P([(lx, 240), (lx - 4, 300)]), fill=col + (255,), width=6 * S)
        for dx in (-16, 0, 16): d.line(P([(lx - 4, 300), (lx - 4 + dx, 312)]), fill=col + (255,), width=4 * S)
    im = im.resize((int(320 * s), int(360 * s)), Image.LANCZOS)
    c.alpha_composite(im, (int(x - im.width * 0.55), int(y - im.height * 0.93)))


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W // 3, H // 3, 40, 3, 631)
    pap = np.array(PAPER, np.float32)[None, None] * (0.95 + 0.07 * n[..., None])
    bg = Image.fromarray(pap.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(fg)
    # bukit berlapis dengan guratan cukil
    hills = [(1180, 60, 0.004, (66, 58, 52)), (1300, 70, 0.006, (44, 38, 34)), (1460, 50, 0.009, INK)]
    for i, (yb, amp, fr, col) in enumerate(hills):
        pts = [(x, yb + amp * math.sin(x * fr + i * 2) + 0.4 * amp * math.sin(x * fr * 2.7 + i)) for x in range(0, W + 20, 20)]
        d.polygon(pts + [(W, H), (0, H)], fill=col + (255,))
        rng = np.random.default_rng(632 + i)
        for k in range(160):
            x = rng.uniform(0, W); y0 = yb + amp * math.sin(x * fr + i * 2) + 0.4 * amp * math.sin(x * fr * 2.7 + i) + rng.uniform(14, 120)
            L = rng.uniform(20, 60)
            d.line([(x, y0), (x + L, y0 + rng.uniform(-4, 4))], fill=PAPER + (120 if i < 2 else 200,), width=2)
    # sawah: garis-garis perspektif ukiran
    rr = np.random.default_rng(639)
    for k in range(-8, 9):
        for y in range(1580, H, 14):
            u = (y - 1560) / (H - 1560); x = 540 + k * (24 + 200 * u)
            d.line([(x, y), (x + rr.uniform(-2, 2), y + 8)], fill=PAPER + (110,), width=2)
    # lumbung dengan atap
    bx, by = 760, 1470
    d.rectangle((bx - 120, by - 160, bx + 120, by), fill=RED + (255,))
    d.polygon([(bx - 150, by - 150), (bx, by - 270), (bx + 150, by - 150)], fill=INK + (255,))
    d.rectangle((bx - 40, by - 110, bx + 40, by), fill=INK + (255,))
    d.line([(bx - 40, by - 110), (bx + 40, by)], fill=PAPER + (255,), width=4); d.line([(bx + 40, by - 110), (bx - 40, by)], fill=PAPER + (255,), width=4)
    for k in range(6): d.line([(bx - 120 + k * 48, by - 160), (bx - 120 + k * 48, by)], fill=(150, 40, 30, 255), width=3)
    # pagar
    for x in range(60, 560, 70):
        d.polygon([(x, 1520), (x, 1400), (x + 14, 1385), (x + 28, 1400), (x + 28, 1520)], fill=INK + (255,))
    d.rectangle((40, 1425, 580, 1440), fill=INK + (255,)); d.rectangle((40, 1475, 580, 1490), fill=INK + (255,))
    _c["bg"] = bg; _c["fg"] = fg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    # matahari fajar dengan sinar cukil, naik perlahan
    rise = 1.0 if cov else ease(lin(t, 0.5, T_MSG[1]))
    sx, sy = 640, 1250 - 200 * rise
    sun = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sun)
    for i in range(36):
        a = i * math.pi / 18 + t * 0.05
        r0, r1 = 150, 330 + 40 * (i % 2)
        sd.polygon([(sx + r0 * math.cos(a - 0.03), sy + r0 * math.sin(a - 0.03)), (sx + r1 * math.cos(a), sy + r1 * math.sin(a)), (sx + r0 * math.cos(a + 0.03), sy + r0 * math.sin(a + 0.03))], fill=RED + (200,))
    sd.ellipse((sx - 130, sy - 130, sx + 130, sy + 130), fill=RED + (255,))
    for k in range(5): sd.arc((sx - 100 + k * 12, sy - 100 + k * 12, sx + 100 - k * 12, sy + 100 - k * 12), 200, 320, fill=PAPER + (160,), width=3)
    c = A["bg"].copy(); c.alpha_composite(sun); c.alpha_composite(A["fg"])
    d = ImageDraw.Draw(c)
    # burung-burung kecil
    for k in range(4):
        bx = (200 + k * 210 + t * 30) % (W + 100) - 50; by = 820 + 40 * k + 10 * math.sin(t + k)
        d.arc((bx - 18, by - 10, bx, by + 10), 200, 340, fill=INK + (255,), width=4); d.arc((bx, by - 10, bx + 18, by + 10), 200, 340, fill=INK + (255,), width=4)
    # ayam jantan
    ck = crow(t)
    rooster(c, RC[0], RC[1] - 20, 1.25 + 0.03 * ck, ck)
    if ck > 0.05:
        d = ImageDraw.Draw(c)
        hx, hy = RC[0] + 145, RC[1] - 370
        for k in range(3):
            r = 50 + k * 34 + 14 * math.sin(t * 9)
            d.arc((hx - r, hy - r, hx + r, hy + r), -40, 30, fill=INK + (int(255 * ck),), width=6)
        if not cov: paste(c, text_img("kukuruyuuuk!", "hand", 54, INK), hx + 160, hy - 120, ck)
    card_intro(c, t, 63, "Saat Mendengar Ayam Berkokok", "Ia melihat malaikat — mintalah karunia", INK, RED, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Ayam berkokok", "serif", 64, INK, weight=600), W / 2, 260, a)
        paste(c, text_img("karena ia melihat malaikat…", "hand", 58, RED), W / 2, 360, a)
        paste(c, text_img("maka mohonlah karunia Allah", "sans", 34, INK, weight=600), W / 2, 450, a * 0.9)
        show_seq(c, t, SEQ, PH * 3, 320, INK, RED, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            counter_dots(c, sum(t >= s for s, e, n in SEQ), 3, 600, RED)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Setiap kokok di pagi hari", "serif", 66, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("adalah pengingat untuk berdoa", "serif", 62, RED, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (246, 238, 220), 250)
    card_text(c, t, *T_FAD, "“Apabila kalian mendengar ayam jantan berkokok, mohonlah karunia kepada Allah, karena ia melihat malaikat. Dan apabila kalian mendengar keledai meringkik, berlindunglah kepada Allah dari setan, karena ia melihat setan.”",
              "HR. BUKHARI NO. 3303 · MUSLIM NO. 2729", INK, RED, y=880, size=46)
    card_outro(c, t, *T_OUT, INK, RED, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 300, 5000, seed=631, lfo=0.08, depth=0.3) * 0.012
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (220, 0.3), (293.7, 0.2))) * 0.018 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    # kokok sintetis: sapuan nada bergetar
    def cock(seed):
        L = int(1.1 * SR); tt = np.arange(L) / SR
        f = np.interp(tt, [0, 0.15, 0.35, 0.8, 1.1], [500, 900, 820, 760, 520])
        ph = 2 * np.pi * np.cumsum(f) / SR
        y = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * (1 + 0.4 * np.sin(2 * np.pi * 38 * tt))
        env = np.interp(tt, [0, 0.05, 0.3, 0.32, 0.4, 0.95, 1.1], [0, 1, 0.9, 0.5, 1, 0.8, 0])
        y = y * env * 0.25
        return np.stack([y, y], 1).astype(np.float32)
    for i, (st, e, n) in enumerate(SEQ):
        place(s, cock(i), st - 1.25, 0.35, pan=-0.4)
    for k in range(10):
        place(s, sfx("tick", 640 + k), 1 + k * 5.1, 0.03, pan=0.7)
    place(s, sfx("sparkle", 649), T_MSG[0], 0.18)
    place(s, sfx("paper"), T_FAD[0] - 0.2, 0.12)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.5, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Saat Mendengar Ayam Berkokok 🐓
Seri Dzikir Harian #63

{PH[0][0]}
{PH[0][1]}
"{PH[0][2]}"

📖 Dalil
Rasulullah shallallahu 'alaihi wa sallam bersabda: "Apabila kalian mendengar ayam jantan berkokok, mohonlah karunia kepada Allah, karena ia melihat malaikat. Dan apabila kalian mendengar keledai meringkik, berlindunglah kepada Allah dari setan, karena ia melihat setan." (HR. Bukhari no. 3303, Muslim no. 2729)

Hadits memerintahkan memohon karunia Allah; lafaz di atas adalah salah satu cara memohonnya. Jadikan kokok ayam di waktu fajar sebagai alarm untuk berdoa 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#ayamberkokok #doapagi #karuniaallah #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 63", "sans", 32, RED, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Saat Mendengar", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Ayam Berkokok", "serif", 112, INK, weight=600), W / 2, 455)
    paste(im, text_img("mohonlah karunia Allah", "hand", 58, RED), W / 2, 580)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
