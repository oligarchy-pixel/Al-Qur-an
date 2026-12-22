"""32 · Ta'awudz ketika marah (HR. Bukhari 3282, Muslim 2610). Gaya: partikel api yang mendingin menjadi riak air tenang."""
from common import *

NAME = "32_doa_ketika_marah"
CREAM = (250, 244, 232); EMBER = (255, 140, 70); CALM = (110, 210, 220)
PH = ("أَعُوذُ بِاللهِ مِنَ الشَّيْطَانِ الرَّجِيمِ", "A‘uudzu billaahi minasy syaithaanir rajiim", "Aku berlindung kepada Allah dari setan yang terkutuk", 84)
T_CUE = (4.6, 8.6)
SEQ, t1 = seq(["marah"] * 3, 8.8, 2.1)
T_MSG = (t1 + 0.1, t1 + 4.6)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 11.0)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
FX, FY = W / 2, 1400
NP = 220
rng = np.random.default_rng(32)
PART = [(rng.uniform(0, 1), rng.uniform(0.6, 1.4), rng.normal(0, 1), rng.uniform(0, 6.28), rng.uniform(0.6, 1.2)) for _ in range(NP)]


def calm(t):
    if FLAGS["cover"]: return 0.0
    return ease(lin(t, SEQ[0][0] + 0.3, SEQ[2][1] + 0.5))


def grow(t):
    return 1.0 if FLAGS["cover"] else ease(lin(t, 0.2, 3.0))


_c = {}
def assets():
    if _c: return _c
    _c["hot"] = vgrad(W, H, [(0, (20, 8, 8)), (0.6, (50, 14, 10)), (1, (24, 8, 8))])
    _c["cool"] = vgrad(W, H, [(0, (6, 16, 26)), (0.6, (10, 34, 48)), (1, (4, 14, 22))])
    _c["blob"] = radial_glow(40, (255, 255, 255, 255), 1.6)
    return _c


def frame(t):
    A = assets()
    k = calm(t); g = grow(t)
    c = Image.blend(A["hot"], A["cool"], k)
    # partikel di kanvas setengah resolusi, lalu diburamkan = cahaya
    hw, hh = W // 2, H // 2
    L = Image.new("RGBA", (hw, hh), (0, 0, 0, 0))
    blob = A["blob"]
    for i, (ph, sp, sx, wob, sz) in enumerate(PART):
        age = (ph + t * 0.55 * sp * (1 - 0.75 * k)) % 1.0
        # api: naik & menyempit
        fx = FX + sx * 95 * (1 - age) ** 0.7 * g + 26 * math.sin(t * 6 * sp + wob) * age
        fy = FY - age * 680 * g * (0.8 + 0.4 * sp)
        # air: riak horizontal
        wx = (ph * 1.35 - 0.175) * W + 30 * math.sin(t * 0.5 + wob)
        lane = int(sp * 10) % 10
        wy = FY - 80 + lane * 44 + 10 * math.sin(wx / 90 + t * 1.6 + lane)
        x = fx * (1 - k) + wx * k; y = fy * (1 - k) + wy * k
        heat = 1 - age
        col_f = mix((255, 60, 20), (255, 220, 120), heat ** 2)
        col = mix(col_f, mix(CALM, (220, 250, 255), 0.3 * math.sin(wob + t) + 0.3), k)
        a_f = math.sin(math.pi * age) * (0.55 + 0.45 * heat)
        a = a_f * (1 - k) + (0.35 + 0.25 * math.sin(t * 1.3 + wob)) * k
        s = sz * (1.6 - age) * (1 - k) + 0.7 * k
        if a <= 0.01: continue
        b = blob.resize((max(2, int(58 * s)), max(2, int(58 * s * (1 - 0.6 * k)))), Image.BILINEAR)
        tint = Image.new("RGBA", b.size, col + (0,)); tint.putalpha(b.getchannel("A").point(lambda v, a=a: int(v * a)))
        L.alpha_composite(tint, (int(x / 2 - b.width / 2), int(y / 2 - b.height / 2)))
    glow = L.filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR)
    sharp = L.filter(ImageFilter.GaussianBlur(2)).resize((W, H), Image.BILINEAR)
    c.alpha_composite(glow); c.alpha_composite(glow); c.alpha_composite(sharp)
    # bara kecil (api) / bintik cahaya (air)
    d = ImageDraw.Draw(c, "RGBA")
    for i in range(40):
        ph = (i * 0.137 + t * 0.21) % 1.0
        x = FX + 180 * math.sin(i * 2.3 + t * 0.7) * (0.4 + ph)
        y = FY - 100 - ph * 700
        if k < 1 and y > 720: d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 190, 110, int(200 * (1 - ph) * (1 - k) * g)))
    # pantulan air
    if k > 0:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for j in range(14):
            y = FY + 380 - 360 + j * 34 - 300 + 300
            amp = 6 + j * 1.5
            pts = [(x, y + amp * math.sin(x / (70 + j * 6) + t * (1.2 - j * 0.07) + j)) for x in range(0, W + 20, 20)]
            d.line(pts, fill=CALM + (int(70 * k * (1 - j / 15)),), width=2)
        c.alpha_composite(lay)

    card_intro(c, t, 32, "Doa Ketika Marah", "Satu kalimat yang memadamkan amarah", CREAM, EMBER, y=420)
    if not FLAGS["cover"]:
        a = window(t, *T_CUE, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Ketika amarah memuncak,", "serif", 60, CREAM, weight=600, shadow=4), W / 2, 330, a)
            paste(c, text_img("wajah memerah, dada bergemuruh…", "serif", 50, EMBER, weight=600, shadow=4), W / 2, 420, a)
            paste(c, text_img("ucapkan:", "sans", 34, CREAM, weight=500), W / 2, 500, a * 0.9)
        col_ac = mix(EMBER, CALM, k)
        for i, (s, e, _) in enumerate(SEQ):
            nxt = SEQ[i + 1][0] if i + 1 < len(SEQ) else t1 + 0.1
            phrase_block(c, *PH[:3], 360, window(t, s - 0.3, nxt, 0.4, 0.4), CREAM, col_ac, ar_font="amiri_b", ar_size=PH[3], shadow=5)
        ia = window(t, SEQ[0][0] - 0.3, t1 + 0.1, 0.4, 0.4)
        if ia > 0:
            k_ = sum(1 for s, e, _ in SEQ if t >= s)
            counter_dots(c, k_ - 1, 3, 650, col_ac, gap=46, r=10)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("…niscaya hilang", "serif", 66, CREAM, weight=600, shadow=4), W / 2, 360, a)
            paste(c, text_img("apa yang ia rasakan", "serif", 66, CALM, weight=600, shadow=4), W / 2, 450, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (60, 160, W - 60, 1000), (6, 18, 28), 232)
    card_text(c, t, *T_FAD, "“Sungguh aku mengetahui satu kalimat, seandainya ia mengucapkannya, niscaya hilang apa yang ia rasakan. Seandainya ia mengucapkan: A‘uudzu billaahi minasy syaithaanir rajiim.”",
              "HR. BUKHARI NO. 3282 · MUSLIM NO. 2610", CREAM, CALM, y=600, size=44, says="Ketika melihat seseorang yang sangat marah, Rasulullah shallallahu ‘alaihi wa sallam bersabda:")
    card_outro(c, t, *T_OUT, CREAM, CALM, dy=-420)
    watermark(c)
    return c


