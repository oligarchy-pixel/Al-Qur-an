"""27 · Doa masuk & keluar kamar mandi (HR. Bukhari 142, Muslim 375; Abu Dawud 30, Tirmidzi 7). Gaya: geometris minimalis terang, perisai yang berubah menjadi tetes air."""
from common import *

NAME = "27_doa_masuk_keluar_kamar_mandi"
PAPER = (240, 236, 228); NAVY = (26, 40, 70); TERRA = (206, 96, 64); TEAL = (40, 140, 150)
PH1 = ("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْخُبُثِ وَالْخَبَائِثِ", "Allaahumma innii a‘uudzu bika minal khubutsi wal khabaa-its",
       "Ya Allah, aku berlindung kepada-Mu dari setan laki-laki dan setan perempuan", 70)
PH2 = ("غُفْرَانَكَ", "Ghufraanak", "Aku memohon ampunan-Mu", 120)
SEQ1, t1 = seq(["wc1", "wc1"], 6.0, 2.2)
T_SHIELD = (4.4, 6.6)
T_REPEL = (SEQ1[0][0] + 0.4, SEQ1[0][0] + 2.6)
T_MORPH = (t1 + 0.2, t1 + 2.0)
SEQ2, t2 = seq(["wc2", "wc2", "wc2"], T_MORPH[1] + 0.8, 2.0)
T_F1 = (t2 + 0.3, t2 + 7.8)
T_F2 = (T_F1[1] + 0.1, T_F1[1] + 6.6)
T_OUT = (T_F2[1] + 0.1, T_F2[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY = W / 2, 780
NP = 160


def resample(pts, n=NP):
    pts = pts + [pts[0]]
    seg = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    tot = sum(seg); out = []; i = 0; acc = 0
    for k in range(n):
        target = tot * k / n
        while acc + seg[i] < target: acc += seg[i]; i += 1
        u = (target - acc) / max(seg[i], 1e-6)
        out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u))
    return out


def shield_pts():
    p = [(0, -260)]
    for k in range(1, 20):
        u = k / 20; p.append((210 * math.sin(u * math.pi / 2), -260 + 40 * u))
    p += [(210, -220), (205, -40)]
    for k in range(1, 30):
        u = k / 30; p.append((205 * math.cos(u * math.pi / 2) ** 0.9, -40 + 300 * math.sin(u * math.pi / 2) ** 1.2))
    p.append((0, 270))
    right = p[1:-1]
    left = [(-x, y) for x, y in reversed(right)]
    return [p[0]] + right + [(0, 270)] + left


def drop_pts():
    p = []
    for k in range(80):
        a = k / 80 * 2 * math.pi
        if a < math.pi:   # bagian bawah bulat
            pass
        r = 170
        x = r * math.sin(a); y = 90 - r * math.cos(a)
        if math.cos(a) > 0.25:   # meruncing ke atas
            s = (math.cos(a) - 0.25) / 0.75
            x *= (1 - s) ** 1.3
            y = 90 - r * math.cos(a) - 140 * s ** 1.4
        p.append((x, y))
    p = [(x, -y + 20) for x, y in p]
    p = [(x, -yy) for x, yy in p]
    return p


SH = resample(shield_pts())
start = min(range(NP), key=lambda i: SH[i][1])
SH = SH[start:] + SH[:start]
DR = resample(drop_pts())
start = min(range(NP), key=lambda i: DR[i][1])
DR = DR[start:] + DR[:start]

rng = np.random.default_rng(27)
PARTS = [(rng.uniform(0, 6.28), rng.uniform(300, 470), rng.uniform(5, 13), rng.uniform(0.2, 0.6), rng.integers(0, 2)) for _ in range(46)]


def morph_k(t):
    return 0.0 if FLAGS["cover"] else ease(lin(t, *T_MORPH))


_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 6, 2, seed=27)
    a = np.zeros((H, W, 4), np.float32)
    for ch in range(3): a[..., ch] = PAPER[ch] * (0.975 + 0.035 * n)
    a[..., 3] = 255
    bg = Image.fromarray(a.astype(np.uint8))
    d = ImageDraw.Draw(bg)
    # elemen geometris dekoratif
    d.ellipse((-260, 1760, 140, 2160), fill=(226, 218, 204))
    d.pieslice((820, -120, 1200, 260), 90, 180, fill=(228, 210, 196))
    _c["bg"] = bg
    return _c


