"""207 · “Allaahumma innii a‘uudzu bika an usyrika bika wa ana a‘lam, wa astaghfiruka limaa laa a‘lam” (HR. Bukhari dalam Al-Adab Al-Mufrad no. 716, shahih).
Gaya: batu hitam di malam gelap disinari bulan — seekor semut hitam merayap nyaris tak terlihat; sebuah kaca pembesar mengikutinya dan memperlihatkannya dengan jelas."""
from common import *
from rich2 import *

NAME = "207_auudzu_bika_an_usyrika_bika"
INK = (230, 228, 222); ACC = (220, 180, 110); BG = (18, 18, 22)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ أَنْ أُشْرِكَ بِكَ وَأَنَا أَعْلَمُ", "Allaahumma innii a‘uudzu bika an usyrika bika wa ana a‘lam", "Ya Allah, aku berlindung kepada-Mu dari menyekutukan-Mu sedang aku mengetahuinya", 70),
      ("وَأَسْتَغْفِرُكَ لِمَا لَا أَعْلَمُ", "wa astaghfiruka limaa laa a‘lam", "dan aku memohon ampun kepada-Mu atas apa yang tidak aku ketahui", 96)]
REPS = 4
E = dict(no=207, title="Lebih Samar dari Langkah Semut", sub="Doa perlindungan dari syirik yang tersembunyi",
         story=[("Rasulullah memperingatkan Abu Bakar tentang syirik", "yang lebih samar daripada rayapan semut…"),
                ("Bayangkan semut hitam di atas batu hitam,", "di malam yang gelap gulita"),
                ("Abu Bakar bertanya, “Bagaimana kami selamat darinya?”", "Beliau pun mengajarkan doa ini")],
         words=[("أَعُوذُ", "aku berlindung"), ("أُشْرِكَ", "aku menyekutukan"), ("أَعْلَمُ", "aku mengetahui"),
                ("أَسْتَغْفِرُكَ", "aku memohon ampun"), ("لَا أَعْلَمُ", "tidak aku ketahui")],
         tips=["Untuk siapa sebenarnya amalku hari ini?", "Riya’ sering datang tanpa terasa",
               "Bergantung pada sebab, lupa pada Yang Menciptakan sebab", "Mohon ampun atas dosa yang tak kusadari",
               "Ikhlaskan, lalu serahkan kepada Allah"],
         msg=("Yang paling berbahaya", "adalah dosa yang tidak terasa"),
         dalil="“Syirik di tengah kalian lebih samar daripada rayapan semut. Maukah aku tunjukkan kepadamu sesuatu yang jika engkau mengucapkannya, Allah akan menghilangkan darimu syirik kecil dan besarnya? Ucapkanlah: ‘Allaahumma innii a‘uudzu bika an usyrika bika wa ana a‘lam, wa astaghfiruka limaa laa a‘lam.’”",
         src="AL-ADAB AL-MUFRAD NO. 716 · SHAHIH", says="Rasulullah shallallahu ‘alaihi wa sallam bersabda kepada Abu Bakar:", dsize=38,
         virt=[("Dihilangkan darinya syirik kecil dan syirik besar.", "AL-ADAB AL-MUFRAD NO. 716"),
               ("Rasulullah paling mengkhawatirkan syirik kecil (riya’) atas umatnya.", "HR. AHMAD NO. 23630")],
         when=[("PAGI & PETANG", "Sebagian ulama menganjurkannya tiga kali"),
               ("SEBELUM BERAMAL", "Untuk menjaga keikhlasan niat"),
               ("SAAT DIPUJI", "Ketika muncul rasa bangga atas amal")],
         points=["Syirik bukan hanya menyembah berhala; riya’ pun termasuk.",
                 "Tidak merasa aman dari dosa yang tersembunyi.",
                 "Istighfar menutupi kekurangan yang tak kita sadari."],
         reflect="Adakah amal yang kulakukan agar dilihat dan dipuji manusia?",
         panel=(16, 16, 20, 244), dot_y=700, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 2, 3, 3)
DUR = T["DUR"]
LR = 170   # jari-jari lensa

