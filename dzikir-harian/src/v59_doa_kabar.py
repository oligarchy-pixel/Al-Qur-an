"""59 · Pujian saat kabar gembira & saat kabar tak menyenangkan (HR. Ibnu Majah 3803). Gaya: amplop & perangko — surat dibuka bergantian."""
from common import *

NAME = "59_doa_saat_kabar_gembira_dan_tidak_menyenangkan"
INK = (62, 50, 44); GREEN = (54, 136, 88); BLUE = (64, 96, 150); RED = (188, 62, 50); BG = (232, 224, 208)
PH = [("الْحَمْدُ لِلَّهِ الَّذِي بِنِعْمَتِهِ تَتِمُّ الصَّالِحَاتُ", "Alhamdulillaahil ladzii bini‘matihi tatimmush shaalihaat",
       "Segala puji bagi Allah yang dengan nikmat-Nya sempurnalah segala kebaikan", 70),
      ("الْحَمْدُ لِلَّهِ عَلَىٰ كُلِّ حَالٍ", "Alhamdulillaahi ‘alaa kulli haal", "Segala puji bagi Allah dalam setiap keadaan", 94)]
NEWS = ["Lulus ujian!", "Rencana tertunda…", "Diterima bekerja!", "Badan sedang sakit…", "Bayi lahir sehat!", "Barang hilang…"]
T_CUE = (4.6, 9.0)
SEQ, t1 = seq(["surur", "kullihal"] * 3, 10.2, 2.6)
T_MSG = (t1 + 1.7, t1 + 6.4)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
EC = (540, 1260); EW, EH = 640, 400


