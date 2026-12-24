"""112 · Dzikir saat mendengar guruh (atsar 'Abdullah bin az-Zubair; Al-Muwaththa', Al-Adab al-Mufrad 723). Gaya: film noir hitam-putih — jendela bertirai kerai, hujan, kilat menyinari ruangan."""
from common import *
from common import _fft_filter
from PIL import ImageOps

NAME = "112_dzikir_saat_mendengar_guruh"
INK = (240, 240, 240); ACC = (200, 200, 200)
PH = [("سُبْحَانَ الَّذِي يُسَبِّحُ الرَّعْدُ بِحَمْدِهِ", "Subhaanalladzii yusabbihur ra‘du bihamdih", "Mahasuci (Allah) yang guruh bertasbih dengan memuji-Nya", 74),
      ("وَالْمَلَائِكَةُ مِنْ خِيفَتِهِ", "wal malaa-ikatu min khiifatih", "demikian pula para malaikat karena takut kepada-Nya", 92)]
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.6) for p in PH] * 3, 10.0, 1.9)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
WX0, WY0, WX1, WY1 = 170, 840, 910, 1560
# kilat: sebelum setiap frasa ke-1 (ganjil) & sesekali
FLASH = [SEQ[i][0] - 0.5 for i in range(0, len(SEQ), 2)] + [6.0, SEQ[3][1] + 0.8]


