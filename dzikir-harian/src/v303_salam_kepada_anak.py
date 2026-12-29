"""303 · Kebiasaan Nabi: mengucapkan salam kepada anak-anak — Anas bin Malik melewati anak-anak lalu memberi salam, dan berkata: Nabi melakukannya (HR. Bukhari no. 6247); “Afsyus salaama bainakum” (HR. Muslim no. 54).
Gaya: gambar krayon anak — langit biru diarsir krayon, matahari tersenyum bergaris, rumah-rumah dan pohon sederhana; balon kata “Assalaamu ‘alaikum” beterbangan dari kiri ke kanan. Tanpa wajah manusia."""
from rich3 import *

NAME = "303_salam_kepada_anak"
INK = (50, 50, 70); ACC = (226, 80, 70); BG = (250, 246, 236)
PH = [("مَرَّ عَلَىٰ صِبْيَانٍ فَسَلَّمَ عَلَيْهِمْ", "Marra ‘alaa shibyaanin fa sallama ‘alaihim", "Beliau melewati anak-anak, lalu mengucapkan salam kepada mereka", 96),
      ("أَفْشُوا السَّلَامَ بَيْنَكُمْ", "Afsyus salaama bainakum", "Sebarkanlah salam di antara kalian", 112)]
REPS = 6
E = dict(no=303, title="Salam untuk Anak-Anak", sub="Kebiasaan Rasulullah kepada yang kecil",
         story=[("Anas bin Malik berjalan melewati sekelompok anak-anak", "yang sedang bermain."),
                ("Ia berhenti dan mengucapkan salam kepada mereka.", "Lalu berkata:"),
                ("“Dahulu Nabi shallallahu ‘alaihi wa sallam", "juga melakukan hal ini.”")],
         words=[("مَرَّ", "melewati"), ("صِبْيَانٍ", "anak-anak"), ("فَسَلَّمَ", "lalu memberi salam"),
                ("أَفْشُوا", "sebarkanlah"), ("السَّلَامَ", "salam")],
         tips=["Ucapkan salam lebih dulu kepada anak-anak", "Turunkan badan, sapa dengan lembut",
               "Ajarkan anak menjawab salam", "Salam saat masuk rumah, walau hanya ada anak",
               "Salam menumbuhkan rasa dihargai", "Tebar salam, tumbuhkan cinta"],
         msg=("Salam kecil untuk hati yang kecil", "rendah hati dan kasih sayang Nabi"),
         dalil="Dari Anas bin Malik radhiyallahu ‘anhu, bahwa ia melewati anak-anak lalu mengucapkan salam kepada mereka, dan berkata: “Dahulu Nabi shallallahu ‘alaihi wa sallam melakukannya.”",
         src="HR. BUKHARI NO. 6247", says="", dsize=44,
         virt=[("Kalian tidak akan masuk surga hingga beriman, dan tidak beriman hingga saling mencintai. Maukah kutunjukkan sesuatu yang membuat kalian saling mencintai? Sebarkanlah salam di antara kalian.", "HR. MUSLIM NO. 54"),
               ("Bukan termasuk golongan kami orang yang tidak menyayangi yang kecil dan tidak menghormati yang besar.", "HR. TIRMIDZI NO. 1919")],
         when=[("BERTEMU ANAK-ANAK", "Di jalan, di masjid, di sekolah"),
               ("MASUK RUMAH", "Salam kepada keluarga, termasuk anak-anak"),
               ("SETIAP PERTEMUAN", "Mendahului salam adalah keutamaan")],
         points=["Nabi tidak hanya memberi salam kepada orang dewasa.",
                 "Salam kepada anak menumbuhkan adab dan rasa dihargai.",
                 "Menyebarkan salam adalah jalan menuju saling mencintai."],
         reflect="Sudahkah aku mengucapkan salam kepada anak-anak di sekitarku hari ini?",
         panel=(252, 248, 238, 236), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.8) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}


def crayon_fill(img, poly, col, seed, step=7, ang=0.5, a=200):
    """arsiran krayon: garis-garis miring kasar di dalam poligon"""
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    l = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    rng = np.random.default_rng(seed)
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    L = (x1 - x0) + (y1 - y0)
    for k in np.arange(-L, L, step):
        jx = rng.normal(0, 1.5)
        d.line([(x0 + k + jx, y1 + 10), (x0 + k + L * ang + jx, y0 - 10 - L * ang * 0 + (y1 - y0) * 0 - L * ang * 0.0 - (L * ang))], fill=col + (int(a * rng.uniform(0.6, 1)),), width=int(rng.integers(3, 6)))
    l.putalpha(Image.fromarray(np.minimum(np.array(l.split()[3]), np.array(m))))
    img.alpha_composite(l)


def outline(d, pts, col, w=5, seed=0):
    rng = np.random.default_rng(seed)
    for r in range(2):
        d.line([(x + rng.normal(0, 1.4), y + rng.normal(0, 1.4)) for x, y in pts], fill=col, width=w, joint="curve")


