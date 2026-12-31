"""393 · Puasa enam hari Syawal — “Man shaama ramadhaana tsumma atba‘ahu sittan min syawwaalin kaana kashiyaamid dahr” (HR. Muslim no. 1164).
Gaya: astrolab kuningan — piringan logam berukir dengan cincin derajat dan jarum rete yang berputar; tiga puluh fase bulan Ramadhan mengelilingi cincin luar dan menyala satu per satu, disusul enam bulan sabit Syawal di cincin dalam; ketika lengkap, jarum menunjuk tulisan “setahun penuh” dan piringan berkilau. Tanpa sosok manusia."""
from rich3 import *

NAME = "393_sittan_min_syawwaal"
INK = (240, 228, 200); ACC = (226, 180, 90); BG = (26, 22, 20)
PH = [("مَنْ صَامَ رَمَضَانَ ثُمَّ أَتْبَعَهُ سِتًّا مِنْ شَوَّالٍ", "Man shaama ramadhaana tsumma atba‘ahu sittan min syawwaal", "Siapa berpuasa Ramadhan lalu mengikutinya enam hari Syawal, seperti puasa setahun", 70)]
REPS = 9
E = dict(no=393, title="Puasa Enam Hari Syawal", sub="Ramadhan ditambah enam, seperti setahun",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam bersabda: siapa berpuasa Ramadhan", "lalu mengikutinya dengan enam hari bulan Syawal,"),
                ("maka seperti berpuasa sepanjang tahun.", "Satu kebaikan dilipatkan sepuluh:"),
                ("Ramadhan setara sepuluh bulan,", "dan enam hari setara dua bulan.")],
         words=[("صَامَ", "berpuasa"), ("أَتْبَعَهُ", "mengikutinya"), ("سِتًّا", "enam hari"),
                ("شَوَّالٍ", "bulan Syawal"), ("الدَّهْرِ", "setahun, sepanjang masa")],
         tips=["Mulai puasa Syawal setelah hari raya", "Boleh berurutan atau terpisah",
               "Ajak keluarga berpuasa bersama", "Lunasi qadha Ramadhan bila ada",
               "Niatkan menjaga semangat Ramadhan", "Jaga sahur dan berbuka sederhana"],
         msg=("Tiga puluh ditambah enam", "lengkap seperti setahun"),
         dalil="Allah Ta'ala berfirman: “Siapa yang berbuat kebaikan mendapat balasan sepuluh kali lipat amalnya.”",
         src="QS. AL-AN‘AM: 160", says="", dsize=46,
         virt=[("Puasa Ramadhan setara dengan sepuluh bulan, dan puasa enam hari setara dengan dua bulan; maka itulah puasa setahun.", "HR. AN-NASA'I (AL-KUBRA) NO. 2873"),
               ("Amal yang paling dicintai Allah adalah yang terus-menerus walaupun sedikit.", "HR. BUKHARI NO. 6464")],
         when=[("BULAN SYAWAL", "Enam hari"),
               ("SETELAH IDUL FITRI", "Mulai dari tanggal 2"),
               ("SEPANJANG TAHUN", "Jaga puasa sunnah")],
         points=["Puasa enam hari Syawal menyempurnakan pahala setahun.",
                 "Kebaikan dilipatkan sepuluh kali.",
                 "Amalan rutin dicintai Allah."],
         reflect="Bagaimana aku menjaga semangat Ramadhan setelah ia berlalu?",
         panel=(36, 30, 26, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
CX, CY, R = 540, 1300, 330


def moon(d, x, y, r, phase, col, dark):
    """phase 0..1 (0 baru, 0.5 purnama, 1 baru lagi) — bayangan digeser"""
    d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    if abs(phase - 0.5) < 0.03: return
    off = 2 * r * (abs(phase - 0.5) * 2)
    sx = -off if phase < 0.5 else off
    d.ellipse((x + sx - r, y - r, x + sx + r, y + r), fill=dark)


def assets():
    if _c: return _c
    n = value_noise(2 * R + 80, 2 * R + 80, 20, 3, 3931)
    disk = np.stack([150 + 50 * n, 110 + 40 * n, 50 + 20 * n], -1)
    im = Image.fromarray(np.clip(disk, 0, 255).astype(np.uint8)).convert("RGBA")
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse((0, 0, im.width, im.height), fill=255)
    im.putalpha(m)
    d = ImageDraw.Draw(im)
    o = R + 40
    for k in range(120):
        a = k * 2 * math.pi / 120
        r0 = R + 30 - (14 if k % 10 == 0 else 6)
        d.line([(o + r0 * math.cos(a), o + r0 * math.sin(a)), (o + (R + 30) * math.cos(a), o + (R + 30) * math.sin(a))], fill=(60, 40, 20), width=2)
    for r in (R - 10, R - 110, R - 190):
        d.ellipse((o - r, o - r, o + r, o + r), outline=(80, 56, 26), width=3)
    _c["disk"] = im
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.9 if cov else (tt / 42.0) % 1
    c = Image.new("RGBA", (W, H), BG + (255,))
    fade = 1 - ease(clamp((cyc - 0.95) / 0.05))
    ram = int(30 * ease(clamp((cyc - 0.05) / 0.55)) * fade + 0.0001)
    syw = int(6 * ease(clamp((cyc - 0.62) / 0.2)) * fade + 0.0001)
    full = ram == 30 and syw == 6
    if full:
        paste(c, radial_glow(R + 160, (240, 200, 110, 90), 1.2), CX, CY, 1)
    c.alpha_composite(A["disk"], (CX - R - 40, CY - R - 40))
    d = ImageDraw.Draw(c)
    for k in range(30):
        a = -math.pi / 2 + k * 2 * math.pi / 30
        x = CX + (R - 60) * math.cos(a); y = CY + (R - 60) * math.sin(a)
        on = k < ram
        moon(d, x, y, 18, (k + 1) / 30 * 0.98, (250, 240, 200) if on else (110, 84, 50), (50, 36, 24))
    for k in range(6):
        a = -math.pi / 2 + (k - 2.5) * 0.42
        x = CX + (R - 150) * math.cos(a); y = CY + (R - 150) * math.sin(a)
        on = k < syw
        d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=(250, 220, 120) if on else (110, 84, 50))
        d.ellipse((x - 12, y - 24, x + 28, y + 16), fill=(130, 96, 50) if not on else (60, 44, 26))
    # rete (jarum)
    prog = (ram + syw) / 36
    ang = -math.pi / 2 + prog * 2 * math.pi + 0.03 * math.sin(tt)
    d.line([(CX, CY), (CX + (R - 20) * math.cos(ang), CY + (R - 20) * math.sin(ang))], fill=(60, 40, 20), width=8)
    d.polygon([(CX + (R - 20) * math.cos(ang), CY + (R - 20) * math.sin(ang)), (CX + (R - 60) * math.cos(ang + 0.06), CY + (R - 60) * math.sin(ang + 0.06)), (CX + (R - 60) * math.cos(ang - 0.06), CY + (R - 60) * math.sin(ang - 0.06))], fill=(60, 40, 20))
    d.ellipse((CX - 22, CY - 22, CX + 22, CY + 22), fill=(200, 160, 80), outline=(60, 40, 20), width=3)
    d.text((CX, CY + 70), f"{ram} + {syw}", font=font("sans", 44, 800), fill=(50, 34, 18), anchor="mm")
    d.text((CX, CY + 116), "Ramadhan + Syawal", font=font("sans", 22, 700), fill=(60, 40, 20), anchor="mm")
    if full:
        d.text((CX, 1700), "seperti puasa setahun", font=font("hand", 46), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3930, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("tick", "bead"))


CAPTION = make_caption2(E, "🌙", PH,
    "Puasa Ramadhan lalu enam hari Syawal, seperti puasa setahun.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Siapa yang berpuasa Ramadhan kemudian mengikutinya dengan enam hari dari bulan Syawal, maka seperti puasa sepanjang tahun.\" (HR. Muslim no. 1164)",
    "#puasasyawal #puasasunnah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 393, "Puasa Enam Hari", "Syawal", "sittan min syawwaal", INK, ACC, 112, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