def flash(t):
    v = 0.0
    for f in FLASH:
        dt = t - f
        if 0 <= dt < 1.2:
            v = max(v, math.exp(-dt * 6) + 0.6 * math.exp(-abs(dt - 0.18) * 30))
    return clamp(v)


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(1121)
    # siluet kota luar jendela
    city = Image.new("L", (WX1 - WX0, WY1 - WY0), 0); dc = ImageDraw.Draw(city)
    x = 0
    while x < city.width:
        w = int(rng.uniform(50, 110)); h = int(rng.uniform(160, 420))
        dc.rectangle((x, city.height - h, x + w, city.height), fill=255)
        if rng.random() < 0.4: dc.rectangle((x + w / 2 - 3, city.height - h - 60, x + w / 2 + 3, city.height - h), fill=255)
        x += w + 4
    _c["city"] = city
    _c["bolt"] = []
    for k in range(4):
        pts = [(rng.uniform(150, 600), 0)]
        while pts[-1][1] < 360:
            px, py = pts[-1]; pts.append((px + rng.uniform(-50, 50), py + rng.uniform(30, 60)))
        _c["bolt"].append(pts)
    _c["drops"] = rng.uniform(0, 1, (160, 3))
    _c["grain"] = [rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    fl = 0.75 if cov else flash(t)
    amb = 26 + 10 * math.sin(t * 0.7)
    c = Image.new("RGBA", (W, H), (int(amb), int(amb), int(amb), 255)); d = ImageDraw.Draw(c, "RGBA")
    # langit luar
    sky = int(20 + 215 * fl)
    d.rectangle((WX0, WY0, WX1, WY1), fill=(sky, sky, sky))
    if fl > 0.3:
        bi = [i for i, f in enumerate(FLASH) if 0 <= t - f < 1.2]
        pts = A["bolt"][(bi[0] if bi else 0) % 4]
        lay = Image.new("RGBA", (WX1 - WX0, WY1 - WY0), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.line(pts, fill=(255, 255, 255, int(255 * fl)), width=6)
        c.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)), (WX0, WY0)); c.alpha_composite(lay, (WX0, WY0))
    cc = int(6 + 30 * fl)
    c.paste((cc, cc, cc, 255), (WX0, WY0), A["city"])
    # jendela-jendela kecil kota
    rng = np.random.default_rng(1122)
    for _ in range(40):
        x, y = rng.uniform(WX0 + 10, WX1 - 10), rng.uniform(WY1 - 380, WY1 - 20)
        if np.asarray(A["city"])[int(y - WY0), int(x - WX0)] > 0 and rng.random() < 0.6:
            g = int(150 + 60 * rng.random())
            d.rectangle((x, y, x + 8, y + 12), fill=(g, g, g))
    # hujan di kaca
    for fx, fy, fs in A["drops"]:
        x = WX0 + fx * (WX1 - WX0); y = WY0 + ((fy + t * (0.2 + 0.4 * fs)) % 1) * (WY1 - WY0)
        g = int(120 + 120 * fl)
        d.line([(x, y), (x - 3, y + 26 + 30 * fs)], fill=(g, g, g, 90), width=2)
    # kerai: bilah horizontal
    for k in range(18):
        y = WY0 + 20 + k * 40
        d.rectangle((WX0, y, WX1, y + 18), fill=(int(40 + 60 * fl),) * 3 + (230,))
    d.rectangle((WX0 - 20, WY0 - 20, WX1 + 20, WY0), fill=(14, 14, 14))
    d.rectangle((WX0 - 20, WY1, WX1 + 20, WY1 + 40), fill=(14, 14, 14))
    d.rectangle((WX0 - 20, WY0, WX0, WY1), fill=(14, 14, 14)); d.rectangle((WX1, WY0, WX1 + 20, WY1), fill=(14, 14, 14))
    # bayangan kerai di dinding saat kilat
    if fl > 0.05:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
        for k in range(18):
            y = 1640 + k * 22
            ds.polygon([(0, y), (W, y - 140), (W, y - 128), (0, y + 12)], fill=(255, 255, 255, int(70 * fl)))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)))
    # siluet orang berdiri dekat jendela (diam mendengar)
    px = 830
    d.ellipse((px - 46, 1260, px + 46, 1360), fill=(6, 6, 6))
    d.polygon([(px - 90, 1820), (px - 70, 1400), (px - 40, 1360), (px + 40, 1360), (px + 70, 1400), (px + 90, 1820)], fill=(6, 6, 6))
    # butiran film + vinyet
    g = A["grain"][int(t * 24) % 6]
    gr = Image.fromarray(np.clip(128 + g * 22, 0, 255).astype(np.uint8)).resize((W, H))
    c = Image.blend(c.convert("RGB"), Image.merge("RGB", (gr, gr, gr)), 0.07).convert("RGBA")
    vg = Image.new("L", (W, H), 0); ImageDraw.Draw(vg).ellipse((-200, -100, W + 200, H + 100), fill=255)
    vg = vg.filter(ImageFilter.GaussianBlur(160))
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 255)); dark.putalpha(ImageOps.invert(vg).point(lambda v: int(v * 0.8)))
    c.alpha_composite(dark)
    card_intro(c, t, 112, "Saat Mendengar Guruh", "Dzikir para sahabat ketika langit bergemuruh", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Guruh menggelegar…", "serif", 70, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("diamlah sejenak, lalu bertasbih", "hand", 58, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 3, 380, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nq - 1) // 2, 3, 680, ACC, gap=46, r=9)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Guruh pun bertasbih", "serif", 76, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("memuji Allah", "serif", 76, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (10, 10, 10), 245)
    card_text(c, t, *T_FAD, "Apabila ‘Abdullah bin az-Zubair mendengar guruh, ia berhenti berbicara lalu mengucapkan: “Subhaanalladzii yusabbihur ra‘du bihamdihi wal malaa-ikatu min khiifatih.” Lafaz ini diambil dari QS. Ar-Ra‘d: 13.",
              "AL-MUWATHTHA’ · AL-ADAB AL-MUFRAD NO. 723", INK, ACC, y=900, size=46, label="ATSAR SAHABAT", says="Dari ‘Amir bin ‘Abdillah bin az-Zubair:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    rain = noise_bed(DUR, 800, 7000, seed=1121, lfo=0.1, depth=0.3) * 0.018
    x = rain.astype(np.float32)
    # piano noir: nada rendah jarang
    pn = np.zeros(m)
    for k, f in enumerate([110, 130.8, 98, 123.5, 110, 146.8, 98, 87.3] * 4):
        st = 3 + k * 3.4
        if st > DUR - 4: break
        a = int(st * SR); n = int(3.0 * SR); uu = np.arange(n) / SR
        b = min(m, a + n)
        pn[a:b] += ((np.sin(2 * np.pi * f * uu) + 0.4 * np.sin(2 * np.pi * f * 2 * uu) + 0.15 * np.sin(2 * np.pi * f * 3 * uu)) * np.exp(-uu * 1.3) * 0.02)[:b - a]
    x += np.stack([pn, pn * 0.9], 1).astype(np.float32)
    s = np.zeros_like(x)
    rng = np.random.default_rng(1123)
    for f in FLASH:   # guruh: noise rendah bergulung
        n = int(3.5 * SR); uu = np.arange(n) / SR
        th = _fft_filter(rng.standard_normal(n), 20, 220) * (np.exp(-uu * 1.2) * (1 - np.exp(-uu * 12))) * 0.09
        crack = _fft_filter(rng.standard_normal(n), 1000, 6000) * np.exp(-uu * 18) * 0.03
        place(s, np.stack([th + crack, th * 0.9 + crack], 1).astype(np.float32), f + 0.25, 1.0)
    ev = [(st, nm) for st, e, nm in SEQ]
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.06)
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Dzikir Saat Mendengar Guruh ⛈️
Seri Dzikir Harian #112

{PH[0][0]} {PH[1][0]}

{PH[0][1]}, {PH[1][1]}.

Artinya: "{PH[0][2]}, {PH[1][2]}."

📖 Atsar
Dari 'Amir bin 'Abdillah bin az-Zubair: Apabila ayahnya, 'Abdullah bin az-Zubair radhiyallahu 'anhuma, mendengar guruh, ia berhenti berbicara lalu mengucapkan dzikir ini. (Al-Muwaththa' karya Imam Malik; Al-Adab al-Mufrad no. 723, dinilai shahih mauquf oleh al-Albani)

Lafaz dzikir ini diambil dari QS. Ar-Ra'd: 13. Ketika langit bergemuruh, berhentilah sejenak dan ingat kebesaran Allah 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doapetir #doaguruh #hujan #dzikirhujan #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 112", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Saat Mendengar", "serif", 116, INK, weight=600), W / 2, 335)
    paste(im, text_img("Guruh", "serif", 140, ACC, weight=600), W / 2, 465)
    paste(im, text_img("yusabbihur ra‘du bihamdih", "hand", 60, INK), W / 2, 595)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
