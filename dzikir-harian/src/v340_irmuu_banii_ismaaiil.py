"""340 · Rasulullah dan olahraga: menyemangati para sahabat berlatih memanah — “Irmuu banii Ismaa‘iil, fa inna abaakum kaana raamiyaa” (HR. Bukhari no. 2899); “Ketahuilah, kekuatan itu adalah memanah” (HR. Muslim no. 1917); “Mukmin yang kuat lebih baik dan lebih dicintai Allah” (HR. Muslim no. 2664).
Gaya: poster olahraga vintage cetak saring (gaya WPA 1930-an) — tiga warna datar (krem, merah bata, hijau zaitun) dengan butir cetak; papan sasaran bundar di depan bukit bertingkat, anak panah melesat perlahan satu per satu dan menancap makin dekat ke pusat. Tanpa sosok manusia."""
from rich3 import *

NAME = "340_irmuu_banii_ismaaiil"
INK = (44, 40, 34); ACC = (190, 70, 44); BG = (240, 228, 200)
PH = [("ارْمُوا بَنِي إِسْمَاعِيلَ", "Irmuu banii Ismaa‘iil", "Memanahlah, wahai Bani Ismail", 112)]
REPS = 14
E = dict(no=340, title="Berlatih Memanah", sub="Rasulullah menyemangati olahraga",
         story=[("Rasulullah shallallahu ‘alaihi wa sallam melewati sekelompok", "sahabat dari Bani Aslam yang sedang berlomba memanah."),
                ("Beliau menyemangati mereka: “Memanahlah, wahai Bani Ismail,", "karena bapak kalian (Nabi Ismail) adalah seorang pemanah.”"),
                ("Beliau bahkan berkata: “Aku bersama kelompok ini”,", "hingga semua kelompok ingin beliau dukung.")],
         words=[("ارْمُوا", "memanahlah"), ("بَنِي", "wahai anak keturunan"), ("إِسْمَاعِيلَ", "Ismail"),
                ("رَامِيًا", "seorang pemanah"), ("الْقُوَّةُ", "kekuatan")],
         tips=["Luangkan waktu olahraga rutin", "Ajak anak berolahraga bersama",
               "Pilih olahraga yang bermanfaat", "Niatkan agar kuat beribadah",
               "Jaga adab dan sportivitas", "Jangan sampai melalaikan shalat"],
         msg=("Tubuh yang kuat", "untuk ibadah yang kuat"),
         dalil="Rasulullah shallallahu ‘alaihi wa sallam melewati sekelompok orang dari Bani Aslam yang sedang berlomba memanah, lalu bersabda: “Memanahlah, wahai Bani Ismail, karena bapak kalian dahulu adalah seorang pemanah.”",
         src="HR. BUKHARI NO. 2899", says="", dsize=42,
         virt=[("Mukmin yang kuat lebih baik dan lebih dicintai Allah daripada mukmin yang lemah, dan pada keduanya ada kebaikan.", "HR. MUSLIM NO. 2664"),
               ("Persiapkan kekuatan semampu kalian. Ketahuilah, kekuatan itu adalah memanah.", "HR. MUSLIM NO. 1917")],
         when=[("PAGI HARI", "Olahraga ringan setelah Subuh"),
               ("AKHIR PEKAN", "Olahraga bersama keluarga"),
               ("SETIAP SAAT", "Niatkan untuk ibadah")],
         points=["Rasulullah mendukung olahraga yang bermanfaat.",
                 "Mukmin yang kuat lebih dicintai Allah.",
                 "Olahraga adalah ibadah bila diniatkan baik."],
         reflect="Apakah tubuhku cukup kuat untuk shalat malam dan membantu sesama?",
         panel=(246, 236, 212, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
TCX, TCY, TR = 700, 1300, 230
HITS = [(70, -60), (-90, 40), (40, 70), (-30, -30), (12, 8)]


def assets():
    if _c: return _c
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    grain = value_noise(W, H, 1.2, 1, 3401)
    c = Image.new("RGBA", (W, H), (238, 222, 186, 255))
    d = ImageDraw.Draw(c)
    d.ellipse((140, 930, 420, 1210), fill=(232, 180, 90))
    for k, (y0, col) in enumerate(((1250, (150, 150, 100)), (1380, (110, 120, 80)), (1520, (80, 90, 60)))):
        pts = [(0, H)] + [(x, y0 + 60 * math.sin(x / (200 + k * 60) + k * 1.7)) for x in range(0, W + 20, 20)] + [(W, H)]
        d.polygon(pts, fill=col)
    for k in range(10):
        y = 960 + k * 26
        d.line([(0, y), (W, y)], fill=(232, 214, 176), width=3)
    # papan sasaran
    d.polygon([(TCX - 40, TCY + TR - 20), (TCX - 120, 1630), (TCX - 90, 1630), (TCX, TCY + TR)], fill=(110, 70, 40))
    d.polygon([(TCX + 40, TCY + TR - 20), (TCX + 120, 1630), (TCX + 90, 1630), (TCX, TCY + TR)], fill=(110, 70, 40))
    rings = [(TR, (238, 222, 186)), (TR * 0.8, ACC), (TR * 0.6, (238, 222, 186)), (TR * 0.4, ACC), (TR * 0.2, (232, 180, 90))]
    for r, col in rings:
        d.ellipse((TCX - r, TCY - r, TCX + r, TCY + r), fill=col, outline=INK, width=5)
    d.rectangle((60, 1630, W - 60, 1690), fill=INK)
    d.text((W / 2, 1660), "KUAT  ·  SIGAP  ·  SEHAT", font=font("sans", 30, 900), fill=(238, 222, 186), anchor="mm")
    arr = np.array(c).astype(np.float32)
    arr[..., :3] *= (0.92 + 0.1 * grain)[..., None]
    _c["bg"] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return _c


def arrow(d, x, y, ang, L=230):
    dx, dy = math.cos(ang), math.sin(ang)
    tx, ty = x - dx * L, y - dy * L
    d.line([(tx, ty), (x, y)], fill=INK, width=7)
    px, py = -dy, dx
    d.polygon([(x + dx * 18, y + dy * 18), (x - dx * 10 + px * 12, y - dy * 10 + py * 12), (x - dx * 10 - px * 12, y - dy * 10 - py * 12)], fill=INK)
    for s in (1, -1):
        d.polygon([(tx, ty), (tx + dx * 40 + px * 18 * s, ty + dy * 40 + py * 18 * s), (tx + dx * 54, ty + dy * 54)], fill=ACC)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    tt = 60 if cov else t
    c = A["bg"].copy()
    d = ImageDraw.Draw(c)
    cyc = 0.95 if cov else (tt / 30.0) % 1
    for k, (hx, hy) in enumerate(HITS):
        t0 = 0.05 + k * 0.17
        u = clamp((cyc - t0) / 0.12)
        if u <= 0: continue
        ex, ey = TCX + hx, TCY + hy
        sx, sy = -200, 1150 + k * 30
        if u < 1:
            e = ease_in(u) * 0.3 + u * 0.7
            x = sx + (ex - sx) * e; y = sy + (ey - sy) * e - 120 * math.sin(math.pi * e)
            ang = math.atan2((ey - sy) - 120 * math.pi * math.cos(math.pi * e), (ex - sx))
            arrow(d, x, y, ang)
        else:
            arrow(d, ex, ey, math.atan2(ey - sy, ex - sx) * 0.3, 180)
            if u >= 1 and cyc - t0 < 0.16:
                r = 30 + 200 * (cyc - t0 - 0.12)
                d.ellipse((ex - r, ey - r, ex + r, ey + r), outline=(250, 240, 210), width=4)
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3400, ((61.7, 0.4), (92.5, 0.3), (123.5, 0.15), (185, 0.05)), ("whoosh", "thump"))


CAPTION = make_caption2(E, "🏹", PH,
    "Memanahlah, wahai Bani Ismail.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Memanahlah, wahai Bani Ismail, karena bapak kalian dahulu adalah seorang pemanah.\" (HR. Bukhari no. 2899)",
    "#olahragasunnah #memanah #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 340, "Berlatih", "Memanah", "irmuu banii ismaa‘iil", INK, ACC, 124, 140)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
