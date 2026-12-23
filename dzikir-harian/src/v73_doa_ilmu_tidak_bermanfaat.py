"""73 · Berlindung dari ilmu yang tidak bermanfaat (HR. Muslim 2722). Gaya: terminal komputer retro (layar CRT fosfor hijau)."""
from common import *
from PIL import ImageChops

NAME = "73_berlindung_dari_ilmu_tidak_bermanfaat"
INK = (190, 255, 200); ACC = (110, 255, 150); DIM = (40, 120, 60); BG = (8, 18, 12)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ عِلْمٍ لَا يَنْفَعُ", "Allaahumma innii a‘uudzu bika min ‘ilmin laa yanfa‘", "Ya Allah, aku berlindung kepada-Mu dari ilmu yang tidak bermanfaat", 78),
      ("وَمِنْ قَلْبٍ لَا يَخْشَعُ", "wa min qalbin laa yakhsya‘", "dari hati yang tidak khusyuk", 100),
      ("وَمِنْ نَفْسٍ لَا تَشْبَعُ", "wa min nafsin laa tasyba‘", "dari jiwa yang tidak pernah puas", 100),
      ("وَمِنْ دَعْوَةٍ لَا يُسْتَجَابُ لَهَا", "wa min da‘watin laa yustajaabu lahaa", "dan dari doa yang tidak dikabulkan", 92)]
LINES = ["ilmu_yang_tidak_bermanfaat", "hati_yang_tidak_khusyuk", "jiwa_yang_tidak_puas", "doa_yang_tidak_dikabulkan"]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=1.4) for p in PH] * 2, 10.0, 1.4)
T_MSG = (t1 + 0.1, t1 + 4.8)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
SX0, SY0, SX1, SY1 = 90, 760, 990, 1640


_c = {}
def assets():
    if _c: return _c
    # bodi monitor krem
    im = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    g = np.linspace(0, 1, H)[:, None, None]
    bg = np.array((26, 30, 28)) * (1 - g) + np.array((14, 16, 16)) * g
    im = Image.fromarray(np.broadcast_to(bg, (H, W, 3)).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 700, W - 40, 1740), 60, fill=(214, 204, 178))
    d.rounded_rectangle((60, 720, W - 60, 1720), 50, fill=(226, 218, 194))
    d.rounded_rectangle((SX0 - 20, SY0 - 20, SX1 + 20, SY1 + 20), 40, fill=(70, 66, 58))
    for k in range(6): d.rectangle((760 + k * 26, 1680, 776 + k * 26, 1700), fill=(190, 180, 156))
    d.ellipse((150, 1672, 180, 1702), fill=(120, 200, 120))
    d.rectangle((300, 1740, W - 300, 1800), fill=(196, 186, 160))
    d.rounded_rectangle((180, 1800, W - 180, 1860), 20, fill=(214, 204, 178))
    _c["bg"] = im
    # garis scan & vignette layar
    sw, sh = SX1 - SX0, SY1 - SY0
    a = np.zeros((sh, sw), np.float32); a[::4] = 0.28
    yy, xx = np.mgrid[0:sh, 0:sw]; r = np.sqrt(((xx - sw / 2) / (sw / 2)) ** 2 + ((yy - sh / 2) / (sh / 2)) ** 2)
    vig = np.clip((r - 0.7) * 1.4, 0, 1)
    ov = np.zeros((sh, sw, 4), np.uint8); ov[..., 3] = (np.maximum(a, vig) * 255).astype(np.uint8)
    _c["scan"] = Image.fromarray(ov)
    m = Image.new("L", (sw, sh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, sw, sh), 36, fill=255)
    _c["mask"] = m
    return _c


def typed(s, t, t0, cps=26):
    n = int(max(0, t - t0) * cps)
    return s[:n], n < len(s)


