"""169 · Doa untuk tuan rumah saat berbuka puasa "Afthara 'indakumush shaa-imuun, wa akala tha'aamakumul abraar, wa shallat 'alaikumul malaa-ikah" (HR. Abu Dawud no. 3854). Gaya: lentera fanous — lentera kuningan berkaca warna-warni menyala di ruang gelap, memancarkan pola bintang geometris yang berputar pelan di dinding, di atas hidangan berbuka."""
from common import *
from PIL import ImageChops

NAME = "169_doa_untuk_tuan_rumah_berbuka_afthara_indakumush_shaaimuun"
INK = (255, 240, 214); ACC = (255, 190, 90); BG = (24, 14, 10)
PH = [("أَفْطَرَ عِنْدَكُمُ الصَّائِمُونَ", "Afthara ‘indakumush shaa-imuun", "Semoga orang-orang yang berpuasa berbuka di sisi kalian", 108),
      ("وَأَكَلَ طَعَامَكُمُ الْأَبْرَارُ", "wa akala tha‘aamakumul abraar", "orang-orang baik memakan makanan kalian", 108),
      ("وَصَلَّتْ عَلَيْكُمُ الْمَلَائِكَةُ", "wa shallat ‘alaikumul malaa-ikah", "dan para malaikat mendoakan kalian", 104)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=3.3) for p in PH] * 2, 10.0, 1.8)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
LX, LY = 540, 1210
PS = 2240


def star8(cx, cy, R):
    pts = []
    for k in range(16):
        a = k * math.pi / 8
        r = R if k % 2 == 0 else R * 0.55
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    return pts