def frame(t):
    A = assets()
    c = A["bg"].copy()
    S = 2
    k = morph_k(t)
    lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # partikel "gangguan" yang terpental
    rep = 1.0 if FLAGS["cover"] else ease_out(lin(t, *T_REPEL))
    pa = (1 - rep) * (0 if k > 0 else 1) if not FLAGS["cover"] else 0
    if pa > 0.01:
        for a0, r0, sz, sp, kind in PARTS:
            a = a0 + t * sp
            r = r0 + rep * 600
            x, y = CX + r * math.cos(a), CY + r * math.sin(a) * 1.1
            jit = 4 * math.sin(t * 9 + a0 * 7)
            col = (60, 60, 70, int(200 * pa))
            if kind: d.rectangle(((x - sz + jit) * S, (y - sz) * S, (x + sz + jit) * S, (y + sz) * S), fill=col)
            else: d.polygon([((x + jit) * S, (y - sz * 1.2) * S), ((x + sz + jit) * S, (y + sz) * S), ((x - sz + jit) * S, (y + sz) * S)], fill=col)
    # bentuk utama: perisai -> tetes air
    bk = 1.0 if FLAGS["cover"] else ease(lin(t, *T_SHIELD))
    if bk > 0:
        pts = [(CX + (sx + (dx - sx) * k) * (0.6 + 0.4 * back_out(bk)), CY + (sy + (dy - sy) * k) * (0.6 + 0.4 * back_out(bk))) for (sx, sy), (dx, dy) in zip(SH, DR)]
        col = mix(NAVY, TEAL, k)
        # bayangan geser
        d.polygon([((x + 18) * S, (y + 22) * S) for x, y in pts], fill=(0, 0, 0, int(40 * bk)))
        d.polygon([(x * S, y * S) for x, y in pts], fill=col + (int(255 * bk),))
        # garis dalam
        inner = [(CX + (x - CX) * 0.84, CY + (y - CY) * 0.84 + 6) for x, y in pts]
        d.line([(x * S, y * S) for x, y in inner + [inner[0]]], fill=(255, 255, 255, int(110 * bk)), width=3 * S)
    c.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    # simbol di tengah: gembok kunci (fase 1) / riak air (fase 2)
    if bk > 0:
        a1 = bk * (1 - k)
        if a1 > 0:
            L = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
            d.arc(((CX - 54) * S, (CY - 120) * S, (CX + 54) * S, (CY - 10) * S), 180, 360, fill=PAPER + (255,), width=16 * S)
            d.line([((CX - 54) * S, (CY - 66) * S), ((CX - 54) * S, (CY - 20) * S)], fill=PAPER + (255,), width=16 * S)
            d.line([((CX + 54) * S, (CY - 66) * S), ((CX + 54) * S, (CY - 20) * S)], fill=PAPER + (255,), width=16 * S)
            d.rounded_rectangle(((CX - 82) * S, (CY - 24) * S, (CX + 82) * S, (CY + 104) * S), 18 * S, fill=TERRA + (255,))
            d.ellipse(((CX - 14) * S, (CY + 16) * S, (CX + 14) * S, (CY + 44) * S), fill=NAVY + (255,))
            d.rectangle(((CX - 6) * S, (CY + 36) * S, (CX + 6) * S, (CY + 76) * S), fill=NAVY + (255,))
            c.alpha_composite(fade(L.resize((W, H), Image.LANCZOS), a1))
        if k > 0:
            L = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
            for j in range(3):
                u = ((t * 0.5 + j / 3) % 1.0)
                rx, ry = 40 + u * 120, 12 + u * 36
                d.ellipse(((CX - rx) * S, (CY + 120 - ry) * S, (CX + rx) * S, (CY + 120 + ry) * S), outline=(255, 255, 255, int(200 * (1 - u) * k)), width=4 * S)
            d.ellipse(((CX - 70) * S, (CY - 60) * S, (CX - 30) * S, (CY + 20) * S), fill=(255, 255, 255, int(120 * k)))
            c.alpha_composite(L.resize((W, H), Image.LANCZOS))

    card_intro(c, t, 27, "Doa Masuk & Keluar WC", "Perlindungan & permohonan ampun", NAVY, TERRA, y=1610)
    if not FLAGS["cover"]:
        a = window(t, SEQ1[0][0] - 0.8, t1 + 0.2, 0.5, 0.5)
        paste(c, text_img("SEBELUM MASUK", "sans", 36, TERRA, weight=800, track=8), W / 2, 170, a)
        paste(c, text_img("kamar mandi / tempat buang hajat", "sans", 30, NAVY, weight=500), W / 2, 225, a)
        a = window(t, SEQ2[0][0] - 1.0, t2 + 0.2, 0.5, 0.5)
        paste(c, text_img("SETELAH KELUAR", "sans", 36, TEAL, weight=800, track=8), W / 2, 170, a)
        paste(c, text_img("ucapkan satu kata ini", "sans", 30, NAVY, weight=500), W / 2, 225, a)
        show_seq(c, t, SEQ1, [PH1, PH1], 1300 + 260, NAVY, TERRA, t1 + 0.2)
        show_seq(c, t, SEQ2, [PH2] * 3, 1300 + 240, NAVY, TEAL, t2 + 0.2)
        for SQ in (SEQ1, SEQ2):
            paste(c, text_img("Ulangi bersama", "hand", 46, TERRA), W / 2, 1400, window(t, SQ[1][0] - 0.3, SQ[-1][1] + 0.6, 0.4, 0.4))
    for T_, quote, src, says in ((T_F1, "Apabila Nabi shallallahu ‘alaihi wa sallam masuk ke tempat buang hajat, beliau mengucapkan: “Allaahumma innii a‘uudzu bika minal khubutsi wal khabaa-its.”", "HR. BUKHARI NO. 142 · MUSLIM NO. 375", "Anas bin Malik radhiyallahu ‘anhu berkata:"),
                                 (T_F2, "Apabila Nabi shallallahu ‘alaihi wa sallam keluar dari tempat buang hajat, beliau mengucapkan: “Ghufraanak.”", "HR. ABU DAWUD NO. 30 · TIRMIDZI NO. 7", "Aisyah radhiyallahu ‘anha berkata:")):
        dark_panel(c, window(t, *T_, 0.7, 0.6), (60, 300, W - 60, 1300), PAPER, 245)
        card_text(c, t, *T_, quote, src, NAVY, TERRA, y=800, size=46, label="DALIL", says=says)
    card_outro(c, t, *T_OUT, NAVY, TERRA, dy=640)
    watermark(c, col=NAVY)
    return c


