"""119 · "Rabbanaghfir lanaa dzunuubanaa wa israafanaa fii amrinaa…" (QS. Ali 'Imran: 147). Gaya: tipografi letterpress — huruf kayu bertinta ditekan ke kertas tebal, baris demi baris."""
from common import *

NAME = "119_doa_rabbanaghfir_lanaa_dzunuubanaa"
PAPER = (246, 241, 230); INK = (30, 30, 36); ACC = (200, 50, 50)
PH = [("رَبَّنَا اغْفِرْ لَنَا ذُنُوبَنَا", "Rabbanaghfir lanaa dzunuubanaa", "Ya Rabb kami, ampunilah dosa-dosa kami", 96),
      ("وَإِسْرَافَنَا فِي أَمْرِنَا", "wa israafanaa fii amrinaa", "dan tindakan kami yang berlebihan dalam urusan kami", 96),
      ("وَثَبِّتْ أَقْدَامَنَا", "wa tsabbit aqdaamanaa", "teguhkanlah pendirian (kaki) kami", 104),
      ("وَانْصُرْنَا عَلَى الْقَوْمِ الْكَافِرِينَ", "wanshurnaa ‘alal qaumil kaafiriin", "dan tolonglah kami menghadapi orang-orang kafir", 80)]
WORDS = ["AMPUNAN", "TAK BERLEBIHAN", "KETEGUHAN", "PERTOLONGAN"]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.5) for p in PH] * 2, 10.0, 1.7)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
SX0, SY0, SX1, SY1 = 110, 800, 970, 1720
LY = [960, 1150, 1340, 1530]

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(1191)
    # serat kertas katun
    fib = value_noise(W // 2, H // 2, 6, 3, 1191)
    fib = np.asarray(Image.fromarray((fib * 255).astype(np.uint8)).resize((W, H))).astype(np.float32) / 255
    _c["fib"] = fib
    _c["inkn"] = (np.asarray(Image.fromarray((value_noise(W // 2, H // 2, 3, 2, 1192) * 255).astype(np.uint8)).resize((W, H))).astype(np.float32) / 255)
    L = []
    for i, w in enumerate(WORDS):
        m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
        sz = 110
        while d.textlength(w, font=font("sans", sz, 800)) > 640: sz -= 4
        f = font("sans", sz, 800)
        d.text((W / 2, LY[i]), w, font=f, fill=255, anchor="mm")
        L.append(np.asarray(m).astype(np.float32) / 255)
    _c["L"] = L
    R = []
    for i in range(4):   # cetakan merah: garis ganda & ornamen
        m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
        y = LY[i] + 74
        d.rectangle((250, y, 830, y + 8), fill=255); d.rectangle((250, y + 16, 830, y + 19), fill=255)
        for x in (160, 920):
            d.regular_polygon((x, LY[i], 20), 4, rotation=45, fill=255)
        d.text((W / 2, LY[i] - 66), ("I", "II", "III", "IV")[i], font=font("serif", 34, 700), fill=255, anchor="mm")
        R.append(np.asarray(m).astype(np.float32) / 255)
    _c["R"] = R
    pg = np.array(PAPER, np.float32)[None, None, :] * (0.96 + 0.06 * fib[..., None])
    _c["paper"] = pg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    bg = np.zeros((H, W, 3), np.float32) + np.array((58, 50, 44), np.float32)   # meja kayu gelap
    img = bg.copy()
    img[SY0:SY1, SX0:SX1] = A["paper"][SY0:SY1, SX0:SX1]
    deb = np.zeros((H, W), np.float32)
    for k, (s, e, _) in enumerate(SEQ):
        i = k % 4; red = k >= 4
        press = 1.0 if cov else lin(t, s + (e - s) * 0.55, s + (e - s) * 0.75)
        if press <= 0: continue
        m = A["R"][i] if red else A["L"][i]
        col = np.array(ACC if red else INK, np.float32)
        cov_ = np.clip(m * (0.75 + 0.35 * A["inkn"]) * press * 1.1, 0, 1)
        img = img * (1 - cov_[..., None]) + col[None, None, :] * cov_[..., None]
        deb = np.maximum(deb, m * press)
    # efek deboss: bayangan halus di tepi bawah-kanan huruf
    db = np.asarray(Image.fromarray((deb * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
    sh = np.roll(db, (-2, -2), (0, 1)) - db
    img *= (1 - 0.25 * np.clip(sh, 0, 1))[..., None]
    img *= (1 + 0.15 * np.clip(-sh, 0, 1))[..., None]
    c = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(c, "RGBA")
    # pelat tekan (platen) turun-naik di atas baris aktif
    if not cov:
        act = [k for k, (s, e, _) in enumerate(SEQ) if s <= t < e + 0.2]
        if act:
            k = act[0]; s, e, _ = SEQ[k]
            ph = lin(t, s, e + 0.2)
            down = math.sin(math.pi * clamp((ph - 0.3) / 0.55)) if ph > 0.3 else 0
            y = LY[k % 4] - 260 + 200 * down
            shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(shadow)
            ds.rectangle((SX0 + 20, y + 60, SX1 - 20, y + 190), fill=(0, 0, 0, int(70 + 80 * down)))
            c.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(20)))
            d = ImageDraw.Draw(c, "RGBA")
            d.rectangle((SX0 - 10, y - 30, SX1 + 10, y + 130), fill=(84, 70, 60))
            d.rectangle((SX0 - 10, y + 110, SX1 + 10, y + 130), fill=(60, 50, 44))
            for q in range(14):   # tekstur kayu blok huruf
                d.line([(SX0, y - 20 + q * 10), (SX1, y - 20 + q * 10 + 4 * math.sin(q))], fill=(96, 80, 68), width=2)
            paste(c, text_img("● " + ("MERAH" if k >= 4 else "HITAM") + " ●", "mono", 26, (230, 220, 200), weight=700), W / 2, y + 40)
    # tanda potong di sudut kertas
    for (x, y) in ((SX0, SY0), (SX1, SY0), (SX0, SY1), (SX1, SY1)):
        d.line([(x - 40, y), (x - 10, y)], fill=(200, 190, 170), width=2); d.line([(x, y - 40), (x, y - 10)], fill=(200, 190, 170), width=2)
    card_intro(c, t, 119, "Rabbanaghfir Lanaa", "Doa para pengikut nabi yang tak goyah", (246, 238, 222), (255, 170, 150), y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Mereka tidak lemah, tidak lesu,", "serif", 62, (246, 238, 222), weight=600), W / 2, 280, a)
        paste(c, text_img("dan tidak menyerah… lalu berdoa:", "hand", 56, (255, 170, 150)), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 360, (246, 238, 222), (255, 170, 150), t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) % 4, 4, 700, (255, 170, 150))
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Ampunan dulu,", "serif", 76, (246, 238, 222), weight=600), W / 2, 300, a)
            paste(c, text_img("lalu keteguhan & pertolongan", "serif", 64, (255, 170, 150), weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (40, 34, 30), 245)
    card_text(c, t, *T_FAD, "“Tidak ada doa mereka selain ucapan: Ya Rabb kami, ampunilah dosa-dosa kami dan tindakan kami yang berlebihan dalam urusan kami, teguhkanlah pendirian kami, dan tolonglah kami menghadapi orang-orang kafir.”",
              "QS. ALI ‘IMRAN: 147", (246, 238, 222), (255, 170, 150), y=900, size=48, label="DALIL", says="Allah Ta‘ala berfirman:")
    card_outro(c, t, *T_OUT, (246, 238, 222), (255, 170, 150), dy=-260)
    watermark(c, col=(246, 238, 222))
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 100, 900, seed=1191, lfo=0.05, depth=0.3) * 0.007
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((130.8, 0.5), (164.8, 0.3), (196, 0.25), (261.6, 0.1))) * 0.015 * np.clip(u / 5, 0, 1)
    x += np.stack([pad, pad * 0.96], 1).astype(np.float32)
    s = np.zeros_like(x)
    for k, (st, e, nm) in enumerate(SEQ):
        tp = st + (e - st) * 0.62
        place(s, sfx("whoosh", 1192 + k), st + (e - st) * 0.35, 0.03)
        place(s, sfx("thump", 1200 + k), tp, 0.22)   # tekanan mesin cetak
        place(s, sfx("tick", 1210 + k), tp + 0.02, 0.1)
        place(s, sfx("paper", 1220 + k), e + 0.1, 0.06)
        n = int(1.8 * SR); uu = np.arange(n) / SR
        f = (261.6, 329.6, 392, 523.3)[k % 4] * (1.0 if k < 4 else 1.122)
        tone = np.sin(2 * np.pi * f * uu) * np.exp(-uu * 2.6) * 0.02
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.25, 1.0)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.18), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Rabbanaghfir Lanaa Dzunuubanaa 🖋️
Seri Dzikir Harian #119

{PH[0][0]} {PH[1][0]} {PH[2][0]} {PH[3][0]}

{PH[0][1]} {PH[1][1]}, {PH[2][1]}, {PH[3][1]}.

Artinya: "{PH[0][2]} {PH[1][2]}, {PH[2][2]}, {PH[3][2]}."

📖 Dalil
Allah Ta'ala berfirman tentang para pengikut nabi yang berjuang bersama mereka: "Tidak ada doa mereka selain ucapan: Ya Rabb kami, ampunilah dosa-dosa kami dan tindakan kami yang berlebihan dalam urusan kami, teguhkanlah pendirian kami, dan tolonglah kami menghadapi orang-orang kafir." (QS. Ali 'Imran: 147)

Mereka memulai dengan memohon ampun sebelum meminta kemenangan. Dosa adalah beban yang melemahkan langkah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#rabbanaghfirlana #doaquran #surahaliimran #istiqamah #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 119", "sans", 32, (255, 170, 150), weight=700, track=7), W / 2, 210)
    paste(im, text_img("Rabbanaghfir", "serif", 124, (246, 238, 222), weight=600), W / 2, 340)
    paste(im, text_img("Lanaa", "serif", 132, (255, 170, 150), weight=600), W / 2, 470)
    paste(im, text_img("dzunuubanaa wa israafanaa fii amrinaa", "hand", 52, (246, 238, 222)), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
