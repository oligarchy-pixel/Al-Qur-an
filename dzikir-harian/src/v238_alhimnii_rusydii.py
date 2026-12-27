"""238 · Doa yang diajarkan Rasulullah kepada Hushain: “Allaahumma alhimnii rusydii, wa a‘idznii min syarri nafsii” (HR. At-Tirmidzi no. 3483).
Gaya: labirin isometrik hijau zamrud di malam hari dilihat dari atas — sebuah lentera kecil menelusuri jalan yang benar, jejak cahaya tertinggal di belakangnya; bayangan-bayangan buntu tetap gelap."""
from common import *
from rich2 import *

NAME = "238_alhimnii_rusydii"
INK = (230, 240, 228); ACC = (250, 200, 110); BG = (10, 30, 28)
PH = [("اللَّهُمَّ أَلْهِمْنِي رُشْدِي", "Allaahumma alhimnii rusydii", "Ya Allah, ilhamkanlah kepadaku petunjuk (kebenaran)ku", 112),
      ("وَأَعِذْنِي مِنْ شَرِّ نَفْسِي", "wa a‘idznii min syarri nafsii", "dan lindungilah aku dari keburukan diriku sendiri", 108)]
REPS = 6
E = dict(no=238, title="Lentera di Tengah Labirin", sub="Dua kalimat yang diajarkan kepada Hushain",
         story=[("Hushain datang kepada Rasulullah.", "Beliau bertanya: “Berapa tuhan yang engkau sembah?”"),
                ("“Tujuh: enam di bumi dan satu di langit.”", "Hushain pun akhirnya masuk Islam…"),
                ("Lalu Rasulullah mengajarinya dua kalimat:", "memohon petunjuk, dan perlindungan dari diri sendiri")],
         words=[("أَلْهِمْنِي", "ilhamkanlah kepadaku"), ("رُشْدِي", "petunjuk lurusku"), ("أَعِذْنِي", "lindungilah aku"),
                ("شَرِّ", "keburukan"), ("نَفْسِي", "diriku")],
         tips=["Musuh terdekat adalah hawa nafsu", "Petunjuk adalah ilham dari Allah",
               "Banyak jalan, hanya satu yang lurus", "Mohon dibimbing di setiap persimpangan",
               "Akal butuh cahaya dari Allah", "Dua kalimat ringan, maknanya dalam"],
         msg=("Jalan lurus tidak cukup dihafal,", "ia perlu diilhamkan ke dalam hati"),
         dalil="Dari ‘Imran bin Hushain radhiyallahu ‘anhuma: Nabi shallallahu ‘alaihi wa sallam bersabda kepada ayahku: “Wahai Hushain, … ucapkanlah: Allaahumma alhimnii rusydii, wa a‘idznii min syarri nafsii (Ya Allah, ilhamkanlah kepadaku petunjukku, dan lindungilah aku dari keburukan diriku).”",
         src="HR. AT-TIRMIDZI NO. 3483", says="", dsize=40,
         virt=[("Demi jiwa serta penyempurnaannya, maka Allah mengilhamkan kepadanya jalan kefasikan dan ketakwaannya.", "QS. ASY-SYAMS: 7–8"),
               ("Sesungguhnya nafsu itu selalu menyuruh kepada kejahatan, kecuali yang dirahmati Rabbku.", "QS. YUSUF: 53")],
         when=[("SAAT BINGUNG", "Di persimpangan keputusan"),
               ("SAAT DIGODA NAFSU", "Ketika keinginan buruk muncul dari dalam diri"),
               ("SETIAP HARI", "Doa singkat yang mudah dihafal")],
         points=["Petunjuk sejati adalah karunia, bukan hasil kecerdasan semata.",
                 "Keburukan sering datang dari dalam diri sendiri.",
                 "Doa singkat bisa memuat kebutuhan terbesar."],
         reflect="Keputusan apa yang sedang membuatku bingung, dan sudahkah aku memohon ilham kepada Allah?",
         panel=(12, 38, 36, 244), dot_y=640, tip_y=1770, ph_y=350)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.3, 2, 3, 3)
DUR = T["DUR"]
N = 11; CELL = 78; OX = (W - N * CELL) // 2; OY = 800

