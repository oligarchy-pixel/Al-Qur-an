"""173 · "Qadarullaahi wa maa syaa-a fa‘al" (HR. Muslim no. 2664). Gaya: kintsugi — mangkuk keramik retak saat musibah, lalu tiap bacaan mengisi retakannya dengan emas hingga lebih indah dari semula."""
from common import *
from rich import *

NAME = "173_qadarullaahi_wa_maa_syaa_a_faal"
INK = (46, 36, 30); ACC = (170, 112, 24); BG = (238, 228, 210)
PH = [("احْرِصْ عَلَىٰ مَا يَنْفَعُكَ", "Ihrish ‘alaa maa yanfa‘uk", "Bersemangatlah meraih apa yang bermanfaat bagimu", 100),
      ("وَاسْتَعِنْ بِاللَّهِ وَلَا تَعْجِزْ", "wasta‘in billaahi wa laa ta‘jiz", "mohonlah pertolongan kepada Allah dan jangan lemah", 100),
      ("قَدَرُ اللَّهِ وَمَا شَاءَ فَعَلَ", "Qadarullaahi wa maa syaa-a fa‘al", "Ini takdir Allah, dan apa yang Dia kehendaki pasti Dia lakukan", 104)]
REPS = 3
E = dict(no=173, title="Qadarullah", sub="Ucapan saat rencana tak berjalan",
         story=[("Rencana sudah matang, usaha sudah maksimal,", "tapi hasilnya tidak seperti harapan…"),
                ("Lisan tergoda berkata: “Seandainya aku dulu…”", "kata “seandainya” membuka pintu setan"),
                ("Rasulullah mengajarkan kalimat pengganti,", "yang menenangkan dan menguatkan hati")],
         words=[("احْرِصْ", "bersemangatlah"), ("وَاسْتَعِنْ", "mohon pertolongan"), ("لَا تَعْجِزْ", "jangan lemah"),
                ("قَدَرُ اللَّهِ", "takdir Allah"), ("مَا شَاءَ", "apa yang Dia kehendaki"), ("فَعَلَ", "pasti Dia lakukan")],
         points=["Berusaha sungguh-sungguh dulu, lalu bertawakal.",
                 "Saat gagal, ganti “seandainya” dengan “Qadarullah”.",
                 "Retak bukan akhir; Allah mampu menggantinya dengan lebih indah."],
         msg=("Yang retak bisa disambung,", "dengan emas ridha pada takdir-Nya"),
         dalil="“Mukmin yang kuat lebih baik dan lebih dicintai Allah daripada mukmin yang lemah, dan pada keduanya ada kebaikan. Bersemangatlah meraih apa yang bermanfaat bagimu, mohonlah pertolongan kepada Allah, dan jangan lemah. Jika sesuatu menimpamu, jangan berkata: ‘Seandainya aku berbuat begini, tentu akan begini.’ Tetapi katakanlah: ‘Qadarullaahi wa maa syaa-a fa‘al,’ karena kata ‘seandainya’ membuka perbuatan setan.”",
         src="HR. MUSLIM NO. 2664", says="Rasulullah shallallahu ‘alaihi wa sallam bersabda:", panel=(250, 244, 232, 244), dsize=38, dot_y=700)