def stage(i, t):
    """keadaan surat ke-i: kedatangan, buka tutup, kartu naik, cap, terbang ke tumpukan."""
    s, e, nm = SEQ[i]
    return dict(arr=ease(lin(t, s - 0.9, s - 0.2)), flap=ease(lin(t, s - 0.2, s + 0.3)), card=back_out(lin(t, s + 0.2, s + 0.9)),
                stamp=lin(t, s + 1.0, s + 1.25), away=ease(lin(t, e + 0.8, e + 1.6)))


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W // 3, H // 3, 30, 3, 591)
    bg = np.array(BG, np.float32)[None, None] * (0.95 + 0.08 * n[..., None])
    im = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    for y in range(740, H, 46):
        for x in range((y // 46 % 2) * 23, W, 46): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(170, 150, 120, 70))
    _c["bg"] = im
    # perangko
    def pstamp(col):
        S = 2; w, h = 92, 110
        st = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rectangle((0, 0, w * S, h * S), fill=(252, 248, 238, 255))
        for k in range(0, w * S, 12 * S): sd.ellipse((k - 4 * S, -4 * S, k + 4 * S, 4 * S), fill=(0, 0, 0, 0)); sd.ellipse((k - 4 * S, h * S - 4 * S, k + 4 * S, h * S + 4 * S), fill=(0, 0, 0, 0))
        for k in range(0, h * S, 12 * S): sd.ellipse((-4 * S, k - 4 * S, 4 * S, k + 4 * S), fill=(0, 0, 0, 0)); sd.ellipse((w * S - 4 * S, k - 4 * S, w * S + 4 * S, k + 4 * S), fill=(0, 0, 0, 0))
        sd.rectangle((10 * S, 10 * S, (w - 10) * S, (h - 10) * S), fill=col + (255,))
        sd.ellipse((26 * S, 26 * S, 66 * S, 66 * S), fill=(252, 240, 200, 255)); sd.ellipse((36 * S, 22 * S, 72 * S, 60 * S), fill=col + (255,))
        sd.polygon([(30 * S, 84 * S), (46 * S, 70 * S), (62 * S, 84 * S)], fill=(252, 240, 200, 255))
        return st.resize((w, h), Image.LANCZOS)
    _c["pst"] = [pstamp(GREEN), pstamp(BLUE)]
    def cap(txt, col):
        S = 2; r = 92
        im = Image.new("RGBA", (r * 2 * S, r * 2 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.ellipse((4 * S, 4 * S, (2 * r - 4) * S, (2 * r - 4) * S), outline=col + (230,), width=6 * S)
        d.ellipse((18 * S, 18 * S, (2 * r - 18) * S, (2 * r - 18) * S), outline=col + (230,), width=3 * S)
        im = im.resize((2 * r, 2 * r), Image.LANCZOS)
        lab = text_img(txt, "amiri_b", 42, col + (240,))
        im.alpha_composite(lab, (r - lab.width // 2, r - lab.height // 2))
        # tekstur tinta cap tidak rata
        a = np.asarray(im).copy(); g = np.random.default_rng(len(txt)).random(a.shape[:2]) > 0.18
        a[..., 3] = (a[..., 3] * g).astype(np.uint8)
        return Image.fromarray(a)
    _c["cap"] = [cap("الحمد لله", GREEN), cap("على كل حال", BLUE)]
    return _c


def envelope(c, x, y, sc, rot, flap, card_k, card_img, good, a=1.0):
    S = 1; w, h = int(EW), int(EH)
    pad = 360
    lay = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ox, oy = pad, pad
    paper = (246, 238, 222)
    d.rectangle((ox + 8, oy + 14, ox + w + 8, oy + h + 14), fill=(60, 40, 20, 50))
    d.rectangle((ox, oy, ox + w, oy + h), fill=tuple(int(v * 0.92) for v in paper) + (255,))
    fh = h * 0.55 * (1 - 2 * flap) if flap < 0.5 else -h * 0.55 * (2 * flap - 1)
    if flap >= 0.5:
        d.polygon([(ox, oy), (ox + w, oy), (ox + w / 2, oy + fh)], fill=tuple(int(v * 0.86) for v in paper) + (255,), outline=(150, 130, 100, 255))
    if card_k > 0 and card_img is not None:
        cy = oy + h * 0.55 - card_k * h * 0.98
        lay.alpha_composite(card_img, (int(ox + w / 2 - card_img.width / 2), int(cy)))
    d.polygon([(ox, oy + h), (ox, oy + h * 0.3), (ox + w / 2, oy + h * 0.68), (ox + w, oy + h * 0.3), (ox + w, oy + h)], fill=paper + (255,), outline=(170, 150, 120, 255))
    # garis airmail
    for k in range(0, w, 40):
        cc = RED if (k // 40) % 2 == 0 else BLUE
        d.polygon([(ox + k, oy + h), (ox + k + 20, oy + h), (ox + k + 32, oy + h - 12), (ox + k + 12, oy + h - 12)], fill=cc + (255,))
    if flap < 0.5:
        d.polygon([(ox, oy), (ox + w, oy), (ox + w / 2, oy + fh)], fill=tuple(int(v * 0.96) for v in paper) + (255,), outline=(150, 130, 100, 255))
        if flap < 0.1:
            d.ellipse((ox + w / 2 - 26, oy + fh - 30, ox + w / 2 + 26, oy + fh + 22), fill=RED + (255,))
    A = assets()
    lay.alpha_composite(A["pst"][0 if good else 1], (ox + w - 120, oy + h - 140))
    paste(c, lay.rotate(rot, Image.BICUBIC), x, y, a, sc)


def card(i, sk):
    A = assets(); good = i % 2 == 0
    w, h = 540, 340
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=(255, 252, 244, 255), outline=(200, 180, 150, 255), width=2)
    col = GREEN if good else BLUE
    d.rounded_rectangle((30, 26, 30 + (250 if good else 320), 70), 22, fill=col + (255,))
    tag = text_img("KABAR GEMBIRA" if good else "KABAR KURANG BAIK", "sans", 22, (255, 255, 255), weight=800, track=3)
    im.alpha_composite(tag, (30 + ((250 if good else 320) - tag.width) // 2, 48 - tag.height // 2))
    msg = text_img(NEWS[i], "hand", 62, INK)
    im.alpha_composite(msg, (40, 110))
    for k in range(3): d.line([(40, 210 + k * 34), (w - 40, 210 + k * 34)], fill=(200, 190, 175, 255), width=2)
    if sk > 0:
        cp = A["cap"][0 if good else 1]
        s = 1.6 - 0.6 * ease(sk)
        cp2 = cp.resize((int(cp.width * s), int(cp.height * s)), Image.LANCZOS).rotate(-12 if good else 10, Image.BICUBIC, expand=True)
        if sk < 1:
            a = np.asarray(cp2).copy(); a[..., 3] = (a[..., 3] * sk).astype(np.uint8); cp2 = Image.fromarray(a)
        im.alpha_composite(cp2, (int(w - 115 - cp2.width / 2), int(245 - cp2.height / 2)))
    return im


def frame(t):
    A = assets()
    cov = FLAGS["cover"]
    c = A["bg"].copy()
    # tumpukan surat yang sudah dibaca
    done = [0, 0] if not cov else [2, 2]
    if not cov:
        for i in range(6):
            if stage(i, t)["away"] >= 1: done[i % 2] += 1
    for side in (0, 1):
        for k in range(done[side]):
            px = 210 if side == 0 else 870; py = 1720 - k * 26
            envelope(c, px, py, 0.32, (-8 + k * 5) if side == 0 else (8 - k * 5), 0, 0, None, side == 0)
        if done[side] or cov:
            paste(c, text_img("gembira" if side == 0 else "kurang menyenangkan", "hand", 38, GREEN if side == 0 else BLUE), 210 if side == 0 else 870, 1820, 1)
    if cov:
        envelope(c, EC[0], EC[1], 1.0, -3, 1.0, 1.0, card(0, 1.0), True)
    else:
        for i in range(6):
            st = stage(i, t)
            if st["arr"] <= 0 or st["away"] >= 1: continue
            good = i % 2 == 0
            x = EC[0] + (1 - st["arr"]) * 900; y = EC[1]
            sc = 1.0; rot = (1 - st["arr"]) * -10 + (-2 if good else 2)
            if st["away"] > 0:
                tx = 210 if good else 870; ty = 1720 - (done[i % 2]) * 26
                x = mix_f(x, tx, st["away"]); y = mix_f(y, ty, st["away"]); sc = 1 - 0.68 * st["away"]
            cimg = card(i, clamp(st["stamp"])) if st["card"] > 0 else None
            envelope(c, x, y, sc, rot, st["flap"], clamp(st["card"], 0, 1.1) * (1 - st["away"]), cimg, good)
    card_intro(c, t, 59, "Saat Kabar Datang", "Gembira atau tidak, tetap memuji Allah", INK, GREEN, y=360)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Hidup selalu membawa kabar…", "serif", 60, INK, weight=500), W / 2, 300, a)
        paste(c, text_img("ada yang menggembirakan, ada yang tidak", "hand", 54, GREEN), W / 2, 395, a)
        show_seq(c, t, SEQ, PH * 3, 320, INK, GREEN, t1 + 0.1)
        rnd = sum(t >= SEQ[i][0] for i in (0, 2, 4))
        if SEQ[0][0] - 0.3 < t < t1 + 1.5:
            counter_dots(c, rnd, 3, 660, GREEN)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Senang atau susah,", "serif", 72, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("Alhamdulillah selalu", "serif", 72, GREEN, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 246, 236), 248)
    card_text(c, t, *T_FAD, "Rasulullah shallallahu ‘alaihi wa sallam apabila melihat sesuatu yang beliau sukai, beliau mengucapkan: “Alhamdulillaahil ladzii bini‘matihi tatimmush shaalihaat.” Dan apabila melihat sesuatu yang tidak beliau sukai, beliau mengucapkan: “Alhamdulillaahi ‘alaa kulli haal.”",
              "HR. IBNU MAJAH NO. 3803 · HASAN", INK, GREEN, y=880, size=44, label="DALIL", says="‘Aisyah radhiyallahu ‘anha berkata:")
    card_outro(c, t, *T_OUT, INK, GREEN, dy=-260)
    watermark(c, col=INK)
    return c


def mix_f(a, b, k):
    return a + (b - a) * k


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 200, 2200, seed=591, lfo=0.04, depth=0.2) * 0.01
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((146.8, 0.5), (185, 0.3), (220, 0.3), (293.7, 0.1))) * 0.02 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        place(s, sfx("whoosh", 590 + i), st - 0.9, 0.08, pan=0.5)
        place(s, sfx("paper", 590 + i), st - 0.15, 0.16)
        place(s, sfx("thump", 590 + i), st + 1.05, 0.22)
        place(s, sfx("paper", 600 + i), e + 0.9, 0.08, pan=-0.4 if i % 2 == 0 else 0.4)
    place(s, sfx("sparkle", 609), T_MSG[0], 0.22)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.1)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Pujian Saat Mendapat Kabar Gembira & Kabar Tidak Menyenangkan ✉️
Seri Dzikir Harian #59

😊 Saat mendapat kabar / melihat hal yang menyenangkan:
{PH[0][0]}
{PH[0][1]}
"{PH[0][2]}"

😔 Saat mendapat kabar / melihat hal yang tidak disukai:
{PH[1][0]}
{PH[1][1]}
"{PH[1][2]}"

📖 Dalil
'Aisyah radhiyallahu 'anha berkata: Rasulullah shallallahu 'alaihi wa sallam apabila melihat sesuatu yang beliau sukai, beliau mengucapkan: "Alhamdulillaahil ladzii bini'matihi tatimmush shaalihaat." Dan apabila melihat sesuatu yang tidak beliau sukai, beliau mengucapkan: "Alhamdulillaahi 'alaa kulli haal." (HR. Ibnu Majah no. 3803, hasan)

Seorang mukmin itu menakjubkan: saat lapang ia bersyukur, saat sempit ia bersabar 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#alhamdulillah #alhamdulillahalakullihal #kabargembira #bersyukur #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 59", "sans", 32, GREEN, weight=700, track=7), W / 2, 220)
    paste(im, text_img("Saat Kabar", "serif", 128, INK, weight=600), W / 2, 350)
    paste(im, text_img("Datang", "serif", 128, INK, weight=600), W / 2, 478)
    paste(im, text_img("gembira atau tidak · tetap Alhamdulillah", "sans", 36, GREEN, weight=600), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