_c = {}
def gen_maze():
    rng = np.random.default_rng(2380)
    walls = {}
    vis = np.zeros((N, N), bool); st = [(0, 0)]; vis[0, 0] = True
    open_ = set()
    while st:
        x, y = st[-1]
        nb = [(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + dx < N and 0 <= y + dy < N and not vis[y + dy, x + dx]]
        if nb:
            nx, ny = nb[rng.integers(len(nb))]
            open_.add(frozenset(((x, y), (nx, ny)))); vis[ny, nx] = True; st.append((nx, ny))
        else: st.pop()
    # jalur 0,0 -> N-1,N-1 (BFS)
    from collections import deque
    prev = {(0, 0): None}; q = deque([(0, 0)])
    while q:
        cur = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = cur[0] + dx, cur[1] + dy
            if (nx, ny) not in prev and frozenset((cur, (nx, ny))) in open_:
                prev[(nx, ny)] = cur; q.append((nx, ny))
    path = []; cur = (N - 1, N - 1)
    while cur: path.append(cur); cur = prev[cur]
    return open_, path[::-1]


def cxy(p): return OX + p[0] * CELL + CELL / 2, OY + p[1] * CELL + CELL / 2


def assets():
    if _c: return _c
    open_, path = gen_maze()
    bg = vgrad(W, H, [(0, (8, 26, 26)), (1, (6, 20, 22))]).convert("RGBA")
    d = ImageDraw.Draw(bg)
    d.rectangle((OX - 10, OY - 10, OX + N * CELL + 10, OY + N * CELL + 10), fill=(14, 44, 40))
    for y in range(N):
        for x in range(N):
            x0, y0 = OX + x * CELL, OY + y * CELL
            if x + 1 < N and frozenset(((x, y), (x + 1, y))) not in open_:
                d.rectangle((x0 + CELL - 7, y0 - 7, x0 + CELL + 7, y0 + CELL + 7), fill=(40, 110, 80))
            if y + 1 < N and frozenset(((x, y), (x, y + 1))) not in open_:
                d.rectangle((x0 - 7, y0 + CELL - 7, x0 + CELL + 7, y0 + CELL + 7), fill=(40, 110, 80))
    d.rectangle((OX - 7, OY - 7, OX + N * CELL + 7, OY + 7), fill=(40, 110, 80)); d.rectangle((OX - 7, OY + N * CELL - 7, OX + N * CELL + 7, OY + N * CELL + 7), fill=(40, 110, 80))
    d.rectangle((OX - 7, OY + CELL, OX + 7, OY + N * CELL + 7), fill=(40, 110, 80)); d.rectangle((OX + N * CELL - 7, OY - 7, OX + N * CELL + 7, OY + (N - 1) * CELL), fill=(40, 110, 80))
    gx, gy = cxy((N - 1, N - 1))
    _c.update(bg=bg, path=path, goal=(gx + CELL * 0.6, gy))
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 1.0 if cov else prog(t, SEQ)
    path = A["path"]; n = len(path) - 1
    f = P * n; i0 = min(int(f), n - 1); u = f - i0
    a, b = cxy(path[i0]), cxy(path[i0 + 1])
    lx, ly = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    pts = [cxy(p) for p in path[:i0 + 1]] + [(lx, ly)]
    if len(pts) > 1: d.line(pts, fill=(250, 200, 110, 150), width=14, joint="curve")
    c.alpha_composite(L)
    paste(c, radial_glow(150, (255, 210, 130, 200), 1.5), lx, ly, 0.9 + 0.1 * math.sin(t * 4))
    gx, gy = A["goal"]
    paste(c, radial_glow(110, (255, 240, 200, 180), 1.6), gx, gy, 0.3 + 0.7 * P)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((lx - 14, ly - 20, lx + 14, ly + 18), 6, fill=(255, 220, 150), outline=(140, 100, 40), width=3)
    d.line([(lx, ly - 20), (lx, ly - 30)], fill=(140, 100, 40), width=3)
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((65.4, 0.4), (98, 0.3), (130.8, 0.2), (196, 0.05)), 0.011, (800, 3000, 0.002), 2381)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("drop" if i % 2 else "bead", 2382 + i), st + 0.3, 0.05, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2410)
    return finish(x, s, SEQ, rv=(2.0, 0.26))


CAPTION = make_caption2(E, "🏮", PH,
    "Ya Allah, ilhamkanlah kepadaku petunjuk (kebenaran)ku, dan lindungilah aku dari keburukan diriku sendiri.",
    "Dari 'Imran bin Hushain radhiyallahu 'anhuma: Nabi shallallahu 'alaihi wa sallam mengajarkan kepada ayahku dua kalimat: \"Allaahumma alhimnii rusydii, wa a'idznii min syarri nafsii.\" (HR. At-Tirmidzi no. 3483)",
    "#doapetunjuk #hawanafsu #doapendek #doanabi #dzikirharian")


def cover(im):
    std_cover(im, BG, 238, "Lentera di", "Tengah Labirin", "allaahumma alhimnii rusydii", INK, ACC, 140, 130)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
