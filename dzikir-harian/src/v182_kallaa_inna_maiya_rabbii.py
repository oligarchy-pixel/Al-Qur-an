"""182 · “Kallaa, inna ma‘iya rabbii sayahdiin” (QS. Asy-Syu‘ara: 61–63). Gaya: diorama kertas berlapis (paper-cut) — gelombang laut bertumpuk dengan bayangan; tiap bacaan membelah lapisan ke kiri-kanan hingga terbuka jalan kering bercahaya di tengah."""
from common import *
from rich import *

NAME = "182_kallaa_inna_maiya_rabbii"
INK = (244, 250, 252); ACC = (255, 214, 130); BG = (12, 40, 60)
PH = [("كَلَّا", "Kallaa", "Sekali-kali tidak (kita tidak akan tersusul)!", 150),
      ("إِنَّ مَعِيَ رَبِّي سَيَهْدِينِ", "inna ma‘iya rabbii sayahdiin", "Sesungguhnya Tuhanku bersamaku, Dia akan memberi petunjuk kepadaku", 108)]
REPS = 6
E = dict(no=182, title="Tuhanku Bersamaku", sub="Keyakinan Nabi Musa di tepi lautan",
         story=[("Di depan: lautan luas tak bertepi.", "Di belakang: Fir‘aun dan bala tentaranya…"),
                ("Kaumnya panik: “Kita pasti tersusul!”", "Logika manusia berkata: tamat sudah"),
                ("Nabi Musa menjawab dengan yakin:", "“Sekali-kali tidak! Tuhanku bersamaku.”")],
         words=[("كَلَّا", "sekali-kali tidak"), ("إِنَّ", "sesungguhnya"), ("مَعِيَ", "bersamaku"), ("رَبِّي", "Tuhanku"), ("سَيَهْدِينِ", "akan memberiku petunjuk")],
         points=["Ucapkan saat terhimpit dan semua jalan tampak buntu.",
                 "Yakin kepada Allah bukan berarti diam: Musa tetap memukulkan tongkatnya.",
                 "Pertolongan Allah sering datang di saat paling genting."],
         msg=("Saat semua jalan tertutup,", "Allah mampu membelah lautan"),
         dalil="Allah Ta‘ala berfirman: “Maka ketika kedua golongan itu saling melihat, berkatalah pengikut-pengikut Musa: ‘Kita benar-benar akan tersusul.’ Musa menjawab: ‘Sekali-kali tidak! Sesungguhnya Tuhanku bersamaku, Dia akan memberi petunjuk kepadaku.’ Lalu Kami wahyukan kepada Musa: ‘Pukullah lautan itu dengan tongkatmu.’ Maka terbelahlah lautan itu, dan tiap-tiap belahan seperti gunung yang besar.”",
         src="QS. ASY-SYU‘ARA: 61–63", says="", panel=(8, 28, 42), dsize=38, dot_y=690)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
NL = 7

_c = {}
def wave_layer(k, side, rng):
    col = mix((40, 150, 170), (8, 40, 70), k / (NL - 1))
    yb = 900 + k * 130
    L = Image.new("RGBA", (W + 400, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    pts = []
    ph = rng.uniform(0, 6); fr = rng.uniform(0.012, 0.02)
    for x in range(0, W + 410, 8):
        y = yb - 36 * math.sin(x * fr + ph) - 14 * math.sin(x * fr * 2.7 + ph * 2)
        pts.append((x, y))
    d.polygon(pts + [(W + 400, H), (0, H)], fill=col + (255,))
    for q in range(3):  # buih kertas
        pp = [(x, y + 10 + q * 22) for x, y in pts[::2]]
        d.line(pp, fill=mix(col, (255, 255, 255), 0.35 - q * 0.1) + (255,), width=3)
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0))
    sh.paste((0, 10, 20, 150), (0, 0), L.split()[3])
    out = Image.new("RGBA", L.size, (0, 0, 0, 0))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (0, -12))
    out.alpha_composite(L)
    return out