def assets():
    if _c: return _c
    n = value_noise(W, H, 6, 2, 3031)
    arr = np.array(BG)[None, None] * (0.96 + 0.05 * n[..., None])
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    crayon_fill(im, [(40, 820), (W - 40, 820), (W - 40, 1500), (40, 1500)], (110, 170, 230), 1, 9, 0.35, 150)
    crayon_fill(im, [(40, 1500)] + [(x, 1470 + 30 * math.sin(x / 140)) for x in range(40, W - 39, 40)] + [(W - 40, 1500), (W - 40, 1740), (40, 1740)], (120, 190, 90), 2, 8, 0.4, 190)
    d = ImageDraw.Draw(im)
    # rumah-rumah
    for i, (hx, col, roof) in enumerate([(200, (240, 180, 90), (210, 70, 60)), (820, (240, 140, 160), (120, 90, 180))]):
        body = [(hx - 110, 1290), (hx + 110, 1290), (hx + 110, 1500), (hx - 110, 1500)]
        crayon_fill(im, body, col, 10 + i, 7, 0.6, 210)
        rf = [(hx - 140, 1295), (hx, 1170), (hx + 140, 1295)]
        crayon_fill(im, rf, roof, 20 + i, 6, 0.3, 230)
        d = ImageDraw.Draw(im)
        outline(d, body + [body[0]], (60, 50, 60), 5, 30 + i); outline(d, rf + [rf[0]], (60, 50, 60), 5, 40 + i)
        d.rectangle((hx - 30, 1410, hx + 30, 1500), outline=(60, 50, 60), width=5)
        d.rectangle((hx + 45, 1330, hx + 95, 1380), outline=(60, 50, 60), width=4)
    # pohon
    for tx in (500, 600):
        crayon_fill(im, [(tx - 14, 1360), (tx + 14, 1360), (tx + 14, 1490), (tx - 14, 1490)], (140, 90, 50), 50 + tx, 5, 0.2, 230)
        cpoly = [(tx + 80 * math.cos(a) * (1 + 0.12 * math.sin(a * 5)), 1300 + 80 * math.sin(a) * (1 + 0.12 * math.sin(a * 5))) for a in np.linspace(0, 6.28, 30)]
        crayon_fill(im, cpoly, (60, 150, 70), 60 + tx, 6, 0.5, 220)
        d = ImageDraw.Draw(im); outline(d, cpoly + [cpoly[0]], (40, 90, 40), 4, tx)
    _c["bg"] = im
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    P = 0.7 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = A["bg"].copy(); d = ImageDraw.Draw(c)
    # matahari krayon berputar perlahan
    sx, sy = 880, 950
    d.ellipse((sx - 60, sy - 60, sx + 60, sy + 60), fill=(255, 210, 70))
    outline(d, [(sx + 60 * math.cos(a), sy + 60 * math.sin(a)) for a in np.linspace(0, 6.3, 30)], (230, 140, 40), 5, 7)
    for k in range(12):
        a = k * math.pi / 6 + tt * 0.1
        d.line([(sx + 80 * math.cos(a), sy + 80 * math.sin(a)), (sx + 120 * math.cos(a), sy + 120 * math.sin(a))], fill=(240, 160, 40), width=6)
    # awan
    for k, (cx, cy) in enumerate([(200, 920), (520, 1000)]):
        x = cx + 30 * math.sin(tt * 0.15 + k)
        for dx, r in ((-40, 36), (0, 50), (44, 38)):
            d.ellipse((x + dx - r, cy - r, x + dx + r, cy + r), fill=(255, 255, 255))
    # balon kata salam beterbangan
    nb = 5
    on = clamp(P / 0.85) * nb
    f = font("hand", 40, 700); fa = font("amiri", 40, 700)
    for k in range(nb):
        q = clamp(on - k)
        if q <= 0: continue
        bx = 160 + k * 190 + 10 * math.sin(tt * 0.5 + k); by = 1590 - 260 * ease(q) - (k % 2) * 80 + 8 * math.sin(tt * 0.7 + k)
        txt = "Assalaamu ‘alaikum" if k % 2 == 0 else "السَّلَامُ عَلَيْكُمْ"
        ff = f if k % 2 == 0 else fa
        tw = d.textlength(txt, font=ff) + 40
        col = [(255, 240, 160), (255, 200, 210), (200, 230, 255), (210, 255, 200), (255, 220, 180)][k]
        x0 = clamp(bx - tw / 2, 50, W - 50 - tw)
        d.rounded_rectangle((x0, by - 36, x0 + tw, by + 36), 30, fill=col, outline=(60, 50, 60), width=4)
        d.polygon([(x0 + 40, by + 34), (x0 + 70, by + 34), (x0 + 30, by + 70)], fill=col, outline=(60, 50, 60))
        d.text((x0 + tw / 2, by), txt, font=ff, fill=(60, 50, 70), anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3030, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("pop", "pen"))


CAPTION = make_caption2(E, "🖍️", PH,
    "Beliau melewati anak-anak, lalu mengucapkan salam kepada mereka. · Sebarkanlah salam di antara kalian.",
    "Dari Anas bin Malik: ia melewati anak-anak lalu memberi salam, dan berkata: \"Kaanan nabiyyu shallallahu 'alaihi wa sallam yaf'aluh.\" (HR. Bukhari no. 6247). Nabi bersabda: \"Afsyus salaama bainakum.\" (HR. Muslim no. 54)",
    "#salam #adabanak #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 303, "Salam untuk", "Anak-Anak", "afsyus salaama bainakum", INK, ACC, 136, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
