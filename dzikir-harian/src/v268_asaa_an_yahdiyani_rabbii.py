"""268 · “Wadzkur rabbaka idzaa nasiita, wa qul ‘asaa an yahdiyani rabbii li-aqraba min haadzaa rasyadaa” (QS. Al-Kahfi: 24) — dzikir ketika lupa mengucapkan in syaa Allah, memohon petunjuk yang lebih dekat kepada kebenaran.
Gaya: astrolab kuningan — piringan berukir rasi bintang berputar perlahan, jarum penunjuk (alidade) bergeser mencari arah hingga mengunci pada satu bintang terang; navigasi menuju petunjuk yang lebih lurus."""
from rich3 import *

NAME = "268_asaa_an_yahdiyani_rabbii"
INK = (244, 232, 204); ACC = (232, 186, 96); BG = (22, 28, 40)
PH = [("وَاذْكُرْ رَبَّكَ إِذَا نَسِيتَ", "Wadzkur rabbaka idzaa nasiita", "Dan ingatlah Rabbmu jika engkau lupa", 108),
      ("وَقُلْ عَسَىٰ أَنْ يَهْدِيَنِ رَبِّي لِأَقْرَبَ مِنْ هَٰذَا رَشَدًا", "wa qul ‘asaa an yahdiyani rabbii li-aqraba min haadzaa rasyadaa", "dan katakanlah: Mudah-mudahan Rabbku memberiku petunjuk yang lebih dekat kebenarannya daripada ini", 70)]
