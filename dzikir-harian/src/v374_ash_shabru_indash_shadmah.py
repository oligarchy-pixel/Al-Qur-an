"""374 · Sabar pada hentakan pertama — Rasulullah melewati seorang wanita yang menangis di sisi kubur dan menasihatinya untuk bertakwa dan bersabar; ia menjawab tanpa mengenali beliau. Setelah tahu, ia datang meminta maaf, dan beliau bersabda: “Innamash shabru ‘indash shadmatil uulaa” (HR. Bukhari no. 1283; Muslim no. 926).
Gaya: seismograf laboratorium — jarum pena merekam garis di atas kertas gulung yang terus bergerak; satu guncangan besar datang (hentakan pertama), jarum melonjak, lalu redaman bekerja dan garis kembali tenang; label “sabar di sini” menunjuk tepat pada puncak pertama. Tanpa sosok manusia."""
from rich3 import *

NAME = "374_ash_shabru_indash_shadmah"
INK = (40, 46, 56); ACC = (200, 60, 50); BG = (234, 236, 232)
PH = [("إِنَّمَا الصَّبْرُ عِنْدَ الصَّدْمَةِ الْأُولَى", "Innamash shabru ‘indash shadmatil uulaa", "Sesungguhnya sabar itu pada hentakan pertama", 92)]
REPS = 12
E = dict(no=374, title="Sabar pada Hentakan Pertama", sub="Ujian sabar ada di detik pertama",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam melewati seorang wanita yang menangis di sisi kubur.", "Beliau berkata: “Bertakwalah kepada Allah dan bersabarlah.”"),
                ("Ia menjawab: “Menjauhlah, engkau tidak merasakan musibahku,”", "karena ia tidak mengenali beliau."),
                ("Setelah tahu, ia datang meminta maaf. Beliau bersabda:", "“Sesungguhnya sabar itu pada hentakan pertama.”")],
         words=[("إِنَّمَا", "sesungguhnya"), ("الصَّبْرُ", "sabar"), ("عِنْدَ", "pada saat"),
                ("الصَّدْمَةِ", "hentakan, guncangan"), ("الْأُولَى", "yang pertama")],
         tips=["Ucapkan istirja' saat kabar buruk datang", "Tahan lisan dari keluhan pada detik pertama",
               "Tarik napas, diam, lalu berdoa", "Ingat bahwa semua milik Allah",
               "Jangan mengambil keputusan saat emosi memuncak", "Cari teman yang menenangkan"],
         msg=("Guncangan datang tiba-tiba", "sabar meredam di detik pertama"),
         dalil="Allah Ta'ala berfirman: “(Yaitu) orang-orang yang apabila ditimpa musibah, mereka berkata: Innaa lillaahi wa innaa ilaihi raaji‘uun. Mereka itulah yang memperoleh ampunan dan rahmat dari Tuhannya.”",
         src="QS. AL-BAQARAH: 156–157", says="", dsize=38,
         virt=[("Tidaklah seorang muslim tertimpa musibah lalu mengucapkan istirja' dan berdoa, melainkan Allah memberinya ganti yang lebih baik.", "HR. MUSLIM NO. 918"),
               ("Sungguh menakjubkan urusan orang mukmin: jika tertimpa kesusahan ia bersabar, maka itu baik baginya.", "HR. MUSLIM NO. 2999")],
         when=[("KABAR BURUK", "Istirja' segera"),
               ("SAAT KECEWA", "Diam sejenak"),
               ("SETELAHNYA", "Doa dan tawakal")],
         points=["Sabar yang utama adalah pada detik pertama musibah.",
                 "Istirja' meneguhkan hati.",
                 "Bagi mukmin, sabar selalu membawa kebaikan."],
         reflect="Bagaimana reaksi pertamaku saat musibah terakhir datang?",
         panel=(244, 246, 242, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
PX = 760          # posisi pena
BASE = 1300
SPEED = 120       # piksel per detik


def signal(x_time):
    """amplitudo garis pada waktu tertentu; guncangan setiap 30 detik"""
    tc = x_time % 30
    base = 6 * math.sin(x_time * 9) + 4 * math.sin(x_time * 23.7)
    if tc > 6:
        k = tc - 6
        env = 260 * math.exp(-k * 0.9) if k < 10 else 0
        base += env * math.sin(k * 14)
    return base


def assets():
    if _c: return _c
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # mesin
    d.rounded_rectangle((30, 960, W - 30, 1640), 24, fill=(70, 80, 92), outline=(30, 36, 44), width=4)
    d.rounded_rectangle((60, 1000, W - 60, 1600), 12, fill=(250, 248, 240))
    for y in range(1000, 1600, 30):
        d.line([(60, y), (W - 60, y)], fill=(226, 230, 236), width=1)
    d.line([(60, BASE), (W - 60, BASE)], fill=(200, 206, 214), width=2)
    # gulungan kertas
    for x in (40, W - 40):
        d.ellipse((x - 30, 990, x + 30, 1610), fill=(220, 214, 200), outline=(120, 110, 100), width=2)
    d.text((90, 1580), "SEISMO · HATI", font=font("mono", 22), fill=(150, 156, 166), anchor="lm")
    _c["bg"] = c
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 37.6 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    # grid waktu bergerak
    off = (tt * SPEED) % 120
    for x in range(int(PX - off), 60, -120):
        d.line([(x, 1000), (x, 1600)], fill=(210, 216, 224), width=1)
    pts = []
    for x in range(64, PX + 1, 3):
        tx = tt - (PX - x) / SPEED
        if tx < 0: continue
        pts.append((x, BASE - signal(tx)))
    if len(pts) > 1:
        d.line(pts, fill=INK, width=3)
    y = BASE - signal(tt)
    # pena dan lengan
    d.line([(W - 80, 1060), (PX, y)], fill=(90, 96, 106), width=8)
    d.ellipse((W - 100, 1040, W - 60, 1080), fill=(60, 66, 76))
    d.ellipse((PX - 9, y - 9, PX + 9, y + 9), fill=ACC)
    # label puncak pertama
    tc = tt % 30
    if 6.0 < tc < 25:
        peak_t = tt - (tc - 6) + 0.11
        px = PX - (tt - peak_t) * SPEED
        if px > 100:
            py = BASE - signal(peak_t)
            d.line([(px, py - 10), (px, 1040)], fill=ACC, width=2)
            d.rounded_rectangle((px - 110, 1010, px + 110, 1060), 14, fill=(255, 240, 236), outline=ACC, width=2)
            d.text((px, 1035), "sabar di sini", font=font("hand", 34), fill=ACC, anchor="mm")
    calm = "guncangan pertama!" if 6 < tc < 8 else ("diredam dengan istirja'" if 8 <= tc < 16 else "tenang kembali")
    d.text((W / 2, 1700), calm, font=font("hand", 44), fill=ACC if 6 < tc < 8 else INK, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3740, ((49, 0.4), (73.4, 0.3), (98, 0.15), (146.8, 0.05)), ("thump", "tick"))


CAPTION = make_caption2(E, "📈", PH,
    "Sesungguhnya sabar itu pada hentakan pertama.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Sesungguhnya sabar itu pada hentakan pertama.\" (HR. Bukhari no. 1283; Muslim no. 926)",
    "#sabar #musibah #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 374, "Sabar pada", "Hentakan Pertama", "ash-shabru ‘indash shadmatil uulaa", INK, ACC, 124, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