_c = {}
def ant_sprite(s=1.0):
    im = Image.new("RGBA", (int(60 * s), int(40 * s)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = (14, 12, 12)
    for cx, r in ((14, 7), (28, 5), (44, 9)):
        d.ellipse(((cx - r) * s, (20 - r * 0.8) * s, (cx + r) * s, (20 + r * 0.8) * s), fill=col)
    for k in range(3):
        x = (24 + k * 5) * s
        d.line([(x, 20 * s), (x - 6 * s, 6 * s)], fill=col, width=max(1, int(1.5 * s)))
        d.line([(x, 20 * s), (x - 6 * s, 34 * s)], fill=col, width=max(1, int(1.5 * s)))
    d.line([(8 * s, 16 * s), (1 * s, 6 * s)], fill=col, width=max(1, int(1.2 * s)))
    return im


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (14, 14, 20)), (0.55, (22, 22, 30)), (1, (10, 10, 12))])
    n = value_noise(W, 960, 90, 3, 2071)
    rock = np.clip(28 + 26 * n, 0, 255).astype(np.uint8)
    R = Image.fromarray(np.stack([rock, rock, rock + 2, np.full_like(rock, 255)], -1))
    m = Image.new("L", (W, 960), 0); ImageDraw.Draw(m).polygon([(0, 120), (240, 40), (560, 60), (860, 20), (W, 90), (W, 960), (0, 960)], fill=255)
    bg.paste(R, (0, 960), m)
    d = ImageDraw.Draw(bg)
    d.ellipse((800, 820, 880, 900), fill=(230, 226, 210)); d.ellipse((822, 812, 902, 892), fill=(18, 18, 26))
    _c["bg"] = bg
    _c["ant"] = ant_sprite(1.0)
    return _c


def ant_pos(t):
    x = 540 + 300 * math.sin(t * 0.13) + 60 * math.sin(t * 0.41)
    y = 1380 + 180 * math.sin(t * 0.09 + 1) + 40 * math.cos(t * 0.37)
    dx = 300 * 0.13 * math.cos(t * 0.13) + 60 * 0.41 * math.cos(t * 0.41)
    dy = 180 * 0.09 * math.cos(t * 0.09 + 1) - 40 * 0.37 * math.sin(t * 0.37)
    return x, y, math.degrees(math.atan2(-dy, dx))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    tt = 30.0 if cov else t
    ax, ay, ang = ant_pos(tt)
    antim = A["ant"].rotate(ang + 180, expand=True, resample=Image.BICUBIC)
    c.alpha_composite(antim, (int(ax - antim.width / 2), int(ay - antim.height / 2)))
    # lensa mengikuti semut dengan sedikit tertinggal
    lx, ly, _ = ant_pos(tt - 0.3)
    k = 2.6
    box = (int(lx - LR / k), int(ly - LR / k), int(lx + LR / k), int(ly + LR / k))
    crop = c.crop(box).resize((2 * LR, 2 * LR), Image.BICUBIC)
    arr = np.asarray(crop, np.float32); arr[..., :3] = np.clip(arr[..., :3] * 2.3 + 30, 0, 255)
    crop = Image.fromarray(arr.astype(np.uint8))
    m = Image.new("L", (2 * LR, 2 * LR), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * LR - 1, 2 * LR - 1), fill=255)
    paste(c, radial_glow(LR + 60, (255, 240, 200, 50), 2), lx, ly)
    c.paste(crop, (int(lx - LR), int(ly - LR)), m)
    d = ImageDraw.Draw(c)
    d.ellipse((lx - LR, ly - LR, lx + LR, ly + LR), outline=(200, 170, 110), width=12)
    d.arc((lx - LR + 26, ly - LR + 26, lx + LR - 26, ly + LR - 26), 200, 250, fill=(255, 255, 255, 120), width=6)
    hx, hy = lx + LR * 0.7, ly + LR * 0.7
    d.line([(hx, hy), (hx + 150, hy + 150)], fill=(90, 60, 40), width=30)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((65.4, 0.4), (98, 0.3), (123.5, 0.2), (196, 0.05)), 0.011, (2000, 6000, 0.003), 2072)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick", 2073 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    rich_sfx2(s, T, E, 2090)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "🐜", PH,
    "Ya Allah, aku berlindung kepada-Mu dari menyekutukan-Mu sedang aku mengetahuinya, dan aku memohon ampun kepada-Mu atas apa yang tidak aku ketahui.",
    "Rasulullah shallallahu 'alaihi wa sallam bersabda kepada Abu Bakar: \"Syirik di tengah kalian lebih samar daripada rayapan semut. Maukah aku tunjukkan kepadamu sesuatu yang jika engkau mengucapkannya, Allah akan menghilangkan darimu syirik kecil dan besarnya? Ucapkanlah: (doa ini).\" (Al-Adab Al-Mufrad no. 716, shahih)",
    "#doaterhindarsyirik #riya #ikhlas #tauhid #doaabubakar")


def cover(im):
    std_cover(im, BG, 207, "Lebih Samar dari", "Langkah Semut", "a‘uudzu bika an usyrika bika wa ana a‘lam", INK, ACC, 112, 124)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