def screen(t, cov):
    sw, sh = SX1 - SX0, SY1 - SY0
    scr = Image.new("RGBA", (sw, sh), BG + (255,))
    d = ImageDraw.Draw(scr)
    f = font("mono", 34); fb = font("mono", 38)
    y = 40
    head = "PERLINDUNGAN.SYS  v1.0"
    d.text((40, y), head, font=fb, fill=ACC); y += 60
    d.text((40, y), "-" * 40, font=f, fill=DIM); y += 50
    t_boot = 4.0 if not cov else -99
    l1, _ = typed("> memulai doa perlindungan...", t, t_boot)
    d.text((40, y), l1, font=f, fill=INK); y += 56
    for i, ln in enumerate(LINES):
        if cov:
            st = -99; st2 = -99
        else:
            st = SEQ[i][0] - 0.3; st2 = SEQ[i + 4][0] - 0.3
        if t < st: break
        txt, going = typed(f"> blokir {ln}", t, st)
        d.text((40, y), txt, font=f, fill=INK)
        # progress bar putaran 1 & 2
        bar_k = 1.0 if cov else 0.5 * clamp((t - st) / (SEQ[i][1] - SEQ[i][0] + 0.4)) + 0.5 * clamp((t - st2) / (SEQ[i + 4][1] - SEQ[i + 4][0] + 0.4))
        y2 = y + 46
        d.rectangle((60, y2, 60 + 520, y2 + 26), outline=DIM, width=2)
        d.rectangle((64, y2 + 4, 64 + int(512 * bar_k), y2 + 22), fill=ACC)
        stat = "[ AMAN ]" if bar_k >= 1 else f"{int(bar_k * 100):3d}%"
        d.text((640, y2 - 8), stat, font=f, fill=ACC if bar_k >= 1 else INK)
        y += 112
    done = cov or t > SEQ[-1][1] + 0.4
    if done:
        y += 10
        d.text((40, y), "-" * 40, font=f, fill=DIM); y += 46
        txt, _ = typed("> status: dalam perlindungan Allah", t, -99 if cov else SEQ[-1][1] + 0.4)
        d.text((40, y), txt, font=f, fill=ACC); y += 50
    # kursor berkedip
    if int(t * 2) % 2 == 0:
        d.rectangle((40, y + 8, 60, y + 40), fill=INK)
    # glow fosfor
    glow = scr.filter(ImageFilter.GaussianBlur(6))
    out = Image.new("RGBA", (sw, sh), BG + (255,))
    out = Image.blend(out, glow, 0.6); out.alpha_composite(scr, (0, 0)) if False else None
    out = ImageChops.screen(glow.convert("RGB"), scr.convert("RGB")).convert("RGBA")
    out.alpha_composite(assets()["scan"])
    # flicker halus
    if not cov:
        fl = 0.96 + 0.04 * math.sin(t * 50)
        out = Image.eval(out.convert("RGB"), lambda v: int(v * fl)).convert("RGBA")
    out.putalpha(assets()["mask"])
    return out


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    c.alpha_composite(screen(t, cov), (SX0, SY0))
    paste(c, radial_glow(500, (90, 255, 140, 30), 1.4), (SX0 + SX1) / 2, (SY0 + SY1) / 2, 1)
    card_intro(c, t, 73, "Berlindung dari Ilmu", "yang tidak bermanfaat", INK, ACC, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Banyak ilmu belum tentu berkah…", "serif", 60, INK, weight=500), W / 2, 280, a)
        paste(c, text_img("mohonlah perlindungan dari 4 hal", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 320, INK, ACC, t1 + 0.1, shadow=1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            n = sum(t >= s for s, e, _ in SEQ)
            paste(c, text_img(f"BACAAN {1 if n <= 4 else 2} DARI 2", "sans", 24, ACC, weight=800, track=6), W / 2, 640, 0.85)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Ilmu yang bermanfaat", "serif", 70, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("melahirkan khusyuk & qana‘ah", "serif", 62, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (8, 20, 12), 248)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam biasa berdoa: “Allaahumma innii a‘uudzu bika min ‘ilmin laa yanfa‘, wa min qalbin laa yakhsya‘, wa min nafsin laa tasyba‘, wa min da‘watin laa yustajaabu lahaa.”",
              "HR. MUSLIM NO. 2722", INK, ACC, y=880, size=46, label="DALIL", says="Zaid bin Arqam radhiyallahu ‘anhu berkata:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    hum = (np.sin(2 * np.pi * 60 * u) * 0.004 + np.sin(2 * np.pi * 15734 * u) * 0.0015).astype(np.float32)  # dengung CRT
    x = np.stack([hum, hum], 1) + noise_bed(DUR, 200, 1500, seed=731, lfo=0.05, depth=0.2) * 0.006
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (196, 0.3), (261.6, 0.2))) * 0.016 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    # ketikan keyboard saat baris diketik
    starts = [4.0] + [SEQ[i][0] - 0.3 for i in range(4)] + [SEQ[-1][1] + 0.4]
    lens = [29, 32, 30, 27, 33, 36]
    for j, (st, L) in enumerate(zip(starts, lens)):
        for k in range(L):
            place(s, sfx("tick", 7300 + j * 50 + k), st + k / 26, 0.05, pan=0.2 * math.sin(k))
    for i, (st, e, n) in enumerate(SEQ):
        place(s, sfx("pop", 735 + i), e + 0.4, 0.07)
    place(s, sfx("sparkle", 739), SEQ[-1][1] + 0.5, 0.2)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.0, 0.12), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Berlindung dari Ilmu yang Tidak Bermanfaat 💻
Seri Dzikir Harian #73

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}
{PH[3][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}, {PH[3][2]}."

📖 Dalil
Zaid bin Arqam radhiyallahu 'anhu berkata: Rasulullah shallallahu 'alaihi wa sallam biasa berdoa dengan doa ini. (HR. Muslim no. 2722)

Cocok dibaca para penuntut ilmu, sebelum belajar dan sesudahnya 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doailmu #ilmubermanfaat #penuntutilmu #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 73", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Berlindung dari", "serif", 112, INK, weight=600), W / 2, 335)
    paste(im, text_img("Ilmu Tak Bermanfaat", "serif", 100, INK, weight=600), W / 2, 455)
    paste(im, text_img("doa 4 perlindungan · HR. Muslim", "hand", 54, ACC), W / 2, 580)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