_c = {}
def assets():
    if _c: return _c
    # pola cahaya (bintang segi delapan berulang)
    P = Image.new("L", (PS, PS), 0); d = ImageDraw.Draw(P)
    step = 110
    for iy in range(-1, PS // step + 2):
        for ix in range(-1, PS // step + 2):
            cx, cy = ix * step + (step / 2 if iy % 2 else 0), iy * step * 0.88
            d.polygon(star8(cx, cy, 34), fill=255)
            d.ellipse((cx + step / 2 - 8, cy - 8, cx + step / 2 + 8, cy + 8), fill=200)
    _c["pat"] = P.filter(ImageFilter.GaussianBlur(4))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    fall = np.clip(1 - np.hypot(xx - LX, (yy - LY) * 0.9) / 900, 0, 1) ** 1.4
    _c["fall"] = fall
    room = vgrad(W, H, [(0, (30, 18, 14)), (1, (16, 10, 8))])
    d = ImageDraw.Draw(room)
    # meja & hidangan
    d.rectangle((0, 1600, W, H), fill=(60, 34, 22))
    d.line([(0, 1600), (W, 1600)], fill=(90, 56, 36), width=4)
    _c["room"] = room
    tab = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tab)
    td.ellipse((140, 1620, 480, 1720), fill=(200, 190, 170, 255), outline=(150, 140, 120, 255), width=4)
    rng = np.random.default_rng(169)
    for k in range(9):
        x, y = 220 + rng.uniform(0, 180), 1650 + rng.uniform(0, 40)
        td.ellipse((x - 26, y - 13, x + 26, y + 13), fill=(110, 50, 30, 255))
        td.arc((x - 20, y - 10, x + 20, y + 8), 200, 330, fill=(150, 80, 50, 255), width=3)
    td.rounded_rectangle((620, 1560, 720, 1720), 14, fill=(200, 220, 230, 120), outline=(220, 230, 240, 200), width=3)
    td.rectangle((626, 1610, 714, 1714), fill=(240, 240, 250, 120))
    td.rounded_rectangle((760, 1580, 900, 1720), 20, fill=(170, 80, 40, 255))
    td.ellipse((760, 1560, 900, 1600), fill=(190, 100, 50, 255))
    _c["table"] = tab
    # lentera
    L = Image.new("RGBA", (360, 620), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    cx = 180
    ld.line([(cx, 0), (cx, 110)], fill=(170, 130, 60, 255), width=6)
    ld.ellipse((cx - 22, 100, cx + 22, 130), outline=(200, 160, 70, 255), width=6)
    ld.polygon([(cx, 120), (cx - 110, 230), (cx + 110, 230)], fill=(170, 120, 50, 255))
    for k in range(5):
        x = cx - 110 + k * 55
        ld.polygon([(x, 240), (x + 55, 240), (x + 55, 470), (x, 470)], fill=[(200, 60, 50), (60, 120, 200), (230, 180, 60), (60, 160, 110), (180, 70, 150)][k] + (200,))
        ld.line([(x, 240), (x, 470)], fill=(190, 140, 60, 255), width=6)
    ld.line([(cx + 165, 240), (cx + 165, 470)], fill=(190, 140, 60, 255), width=6)
    ld.rectangle((cx - 120, 228, cx + 120, 244), fill=(200, 150, 60, 255))
    ld.rectangle((cx - 120, 468, cx + 120, 484), fill=(200, 150, 60, 255))
    ld.polygon([(cx - 120, 484), (cx + 120, 484), (cx + 60, 560), (cx - 60, 560)], fill=(170, 120, 50, 255))
    ld.ellipse((cx - 18, 556, cx + 18, 592), fill=(200, 150, 60, 255))
    for x in range(cx - 100, cx + 110, 24):
        ld.polygon(star8(x, 200, 7), fill=(255, 220, 140, 255))
    _c["lan"] = L
    return _c


def glow_lvl(t):
    if FLAGS["cover"]: return 1.0
    return clamp(0.15 + 0.85 * sum(clamp((t - s) / (e - s)) for s, e, _ in SEQ) / len(SEQ))


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["room"].copy()
    G = glow_lvl(t)
    fl = 1 if cov else 0.93 + 0.07 * math.sin(t * 9) * math.sin(t * 3.7)
    ang = 0 if cov else t * 2.0
    pr = A["pat"].rotate(ang, resample=Image.BILINEAR)
    pa = np.asarray(pr.crop(((PS - W) // 2, (PS - H) // 2 + 0, (PS - W) // 2 + W, (PS - H) // 2 + H)) if PS >= H else pr.resize((W, H))).astype(np.float32) / 255
    if pa.shape != (H, W):
        pa = np.asarray(pr.resize((W, H))).astype(np.float32) / 255
    # warna pola berubah menurut sudut (kaca warna-warni)
    yy, xx = np.mgrid[0:H:8, 0:W:8]
    li = (pa * A["fall"] * G * fl)
    hue = (np.arctan2(np.mgrid[0:H, 0:W][0] - LY, np.mgrid[0:H, 0:W][1] - LX) + math.radians(ang)) if False else None
    col = np.array((255, 190, 110), np.float32)
    base = np.asarray(c.convert("RGB")).astype(np.float32)
    amb = A["fall"][..., None] * np.array((90, 50, 24)) * G * fl
    img = base + amb + li[..., None] * col * 0.75
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    c.alpha_composite(A["table"])
    paste(c, radial_glow(int(200 + 120 * G), (255, 190, 100, int(170 * G * fl)), 2.0), LX, LY)
    paste(c, A["lan"].resize((420, 723), Image.LANCZOS), LX, LY - 80)
    paste(c, radial_glow(110, (255, 240, 200, int(220 * G * fl)), 1.6), LX, LY + 10)
    card_intro(c, t, 169, "Doa untuk Tuan Rumah", "Saat berbuka di rumah orang · HR. Abu Dawud", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Diundang berbuka puasa?", "serif", 70, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("balas kebaikan tuan rumah dengan doa…", "hand", 56, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 3, 2, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Hidangan yang dibagi,", "serif", 78, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("didoakan para malaikat", "serif", 72, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (22, 14, 10), 246)
    card_text(c, t, *T_FAD, "Dari Anas radhiyallahu ‘anhu, Nabi shallallahu ‘alaihi wa sallam datang kepada Sa‘ad bin ‘Ubadah, lalu Sa‘ad menghidangkan roti dan minyak zaitun. Nabi pun makan, kemudian bersabda: “Afthara ‘indakumush shaa-imuun, wa akala tha‘aamakumul abraar, wa shallat ‘alaikumul malaa-ikah.”",
              "HR. ABU DAWUD NO. 3854", INK, ACC, y=920, size=44, label="DALIL", says="")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 80, 600, seed=1691, lfo=0.05, depth=0.4) * 0.006
    crowd = noise_bed(DUR, 300, 2000, seed=1692, lfo=0.7, depth=0.7) * 0.003
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.4), (130.8, 0.25), (164.8, 0.3), (220, 0.1))) * 0.011 * np.clip(u / 5, 0, 1)
    x = x + crowd + np.stack([pad, pad * 0.96], 1)
    x = x.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("bead", 1693 + i), st, 0.08)
        place(s, sfx("sparkle", 1700 + i), st + 0.4, 0.06, (-1) ** i * 0.4)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.6, 0.22), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa untuk Tuan Rumah Saat Berbuka Puasa 🏮
Seri Dzikir Harian #169

{PH[0][0]}
{PH[1][0]}
{PH[2][0]}

{PH[0][1]}, {PH[1][1]}, {PH[2][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}, {PH[2][2]}."

📖 Dalil
Dari Anas radhiyallahu 'anhu, Nabi shallallahu 'alaihi wa sallam makan di rumah Sa'ad bin 'Ubadah, lalu mendoakan tuan rumah dengan doa ini. (HR. Abu Dawud no. 3854)

Saat diundang buka bersama atau dijamu makan, jangan lupa doakan tuan rumah. Doa adalah hadiah terbaik untuk kebaikan mereka 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#bukapuasa #ramadhan #doatuanrumah #ifthar #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 169", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Doa untuk", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("Tuan Rumah", "serif", 124, ACC, weight=600), W / 2, 460)
    paste(im, text_img("afthara ‘indakumush shaa-imuun", "hand", 56, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