def assets():
    if _c: return _c
    rng = np.random.default_rng(182)
    bg = vgrad(W, H, [(0, (10, 22, 46)), (0.45, (40, 60, 100)), (0.6, (230, 170, 120)), (1, (210, 170, 120))])
    d = ImageDraw.Draw(bg)
    # jalan pasir
    d.polygon([(470, 900), (610, 900), (900, H), (180, H)], fill=(222, 190, 140))
    for k in range(18): y = 900 + k * 60; w = 70 + k * 20; d.line([(540 - w, y), (540 + w, y)], fill=(204, 170, 120), width=2)
    _c["bg"] = bg
    _c["L"] = [wave_layer(k, 0, rng) for k in range(NL)]
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    op = 1.0 if cov else ease(clamp(P * 1.15))
    g = op
    paste(c, radial_glow(320, (255, 230, 170, int(220 * g)), 1.5), 540, 900)
    for k, L in enumerate(A["L"]):
        bob = 0 if cov else 8 * math.sin(t * 0.9 + k)
        gap = op * (120 + k * 70)
        # kiri
        left = L.crop((200, 0, 200 + W, H))
        lm = Image.new("L", (W, H), 0); ImageDraw.Draw(lm).rectangle((0, 0, W // 2, H), fill=255)
        lp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lp.paste(left, (0, 0), lm)
        rp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rm = Image.new("L", (W, H), 0); ImageDraw.Draw(rm).rectangle((W // 2, 0, W, H), fill=255); rp.paste(left, (0, 0), rm)
        # dinding air (sisi belahan) saat terbuka
        if gap > 2:
            col = mix((40, 150, 170), (8, 40, 70), k / (NL - 1))
            ww = int(min(gap, 16 + k * 8)); y0 = 900 + k * 130 - 34
            wl = Image.new("RGBA", (ww, H - y0), (0, 0, 0, 0)); wa = np.zeros((H - y0, ww, 4), np.uint8)
            gx = np.linspace(0, 1, ww)[None, :, None]
            cc = np.array(mix(col, (0, 0, 0), 0.25))[None, None] * (1 - gx) + np.array(mix(col, (200, 240, 250), 0.25))[None, None] * gx
            wa[..., :3] = np.clip(cc, 0, 255).astype(np.uint8); wa[..., 3] = 255
            wl = Image.fromarray(wa, "RGBA")
            lp.alpha_composite(wl, (W // 2 - ww, y0)); rp.alpha_composite(wl.transpose(Image.FLIP_LEFT_RIGHT), (W // 2, y0))
            ImageDraw.Draw(lp).line([(W // 2 - ww, y0), (W // 2, y0)], fill=(230, 250, 255, 255), width=3)
            ImageDraw.Draw(rp).line([(W // 2, y0), (W // 2 + ww, y0)], fill=(230, 250, 255, 255), width=3)
        c.alpha_composite(lp, (int(-gap), int(bob)))
        c.alpha_composite(rp, (int(gap), int(-bob)))
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    sea = noise_bed(DUR, 60, 900, seed=1821, lfo=0.09, depth=0.8) * 0.02
    x = pad_bed(DUR, ((73.4, 0.45), (110, 0.3), (146.8, 0.2), (220, 0.08)), 0.011) + sea.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("whoosh", 1822 + i), st + 0.2, 0.07, (-1) ** i * 0.5)
    place(s, sfx("thump", 1840), SEQ[0][0], 0.15)
    rich_sfx(s, T, E["words"], E["points"], 1900)
    return finish(x, s, SEQ, (1.8, 0.25))


CAPTION = make_caption(182, "Tuhanku Bersamaku: Keyakinan Nabi Musa", "🌊", PH,
    "Sekali-kali tidak! Sesungguhnya Tuhanku bersamaku, Dia akan memberi petunjuk kepadaku.",
    "Allah Ta'ala berfirman: \"Pengikut Musa berkata: 'Kita benar-benar akan tersusul.' Musa menjawab: 'Sekali-kali tidak! Sesungguhnya Tuhanku bersamaku, Dia akan memberi petunjuk kepadaku.' Lalu Kami wahyukan kepada Musa: 'Pukullah lautan itu dengan tongkatmu.' Maka terbelahlah lautan itu…\" (QS. Asy-Syu'ara: 61–63)",
    E["words"], E["points"], "#nabimusa #yakin #tawakal #kisahnabi #putusasa")


def cover(im):
    std_cover(im, BG, 182, "Tuhanku", "Bersamaku", "keyakinan Nabi Musa di tepi lautan", INK, ACC, 120, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