REPS = 5
E = dict(no=268, title="Petunjuk yang Lebih Dekat", sub="Adab berencana: in syaa Allah dan memohon petunjuk",
         story=[("Kaum Quraisy bertanya kepada Rasulullah shallallahu ‘alaihi wa sallam", "tentang Ashabul Kahfi, ruh, dan Dzulqarnain."),
                ("Beliau menjawab: “Besok akan aku kabarkan,”", "tanpa mengucapkan in syaa Allah… lalu wahyu tertunda."),
                ("Allah pun mengajarkan: jangan berkata “aku akan melakukannya besok”", "kecuali dengan in syaa Allah — dan ingatlah Rabbmu jika lupa.")],
         words=[("وَاذْكُرْ", "dan ingatlah"), ("نَسِيتَ", "engkau lupa"), ("عَسَىٰ", "mudah-mudahan"),
                ("يَهْدِيَنِ", "memberiku petunjuk"), ("لِأَقْرَبَ", "kepada yang lebih dekat"), ("رَشَدًا", "kebenaran, petunjuk lurus")],
         tips=["Ucapkan in syaa Allah saat berencana", "Jika lupa, segera ingat Allah",
               "Rencana kita terbatas, ilmu Allah meliputi", "Mintalah jalan yang lebih lurus dari sekarang",
               "Jangan merasa sudah paling benar", "Setiap hari ada petunjuk yang lebih dekat"],
         msg=("Kompas hati selalu bisa dikalibrasi;", "mintalah arah yang lebih dekat kepada-Nya"),
         dalil="Allah Ta’ala berfirman: “Dan jangan sekali-kali kamu mengatakan tentang sesuatu: Sesungguhnya aku akan mengerjakan itu besok pagi, kecuali (dengan menyebut): In syaa Allah. Dan ingatlah Rabbmu jika kamu lupa dan katakanlah: Mudah-mudahan Rabbku akan memberiku petunjuk kepada yang lebih dekat kebenarannya daripada ini.”",
         src="QS. AL-KAHFI: 23–24", says="", dsize=40,
         virt=[("Dan kamu tidak dapat menghendaki (menempuh jalan itu) kecuali bila dikehendaki Allah.", "QS. AL-INSAN: 30"),
               ("Orang-orang yang bersungguh-sungguh di jalan Kami, sungguh akan Kami tunjukkan kepada mereka jalan-jalan Kami.", "QS. AL-‘ANKABUT: 69")],
         when=[("SAAT BERENCANA", "Mengiringi rencana dengan in syaa Allah"),
               ("SAAT TERINGAT LUPA", "Segera berdzikir kepada Allah"),
               ("SAAT MENCARI JALAN KELUAR", "Memohon petunjuk yang lebih tepat")],
         points=["In syaa Allah adalah pengakuan bahwa segala sesuatu bergantung kehendak-Nya.",
                 "Lupa diobati dengan dzikir — segera kembali mengingat Allah.",
                 "Doa ini menumbuhkan kerendahan hati untuk terus memperbaiki arah."],
         reflect="Rencana apa yang kuucapkan hari ini tanpa in syaa Allah?",
         panel=(20, 26, 38, 244), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
CX, CY, R = W / 2, 1250, 400
rng = np.random.default_rng(2681)
STARS = [(rng.uniform(0, math.tau), rng.uniform(0.25, 0.85), rng.uniform(4, 9)) for _ in range(26)]
TARGET = 1.95  # sudut bintang tujuan
_c = {}


def assets():
    if _c: return _c
    n = value_noise(W, H, 90, 3, 2682)
    arr = np.array(BG)[None, None] * (0.85 + 0.3 * n[..., None])
    bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # badan astrolab (mater)
    d.ellipse((CX - R - 40, CY - R - 40, CX + R + 40, CY + R + 40), fill=(150, 112, 50))
    d.ellipse((CX - R - 24, CY - R - 24, CX + R + 24, CY + R + 24), fill=(196, 152, 72))
    d.ellipse((CX - R, CY - R, CX + R, CY + R), fill=(40, 46, 66))
    for k in range(72):
        a = k * math.tau / 72
        r0 = R + (2 if k % 6 else -10)
        d.line([(CX + math.cos(a) * r0, CY + math.sin(a) * r0), (CX + math.cos(a) * (R + 22), CY + math.sin(a) * (R + 22))], fill=(110, 80, 36), width=3 if k % 6 == 0 else 1)
    # gantungan atas
    d.ellipse((CX - 40, CY - R - 110, CX + 40, CY - R - 30), outline=(196, 152, 72), width=14)
    for k in range(1, 4):
        d.ellipse((CX - R * k / 4, CY - R * k / 4, CX + R * k / 4, CY + R * k / 4), outline=(80, 90, 120), width=2)
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.9 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    d = ImageDraw.Draw(c)
    rot = tt * 0.05
    # rete: lingkar ekliptika & jaring bintang (berputar)
    lay = layer(); dl = ImageDraw.Draw(lay)
    ex, ey = CX + math.cos(rot) * 90, CY + math.sin(rot) * 90
    dl.ellipse((ex - 250, ey - 250, ex + 250, ey + 250), outline=(214, 170, 84, 255), width=8)
    for k, (a, rr, sz) in enumerate(STARS):
        x = CX + math.cos(a + rot) * R * rr; y = CY + math.sin(a + rot) * R * rr
        dl.line([(CX + math.cos(a + rot) * 40, CY + math.sin(a + rot) * 40), (x, y)], fill=(196, 152, 72, 110), width=2)
        dl.polygon([(x, y - sz * 2), (x + sz * 0.8, y), (x, y + sz * 0.8), (x - sz * 0.8, y)], fill=(236, 196, 110, 255))
    c.alpha_composite(lay)
    # bintang tujuan (terang) — ikut berputar
    ta = TARGET + rot
    tx, ty = CX + math.cos(ta) * R * 0.78, CY + math.sin(ta) * R * 0.78
    lock = clamp((P - 0.1) / 0.75)
    paste(c, radial_glow(90, (255, 240, 190, 230), 1.4), tx, ty, 0.5 + 0.5 * lock)
    d = ImageDraw.Draw(c)
    sz = 16 + 6 * lock
    d.polygon([(tx, ty - sz * 2), (tx + sz * 0.7, ty - sz * 0.5), (tx + sz * 2, ty), (tx + sz * 0.7, ty + sz * 0.5), (tx, ty + sz * 2), (tx - sz * 0.7, ty + sz * 0.5), (tx - sz * 2, ty), (tx - sz * 0.7, ty - sz * 0.5)], fill=(255, 246, 210))
    # alidade: mencari, lalu mengunci ke bintang tujuan
    search = ta + (1 - ease(lock)) * (1.6 * math.sin(tt * 0.35) + 1.2)
    for s in (0, math.pi):
        a = search + s
        d.polygon([(CX + math.cos(a) * (R + 30), CY + math.sin(a) * (R + 30)), (CX + math.cos(a + 0.05) * 60, CY + math.sin(a + 0.05) * 60),
                   (CX + math.cos(a - 0.05) * 60, CY + math.sin(a - 0.05) * 60)], fill=(226, 184, 96))
    d.ellipse((CX - 26, CY - 26, CX + 26, CY + 26), fill=(170, 128, 56)); d.ellipse((CX - 10, CY - 10, CX + 10, CY + 10), fill=(250, 220, 150))
    top = vgrad(W, 770, [(0, BG + (255,)), (0.85, BG + (230,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2680, ((55, 0.4), (82.4, 0.3), (110, 0.2), (164.8, 0.05)), ("tick", "sparkle"), rv=(2.2, 0.28))


CAPTION = make_caption2(E, "🧭", PH,
    "Dan ingatlah Rabbmu jika engkau lupa, dan katakanlah: Mudah-mudahan Rabbku memberiku petunjuk kepada yang lebih dekat kebenarannya daripada ini.",
    "Allah Ta'ala berfirman: \"Dan jangan sekali-kali kamu mengatakan tentang sesuatu: Sesungguhnya aku akan mengerjakan itu besok pagi, kecuali (dengan menyebut): In syaa Allah. Dan ingatlah Rabbmu jika kamu lupa dan katakanlah: Mudah-mudahan Rabbku akan memberiku petunjuk kepada yang lebih dekat kebenarannya daripada ini.\" (QS. Al-Kahfi: 23-24)",
    "#insyaallah #alkahfi #petunjuk #ayatquran #dzikirharian")


def cover(im):
    std_cover(im, BG, 268, "Petunjuk yang", "Lebih Dekat", "‘asaa an yahdiyani rabbii", INK, ACC, 130, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