def audio():
    tt = np.arange(int(DUR * SR)) / SR
    k = np.clip((tt - SEQ[0][0] - 0.3) / (SEQ[2][1] + 0.2 - SEQ[0][0]), 0, 1)
    k = k * k * (3 - 2 * k)
    fire = noise_bed(DUR, 200, 3000, seed=321, lfo=0.6, depth=0.6) * 0.05
    rng = np.random.default_rng(3)
    crack = np.zeros_like(fire)
    for j in range(140):
        t0 = rng.uniform(0, SEQ[2][1]); place(crack, sfx("tick", j), t0, 0.12 * rng.uniform(0.3, 1), pan=rng.uniform(-0.5, 0.5))
    water = ocean(DUR, seed=322, period=5.5) * 0.035
    x = (fire + crack * 0.6) * (1 - k)[:, None] + water * k[:, None] + noise_bed(DUR, 50, 200, seed=323, lfo=0.05) * 0.03
    s = np.zeros_like(x)
    place(s, sfx("whoosh", 2), 0.3, 0.15)
    place(s, sfx("drop", 3), SEQ[2][1] + 0.3, 0.3)
    place(s, sfx("sparkle", 9), T_MSG[0], 0.3)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.12)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(x, s, ev, sfx_gain=0.8, duck=0.5)))


CAPTION = f"""
Doa Ketika Marah 🔥➜💧
Seri Dzikir Harian #32

{PH[0]}
{PH[1]}
Artinya: "{PH[2]}."

✨ Keutamaan
Sulaiman bin Shurad radhiyallahu 'anhu menceritakan: dua orang saling mencela di dekat Nabi shallallahu 'alaihi wa sallam, salah satunya marah hingga wajahnya memerah. Rasulullah shallallahu 'alaihi wa sallam bersabda: "Sungguh aku mengetahui satu kalimat, seandainya ia mengucapkannya, niscaya hilang apa yang ia rasakan. Seandainya ia mengucapkan: A'uudzu billaahi minasy syaithaanir rajiim." (HR. Bukhari no. 3282, Muslim no. 2610)

Marah itu wajar, yang penting jangan dikuasai olehnya. Padamkan dengan satu kalimat ini 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doaketikamarah #taawudz #redammarah #kontrolemosi #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 32", "sans", 32, EMBER, weight=700, track=7, shadow=4), W / 2, 160)
    paste(im, text_img("Sedang Marah?", "serif", 116, CREAM, weight=600, shadow=8), W / 2, 290)
    paste(im, text_img("ucapkan satu kalimat ini", "sans", 42, EMBER, weight=600, shadow=4), W / 2, 400)
    paste(im, text_img("أَعُوذُ بِاللهِ مِنَ الشَّيْطَانِ الرَّجِيمِ", "amiri_b", 76, CREAM, shadow=6), W / 2, 1520)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