SEQ, T = plan(3, 6, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
CX, RIM, BOT, RW = 540, 1120, 1500, 340

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(173)
    n = value_noise(W, H, 6, 3, 1731)
    base = np.array(BG, np.float32)[None, None] * (0.95 + 0.08 * n[..., None])
    bg = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    d.rectangle((0, 1492, W, H), fill=(196, 170, 136)); d.line((0, 1492, W, 1492), fill=(160, 132, 100), width=3)
    # bayangan
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((CX - 250, 1478, CX + 250, 1512), fill=(60, 40, 20, 110))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    # mangkuk (mask)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    body = ((xx - CX) / RW) ** 2 + ((yy - RIM) / (BOT - RIM)) ** 2 <= 1
    body &= yy >= RIM
    rim_in = ((xx - CX) / RW) ** 2 + ((yy - RIM) / 52) ** 2 <= 1
    rim_in2 = ((xx - CX) / (RW - 16)) ** 2 + ((yy - RIM) / 44) ** 2 <= 1
    shade = np.clip(0.55 + 0.6 * (1 - ((xx - CX + 120) / RW) ** 2) - 0.25 * (yy - RIM) / (BOT - RIM), 0.2, 1.2)
    glaze = np.stack([30 * shade + 10, 70 * shade + 20, 96 * shade + 30], -1)
    glaze += (value_noise(W, H, 40, 3, 1732)[..., None] - 0.5) * 20
    arr = np.asarray(bg).astype(np.float32).copy()
    m = body | rim_in
    arr[m, :3] = glaze[m]
    arr[rim_in2, :3] = np.array([210, 196, 170]) * (0.8 + 0.25 * (yy[rim_in2, None] - RIM + 44) / 88)
    bowl = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(bowl)
    d.ellipse((CX - RW, RIM - 52, CX + RW, RIM + 52), outline=(230, 220, 200), width=5)
    # motif putih di badan
    for k in range(9):
        a0 = -0.85 + k * 0.21; x = CX + math.sin(a0) * RW * 0.86; y = RIM + 150 + 30 * math.cos(k)
        d.ellipse((x - 22, y - 22, x + 22, y + 22), outline=(220, 230, 236), width=4)
        d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=(220, 230, 236))
    _c["bowl"] = bowl
    # retakan
    cracks = []
    for k in range(6):
        ang = -0.8 + k * 0.32 + rng.uniform(-0.08, 0.08)
        x, y = CX + math.sin(ang) * RW * 0.98, RIM + 30 + abs(math.cos(ang)) * 10
        pts = [(x, y)]; dirx = -math.sin(ang) * 0.6
        for s in range(int(rng.integers(9, 16))):
            x += dirx * 18 + rng.normal(0, 11); y += 22 + rng.normal(0, 9)
            if ((x - CX) / RW) ** 2 + ((y - RIM) / (BOT - RIM)) ** 2 > 0.95: break
            pts.append((x, y))
            if rng.random() < 0.08 and len(pts) > 4:
                bx, by = x, y; br = [(bx, by)]
                for q in range(4):
                    bx += rng.normal(0, 30); by += rng.uniform(10, 26); br.append((bx, by))
                if all(((px - CX) / RW) ** 2 + ((py - RIM) / (BOT - RIM)) ** 2 < 0.95 for px, py in br): cracks.append(br)
        if len(pts) > 2: cracks.append(pts)
    _c["cracks"] = cracks
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bowl"].copy()
    crack_on = 1.0 if cov else clamp((t - 5.0) / 0.8)
    P = prog(t, SEQ)
    if crack_on > 0:
        Ld = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(Ld)
        Lg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lg = ImageDraw.Draw(Lg)
        n = len(A["cracks"])
        for i, pts in enumerate(A["cracks"]):
            ld.line(pts, fill=(24, 18, 14, int(230 * crack_on)), width=3, joint="curve")
            g = clamp(P * n - i)
            if g > 0:
                k = max(2, int(len(pts) * g))
                lg.line(pts[:k], fill=(236, 186, 70, 255), width=7, joint="curve")
        c.alpha_composite(Ld)
        if P > 0:
            glow = Lg.filter(ImageFilter.GaussianBlur(10))
            c.alpha_composite(glow); c.alpha_composite(glow)
            c.alpha_composite(Lg)
            hi = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(hi)
            Lh = Lg.copy(); arr = np.asarray(Lh).copy(); arr[..., :3] = (255, 236, 170); arr[..., 3] = (arr[..., 3] * 0.5).astype(np.uint8)
            c.alpha_composite(Image.fromarray(arr).filter(ImageFilter.GaussianBlur(1)).transform((W, H), Image.AFFINE, (1, 0, 1, 0, 1, 2)))
    # percik emas di ujung yang sedang terisi
    if not cov and 0 < P < 1:
        n = len(A["cracks"]); i = min(int(P * n), n - 1); pts = A["cracks"][i]
        k = max(1, min(len(pts) - 1, int(len(pts) * (P * n - i))))
        paste(c, radial_glow(34, (255, 220, 120, 230), 2.2), *pts[k])
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((130.8, 0.4), (196, 0.3), (261.6, 0.18), (329.6, 0.08)), 0.011, (200, 3000, 0.004), 1733)
    s = np.zeros_like(x)
    place(s, sfx("thump", 1734), 5.0, 0.16); place(s, sfx("tick", 1735), 5.05, 0.2, -0.2); place(s, sfx("tick", 1736), 5.2, 0.16, 0.3)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("sparkle", 1740 + i), st + 0.2, 0.07, (-1) ** i * 0.25)
    rich_sfx(s, T, E["words"], E["points"], 1760)
    return finish(x, s, SEQ)


CAPTION = make_caption(173, "Qadarullah: Ucapan Saat Rencana Tak Berjalan", "🏺", PH,
    "Bersemangatlah meraih apa yang bermanfaat bagimu, mohonlah pertolongan kepada Allah dan jangan lemah. (Jika sesuatu menimpamu, katakanlah:) Ini takdir Allah, dan apa yang Dia kehendaki pasti Dia lakukan.",
    "Mukmin yang kuat lebih baik dan lebih dicintai Allah daripada mukmin yang lemah… Jika sesuatu menimpamu, jangan berkata 'seandainya aku berbuat begini', tetapi katakanlah: 'Qadarullaahi wa maa syaa-a fa'al', karena kata 'seandainya' membuka perbuatan setan. (HR. Muslim no. 2664)",
    E["words"], E["points"], "#qadarullah #takdir #ikhlas #tawakal #kintsugi")


def cover(im):
    std_cover(im, BG, 173, "Saat Rencana", "Qadarullah", "yang retak, disambung dengan emas ridha", INK, ACC, 110, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
