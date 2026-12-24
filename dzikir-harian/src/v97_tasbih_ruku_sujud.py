"""97 · Tasbih rukuk & sujud (HR. Muslim 772). Gaya: kufi kotak (square kufic) — ubin persegi menyusun mihrab, hijau saat rukuk, emas saat sujud."""
from common import *

NAME = "97_tasbih_rukuk_dan_sujud"
BG = (244, 238, 226); INK = (34, 44, 40); G = (30, 120, 96); GOLD = (196, 146, 40); ACC = (30, 120, 96)
RUKU = ("سُبْحَانَ رَبِّيَ الْعَظِيمِ", "Subhaana rabbiyal ‘azhiim", "Mahasuci Rabbku Yang Mahaagung — dibaca saat rukuk", 96)
SUJUD = ("سُبْحَانَ رَبِّيَ الْأَعْلَى", "Subhaana rabbiyal a‘laa", "Mahasuci Rabbku Yang Mahatinggi — dibaca saat sujud", 96)
PH = [RUKU] * 3 + [SUJUD] * 3
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(p[0], base=2.0) for p in PH] * 2, 10.0, 1.7)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
N, CS = 13, 66
X0 = (W - N * CS) // 2; Y0 = 860

# bentuk mihrab dalam grid kufi: 1 = ubin, 0 = kosong
def _mask():
    m = np.zeros((N, N), int)
    for r in range(N):
        for q in range(N):
            edge = r == N - 1 or q in (0, N - 1) or r == 0
            arch_out = (q - 6) ** 2 / 36 + (r - 6.5) ** 2 / 42 >= 1 and r < 7
            inner = 3 <= q <= 9 and 4 <= r <= 11
            m[r, q] = 1 if (edge or (r < 7 and arch_out) or (not inner and r >= 1)) else 0
    for r in range(5, N - 1):  # pilar dalam
        m[r, 3] = m[r, 9] = 1
    return m
MASK = _mask()
TILES = sorted([(r, q) for r in range(N) for q in range(N) if MASK[r, q]], key=lambda p: (-(p[0]) + abs(p[1] - 6) * 0.35))


def done(t):
    return len(SEQ) if FLAGS["cover"] else sum(t >= e for s, e, _ in SEQ)


