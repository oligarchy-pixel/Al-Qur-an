"""186 · Saat datang was-was dalam iman: “Aamantu billaahi wa rusulih” & isti‘adzah (HR. Muslim no. 134; Al-Bukhari no. 3276). Gaya: garis pikiran kusut — satu benang tinta yang kusut tak beraturan perlahan terurai menjadi lingkaran sempurna yang tenang dan berkilau emas."""
from common import *
from rich import *

NAME = "186_aamantu_billaahi_wa_rusulih"
INK = (36, 40, 52); ACC = (176, 120, 30); BG = (226, 230, 236)
PH = [("آمَنْتُ بِاللَّهِ وَرُسُلِهِ", "Aamantu billaahi wa rusulih", "Aku beriman kepada Allah dan rasul-rasul-Nya", 112),
      ("أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ", "A‘uudzu billaahi minasy syaithaanir rajiim", "Aku berlindung kepada Allah dari setan yang terkutuk", 92)]
REPS = 5
E = dict(no=186, title="Saat Pikiran Dibisiki Was-Was", sub="Obat dari Rasulullah untuk keraguan",
         story=[("Kadang muncul pertanyaan aneh di kepala,", "bisikan yang menggoyahkan keyakinan…"),
                ("Setan berbisik: “Ini diciptakan Allah,", "lalu siapa yang menciptakan Allah?”"),
                ("Rasulullah tidak menyuruh kita panik,", "beliau memberi tiga langkah yang jelas")],
         words=[("آمَنْتُ", "aku beriman"), ("بِاللَّهِ", "kepada Allah"), ("وَرُسُلِهِ", "dan rasul-rasul-Nya"),
                ("أَعُوذُ", "aku berlindung"), ("الرَّجِيمِ", "yang terkutuk / terusir")],
         points=["Ucapkan “Aamantu billaahi wa rusulih”.",
                 "Berlindung kepada Allah dari setan.",
                 "Berhenti — jangan dituruti dan jangan diperpanjang. Benci terhadap was-was itu tanda iman."],
         msg=("Bisikan bukan dosa,", "selama ditolak dengan iman"),
         dalil="“Manusia akan terus saling bertanya hingga dikatakan: ‘Ini Allah menciptakan makhluk, lalu siapa yang menciptakan Allah?’ Barangsiapa mendapati sesuatu dari hal itu, hendaklah ia mengucapkan: ‘Aamantu billaahi wa rusulih.’” (HR. Muslim no. 134)\n\n“…maka hendaklah ia berlindung kepada Allah dan berhenti.” (HR. Al-Bukhari no. 3276)",
         src="HR. MUSLIM NO. 134 · AL-BUKHARI NO. 3276", says="Rasulullah shallallahu ‘alaihi wa sallam bersabda:", panel=(240, 242, 246, 246), dsize=38, dot_y=690)
SEQ, T = plan(3, 5, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
CX, CY, R, NP = 540, 1230, 360, 1500

_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(186)
    n = value_noise(W, H, 80, 2, 1861)
    bg = Image.fromarray(np.clip(np.array(BG)[None, None] * (0.95 + 0.07 * n[..., None]), 0, 255).astype(np.uint8)).convert("RGBA")
    _c["bg"] = bg
    # kusut: jalan acak halus
    p = np.zeros((NP, 2)); v = np.zeros(2); pos = np.array([0.0, 0.0])
    for i in range(NP):
        v = v * 0.92 + rng.normal(0, 6, 2) - pos * 0.004
        pos = pos + v; p[i] = pos
    p = p - p.mean(0); p = p / np.abs(p).max(0) * np.array([400, 420])
    th = np.linspace(0, 2 * np.pi * 3, NP)  # tiga putaran lingkaran rapat
    circ = np.stack([np.cos(th - np.pi / 2), np.sin(th - np.pi / 2)], 1) * (R - np.linspace(0, 30, NP))[:, None]
    _c["tang"] = p; _c["circ"] = circ
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    k = 1.0 if cov else ease(clamp(P * 1.08))
    jitter = (1 - k) * (0 if cov else 1)
    pts = A["tang"] * (1 - k) + A["circ"] * k
    if jitter > 0 and t < T['WORDS'][1]:
        ph = t * 2
        pts = pts + np.stack([np.sin(np.arange(NP) * 0.05 + ph), np.cos(np.arange(NP) * 0.07 + ph * 1.3)], 1) * 3 * jitter
    pts = pts + np.array([CX, CY])
    col = tuple(int(a * (1 - k) + b * k) for a, b in zip((40, 44, 60), (210, 150, 50)))
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.line([tuple(q) for q in pts], fill=col + (235,), width=4, joint="curve")
    if k > 0.3:
        g = L.filter(ImageFilter.GaussianBlur(10)); arr = np.asarray(g).copy(); arr[..., 3] = (arr[..., 3] * (k - 0.3) / 0.7).astype(np.uint8)
        c.alpha_composite(Image.fromarray(arr))
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(0.9)))
    if k > 0.85:
        paste(c, text_img("آمَنْتُ بِاللَّهِ", "amiri", 90, ACC), CX, CY, clamp((k - 0.85) / 0.15))
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    Pp = np.interp(u, np.linspace(0, DUR, 300), [prog(tt, SEQ) for tt in np.linspace(0, DUR, 300)])
    hiss = noise_bed(DUR, 2000, 9000, seed=1862, lfo=1.2, depth=0.8) * 0.006 * (1 - np.clip(Pp * 1.1, 0, 1))[:, None]
    x = pad_bed(DUR, ((130.8, 0.4), (164.8, 0.3), (196, 0.25), (261.6, 0.08)), 0.011) + hiss.astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead", 1863 + i), st + 0.2, 0.08, (-1) ** i * 0.3)
    rich_sfx(s, T, E["words"], E["points"], 1940)
    return finish(x, s, SEQ)


CAPTION = make_caption(186, "Saat Pikiran Dibisiki Was-Was", "🧠", PH,
    "Aku beriman kepada Allah dan rasul-rasul-Nya. Aku berlindung kepada Allah dari setan yang terkutuk.",
    "\"Manusia akan terus saling bertanya hingga dikatakan: 'Ini Allah menciptakan makhluk, lalu siapa yang menciptakan Allah?' Barangsiapa mendapati sesuatu dari hal itu, hendaklah ia mengucapkan: 'Aamantu billaahi wa rusulih.'\" (HR. Muslim no. 134)\n\"…maka hendaklah ia berlindung kepada Allah dan berhenti.\" (HR. Al-Bukhari no. 3276)",
    E["words"], E["points"], "#waswas #overthinking #iman #taawudz #ragu")


def cover(im):
    std_cover(im, BG, 186, "Saat Pikiran", "Dibisiki Was-Was", "obat dari Rasulullah untuk keraguan", INK, ACC, 110, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