def audio():
    x = noise_bed(DUR, 200, 2500, seed=271, lfo=0.06, depth=0.3) * 0.02
    s = np.zeros_like(x)
    place(s, sfx("whoosh", 1), T_SHIELD[0], 0.15)
    place(s, sfx("thump", 2), T_SHIELD[1] - 0.6, 0.3)
    place(s, sfx("whoosh", 4), T_REPEL[0], 0.2)
    place(s, sfx("drop", 3), T_MORPH[1] - 0.4, 0.3)
    for j in range(5):
        place(s, sfx("drop", 10 + j), T_MORPH[1] + 0.6 + j * 2.4, 0.08, pan=(j - 2) / 3)
    place(s, sfx("whoosh"), T_F1[0] - 0.3, 0.12)
    ev = [(st, nm) for st, e, nm in SEQ1 + SEQ2]
    return master(fade_audio(with_voice(reverb(x, 1.2, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Masuk & Keluar Kamar Mandi 🚿
Seri Dzikir Harian #27

Sebelum masuk:
{PH1[0]}
{PH1[1]}
Artinya: "{PH1[2]}."

Setelah keluar:
{PH2[0]}
{PH2[1]} — "{PH2[2]}."

📖 Dalil
Anas bin Malik radhiyallahu 'anhu berkata: Apabila Nabi shallallahu 'alaihi wa sallam masuk ke tempat buang hajat, beliau mengucapkan: "Allaahumma innii a'uudzu bika minal khubutsi wal khabaa-its." (HR. Bukhari no. 142, Muslim no. 375)

Aisyah radhiyallahu 'anha berkata: Apabila Nabi shallallahu 'alaihi wa sallam keluar dari tempat buang hajat, beliau mengucapkan: "Ghufraanak." (HR. Abu Dawud no. 30, Tirmidzi no. 7)

Doa dibaca sebelum masuk, bukan di dalam kamar mandi. Kecil, tapi melindungi 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doamasukwc #doakamarmandi #ghufranak #doaharian #dzikir #dzikirharian #amalanharian #sunnah #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 27", "sans", 32, TERRA, weight=800, track=7), W / 2, 150)
    paste(im, text_img("Doa Masuk & Keluar", "serif", 92, NAVY, weight=700), W / 2, 260)
    paste(im, text_img("Kamar Mandi", "serif", 92, NAVY, weight=700), W / 2, 360)
    paste(im, text_img("dibaca sebelum masuk, bukan di dalam", "sans", 36, TERRA, weight=600), W / 2, 1450)
    paste(im, text_img("غُفْرَانَكَ", "amiri_b", 110, NAVY), W / 2, 1600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