def frame(t):
    cov = FLAGS["cover"]
    c = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(c)
    # latar: pola kufi samar
    for r in range(0, H, 48):
        for q in range(0, W, 48):
            if (r // 48 + q // 48) % 7 == 0:
                d.rectangle((q + 6, r + 6, q + 42, r + 42), fill=(236, 228, 212))
    nd = done(t)
    total = len(SEQ)
    # setiap bacaan mengisi sebagian ubin; warna mengikuti rukuk (hijau) / sujud (emas)
    per = len(TILES) / total
    for i, (r, q) in enumerate(TILES):
        k = i / per  # bacaan ke-berapa yang mengisinya
        j = int(k)
        if cov:
            f = 1.0
        else:
            if j >= total: j = total - 1
            s, e, _ = SEQ[j]
            f = ease(lin(t, s + (e - s) * (k - j) * 0.9, s + (e - s) * (k - j) * 0.9 + 0.35))
        x, y = X0 + q * CS, Y0 + r * CS
        d.rectangle((x + 3, y + 3, x + CS - 3, y + CS - 3), fill=(226, 216, 196))
        if f > 0:
            col = G if (j % 6) < 3 else GOLD
            ins = (1 - f) * (CS / 2 - 4)
            d.rectangle((x + 3 + ins, y + 3 + ins, x + CS - 3 - ins, y + CS - 3 - ins), fill=col)
    # lampu gantung di tengah mihrab
    sw = 8 * math.sin(t * 0.9)
    lx = 540 + sw; ly = Y0 + 6.2 * CS
    d.line([(540, Y0 + CS), (lx, ly - 30)], fill=(120, 90, 40), width=3)
    glow = 0.35 + 0.65 * (nd / total)
    paste(c, radial_glow(150, (255, 210, 120, int(200 * glow)), 1.8), lx, ly, 1)
    d.polygon([(lx - 26, ly - 30), (lx + 26, ly - 30), (lx + 16, ly + 24), (lx - 16, ly + 24)], fill=GOLD)
    # penanda tahap
    if not cov and SEQ[0][0] - 0.3 < t < t1 + 0.1:
        cur = max(0, min(len(SEQ) - 1, nd if nd < len(SEQ) and t >= SEQ[nd][0] - 0.3 else nd - 1))
        stage = "RUKUK" if cur % 6 < 3 else "SUJUD"
        paste(c, text_img(stage, "sans", 34, G if stage == "RUKUK" else GOLD, weight=700, track=10), W / 2, 810)
    card_intro(c, t, 97, "Tasbih Rukuk & Sujud", "Dua kalimat pendek di setiap rakaat", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Saat punggung membungkuk", "serif", 66, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("dan dahi menyentuh bumi…", "hand", 60, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * 2, 360, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nn = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, (nn - 1) % 3, 3, 640, G if ((nn - 1) % 6) < 3 else GOLD, gap=50, r=10)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Agungkan saat rukuk,", "serif", 74, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("sucikan Yang Mahatinggi saat sujud", "serif", 58, GOLD, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (250, 246, 238), 248)
    card_text(c, t, *T_FAD, "Aku shalat bersama Nabi shallallahu ‘alaihi wa sallam. Beliau rukuk dan membaca: “Subhaana rabbiyal ‘azhiim”, kemudian sujud dan membaca: “Subhaana rabbiyal a‘laa.”",
              "HR. MUSLIM NO. 772", INK, ACC, y=900, size=50, label="DALIL", says="Dari Hudzaifah radhiyallahu ‘anhu:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    x = noise_bed(DUR, 150, 1200, seed=971, lfo=0.05, depth=0.3) * 0.007
    drone = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.5), (164.8, 0.3), (220, 0.2))) * 0.02 * np.clip(u / 6, 0, 1)
    x += np.stack([drone, drone], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, e, nm) in enumerate(SEQ):
        # ubin terpasang: ketukan batu lembut
        for k in range(4):
            place(s, sfx("tick", 972 + i * 4 + k), st + (e - st) * (0.15 + 0.2 * k), 0.08, pan=(k - 1.5) * 0.25)
        n = int(1.6 * SR); uu = np.arange(n) / SR
        f = 392 if i % 6 < 3 else 523.3
        tone = np.sin(2 * np.pi * f * uu) * np.exp(-uu * 2.4) * 0.03
        place(s, np.stack([tone, tone], 1).astype(np.float32), e + 0.1, 1.0)
    place(s, sfx("sparkle", 979), SEQ[-1][1] + 0.6, 0.15)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, e, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 2.2, 0.25), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Tasbih Rukuk & Sujud 🕌
Seri Dzikir Harian #97

Saat rukuk:
{RUKU[0]}
{RUKU[1]}
"{RUKU[2].split(' — ')[0]}"

Saat sujud:
{SUJUD[0]}
{SUJUD[1]}
"{SUJUD[2].split(' — ')[0]}"

📖 Dalil
Dari Hudzaifah radhiyallahu 'anhu: Aku shalat bersama Nabi shallallahu 'alaihi wa sallam. Beliau rukuk dan membaca "Subhaana rabbiyal 'azhiim", kemudian sujud dan membaca "Subhaana rabbiyal a'laa". (HR. Muslim no. 772)

Dibaca berulang kali (umumnya tiga kali) dengan tenang. Di video, tiap kalimat ditampilkan 3× untuk rukuk dan 3× untuk sujud 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#tasbihrukuk #tasbihsujud #bacaanshalat #sifatshalatnabi #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    paste(im, text_img("DZIKIR HARIAN · 97", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Tasbih Rukuk", "serif", 120, INK, weight=600), W / 2, 340)
    paste(im, text_img("& Sujud", "serif", 120, GOLD, weight=600), W / 2, 470)
    paste(im, text_img("Subhaana rabbiyal ‘azhiim · a‘laa", "hand", 58, ACC), W / 2, 600)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
