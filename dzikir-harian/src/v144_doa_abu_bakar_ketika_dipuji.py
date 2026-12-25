"""144 · Doa Abu Bakar ash-Shiddiq ketika dipuji: "Allaahumma laa tu-aakhidznii bimaa yaquuluun, waghfir lii maa laa ya'lamuun, waj'alnii khairam mimmaa yazhunnuun" (Al-Adab Al-Mufrad no. 761; Al-Baihaqi, Syu'abul Iman). Gaya: tipografi 3D terekstrusi — kata-kata pujian bertumpuk tinggi lalu runtuh dan rata, tersisa satu kata: tawadhu'."""
from common import *

NAME = "144_doa_ketika_dipuji_abu_bakar"
INK = (34, 30, 40); ACC = (214, 92, 60); BG = (238, 232, 222)
PH = [("اللَّهُمَّ لَا تُؤَاخِذْنِي بِمَا يَقُولُونَ", "Allaahumma laa tu-aakhidznii bimaa yaquuluun", "Ya Allah, janganlah Engkau hukum aku karena apa yang mereka katakan", 92),
      ("وَاغْفِرْ لِي مَا لَا يَعْلَمُونَ", "waghfir lii maa laa ya‘lamuun", "ampunilah aku atas apa yang tidak mereka ketahui", 100),
      ("وَاجْعَلْنِي خَيْرًا مِمَّا يَظُنُّونَ", "waj‘alnii khairam mimmaa yazhunnuun", "dan jadikanlah aku lebih baik daripada apa yang mereka sangka", 96)]
WORDS = ["HEBAT", "SALEH", "ALIM", "DERMAWAN", "SEMPURNA", "TERBAIK"]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.2) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
FLOOR = 1700


_c = {}
def word3d(txt, size, face, side, depth=26):
    f = font("sans", size, 900)
    bb = f.getbbox(txt); w, h = bb[2] - bb[0] + depth + 20, bb[3] - bb[1] + depth + 20
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(depth, 0, -1):
        cc = mix(side, (0, 0, 0), 0.25 * k / depth)
        d.text((10 + k * 0.7 - bb[0], 10 + k - bb[1]), txt, font=f, fill=cc)
    d.text((10 - bb[0], 10 - bb[1]), txt, font=f, fill=face)
    return im


def assets():
    if _c: return _c
    pal = [((250, 246, 238), (60, 54, 70)), ((214, 92, 60), (130, 50, 30)), ((60, 54, 70), (20, 18, 26))]
    _c["w"] = [word3d(wd, 120 if len(wd) < 7 else 100, *pal[i % 3]) for i, wd in enumerate(WORDS)]
    _c["humble"] = word3d("TAWADHU‘", 130, (214, 92, 60), (130, 50, 30), 18)
    bg = vgrad(W, H, [(0, (244, 238, 228)), (1, (226, 218, 204))])
    d = ImageDraw.Draw(bg); d.rectangle((0, FLOOR, W, H), fill=(210, 200, 186))
    _c["bg"] = bg
    return _c


def stack_state(t):
    """build 0..1: pujian bertumpuk (cue). collapse 0..1: runtuh saat bacaan pertama selesai."""
    if FLAGS["cover"]: return 1.0, 0.0
    b = clamp((t - 3.8) / 5.5)
    col = clamp((t - SEQ[0][0] - 0.8) / (SEQ[2][1] - SEQ[0][0]))
    return b, col


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    b, col = stack_state(t)
    rng = np.random.default_rng(144)
    y = FLOOR
    for i, im in enumerate(A["w"]):
        h = im.height - 10
        appear = ease(clamp(b * 6 - i))
        if appear <= 0: break
        tgt_y = y - h / 2
        sway = math.sin(t * 1.3 + i) * 6 * i * (1 - col)
        x = W / 2 + (rng.uniform(-40, 40)) + sway
        yy = tgt_y - (1 - appear) * 500
        rot = 0.0
        # runtuh: tiap kata jatuh dari atas ke bawah, berbaring rata di lantai
        k = clamp(col * 7 - (5 - i))
        if k > 0:
            kk = ease(k)
            side = -1 if i % 2 else 1
            fx = W / 2 + side * (120 + 60 * i) * kk
            fy = FLOOR - 26 - i * 0
            x = x + (fx - x) * kk
            yy = yy + (fy - yy) * kk
            rot = side * -90 * kk * 0
            img = im.resize((im.width, max(2, int(im.height * (1 - 0.82 * kk)))), Image.BICUBIC)
            paste(c, img, x, yy, 1 - kk)
        else:
            paste(c, im, x, yy, appear)
        y -= h * 0.92
    hum = 1.0 if cov else ease(clamp((t - SEQ[3][0]) / 1.5))
    if hum > 0:
        paste(c, A["humble"], W / 2, FLOOR - 120 - 40 * (1 - hum), hum)
        paste(c, text_img("rendah hati di hadapan Allah", "hand", 50, INK), W / 2, FLOOR + 80, hum)
    card_intro(c, t, 144, "Doa Ketika Dipuji", "Doa Abu Bakar ash-Shiddiq", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Pujian bisa bertumpuk tinggi,", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("tapi Allah tahu siapa kita sebenarnya…", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 690, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Semakin dipuji,", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("semakin merunduk", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (248, 244, 236), 250)
    card_text(c, t, *T_FAD, "Abu Bakar ash-Shiddiq radhiyallahu ‘anhu apabila dipuji, beliau berdoa: “Allaahumma laa tu-aakhidznii bimaa yaquuluun, waghfir lii maa laa ya‘lamuun, waj‘alnii khairam mimmaa yazhunnuun.”",
              "AL-ADAB AL-MUFRAD NO. 761 · AL-BAIHAQI, SYU‘ABUL IMAN", INK, ACC, y=920, size=46, label="ATSAR", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 600, seed=1441, lfo=0.05, depth=0.4) * 0.006
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((98, 0.45), (123.5, 0.3), (146.8, 0.25), (196, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i in range(6):
        place(s, sfx("pop", 1442 + i), 3.8 + (i + 0.3) * 5.5 / 6, 0.15, (-0.3 if i % 2 else 0.3))
    span = SEQ[2][1] - SEQ[0][0]
    for i in range(6):
        k0 = (5 - i) / 7
        place(s, sfx("thump", 1450 + i), SEQ[0][0] + 0.8 + (k0 + 1 / 7) * span, 0.3, (-0.4 if i % 2 else 0.4))
    place(s, sfx("sparkle", 1460), SEQ[3][0] + 0.2, 0.12)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Ketika Dipuji: Doa Abu Bakar ash-Shiddiq 🤲
Seri Dzikir Harian #144

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Atsar
Abu Bakar ash-Shiddiq radhiyallahu 'anhu apabila dipuji, beliau berdoa dengan doa ini. (Diriwayatkan Al-Bukhari dalam Al-Adab Al-Mufrad no. 761 dan Al-Baihaqi dalam Syu'abul Iman)

Sahabat terbaik setelah para Nabi pun takut terlena oleh pujian. Semakin dipuji, semakin merunduk 🌾🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaketikadipuji #abubakar #tawadhu #rendahhati #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 144", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa Ketika", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Dipuji", "serif", 130, ACC, weight=600), W / 2, 465)
    paste(im, text_img("doa Abu Bakar ash-Shiddiq", "hand", 60, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
