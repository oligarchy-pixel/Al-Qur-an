"""152 · Doa Nabi Luth "Rabbinshurnii 'alal qaumil mufsidiin" (QS. Al-'Ankabut: 30). Gaya: papan sirkuit elektronik (PCB) — jalur tembaga yang korslet berkedip merah, tiap bacaan memulihkan satu sektor hingga arus cahaya emas mengalir rapi ke pusat."""
from common import *

NAME = "152_doa_nabi_luth_rabbinshurnii"
INK = (230, 246, 236); ACC = (250, 206, 90); BG = (8, 34, 26)
PH = [("رَبِّ انْصُرْنِي عَلَى الْقَوْمِ الْمُفْسِدِينَ", "Rabbinshurnii ‘alal qaumil mufsidiin", "Ya Rabbku, tolonglah aku (menghadapi) kaum yang berbuat kerusakan itu", 92)]
REPS = 6
T_CUE = (4.6, 9.4)
SEQ, t1 = seq([rlen(PH[0][0], base=3.6)] * REPS, 10.0, 2.0)
T_MSG = (t1 + 0.1, t1 + 5.0)
T_FAD = (T_MSG[1] + 0.2, T_MSG[1] + 12.5)
T_OUT = (T_FAD[1] + 0.1, T_FAD[1] + 4.8)
DUR = T_OUT[1] + 1.3
CX, CY = 540, 1290; G = 30


_c = {}
def assets():
    if _c: return _c
    rng = np.random.default_rng(152)
    traces = []
    for k in range(64):
        ang = k / 64 * 2 * math.pi + rng.uniform(-0.03, 0.03)
        # mulai dari tepi chip
        sx = CX + math.cos(ang) * 130; sy = CY + math.sin(ang) * 130
        x, y = round(sx / G) * G, round(sy / G) * G
        pts = [(x, y)]
        dx, dy = math.cos(ang), math.sin(ang)
        steps = rng.integers(8, 18)
        for j in range(steps):
            opts = []
            for vx, vy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                if vx * dx + vy * dy > 0.5: opts.append((vx, vy))
            vx, vy = opts[rng.integers(0, len(opts))]
            L = rng.integers(1, 4)
            x += vx * G * L; y += vy * G * L
            if not (40 < x < W - 40 and 800 < y < H - 120): break
            pts.append((x, y))
        if len(pts) >= 3:
            sector = int(((ang + math.pi / 2) % (2 * math.pi)) / (2 * math.pi) * REPS)
            brk = rng.integers(1, len(pts) - 1)
            traces.append((pts, sector, brk, rng.uniform(0, 10)))
    _c["traces"] = traces
    bg = vgrad(W, H, [(0, (10, 40, 30)), (1, (4, 22, 16))])
    d = ImageDraw.Draw(bg)
    for (pts, sec, brk, ph) in traces:
        d.line(pts, fill=(30, 74, 54), width=9, joint="curve")
    for (pts, sec, brk, ph) in traces:
        x, y = pts[-1]; d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=(30, 74, 54)); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(6, 20, 14))
    # chip
    d.rounded_rectangle((CX - 120, CY - 120, CX + 120, CY + 120), 14, fill=(20, 22, 24), outline=(70, 80, 80), width=4)
    for k in range(8):
        for side in range(4):
            o = -105 + k * 30
            if side == 0: d.rectangle((CX + o, CY - 138, CX + o + 14, CY - 122), fill=(170, 170, 160))
            if side == 1: d.rectangle((CX + o, CY + 122, CX + o + 14, CY + 138), fill=(170, 170, 160))
            if side == 2: d.rectangle((CX - 138, CY + o, CX - 122, CY + o + 14), fill=(170, 170, 160))
            if side == 3: d.rectangle((CX + 122, CY + o, CX + 138, CY + o + 14), fill=(170, 170, 160))
    for x in range(60, W, 180):
        for y in range(880, H - 100, 260):
            if math.hypot(x - CX, y - CY) < 260: continue
            d.rectangle((x - 16, y - 7, x + 16, y + 7), fill=(60, 50, 40)); d.rectangle((x - 22, y - 7, x - 16, y + 7), fill=(170, 170, 160)); d.rectangle((x + 16, y - 7, x + 22, y + 7), fill=(170, 170, 160))
    _c["bg"] = bg
    return _c


def fixed(sec, t):
    if FLAGS["cover"]: return 1.0
    s, e, _ = SEQ[sec]
    return clamp((t - s - 0.5) / 2.0)


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    nfix = 0
    for (pts, sec, brk, ph) in A["traces"]:
        f = fixed(sec, t)
        if f < 1:
            # rusak: segmen terputus berkedip merah
            on = (math.sin(t * 13 + ph * 7) > 0.2) or (math.sin(t * 3.1 + ph) > 0.6)
            if on:
                d.line(pts[:brk], fill=(220, 60, 50, 200), width=7, joint="curve")
                d.line(pts[brk + 1:], fill=(220, 60, 50, 120), width=7, joint="curve") if len(pts) > brk + 2 else None
                bx, by = pts[brk]
                for k in range(3):
                    a = t * 20 + k * 2 + ph
                    d.line([(bx, by), (bx + 18 * math.cos(a), by + 18 * math.sin(a))], fill=(255, 200, 120, 220), width=3)
        if f > 0:
            # arus emas mengalir dari ujung ke chip
            n = len(pts)
            upto = max(2, int(n * ease(f)) + 1)
            seg = pts[::-1][:upto]
            d.line(seg, fill=(250, 200, 90, 255), width=7, joint="curve")
            if f >= 1:
                nfix += 1
                # pulsa berjalan
                tot = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
                pos = ((t * 260 + ph * 100) % tot)
                acc = 0
                for a, b in zip(pts[::-1], pts[::-1][1:]):
                    l = math.hypot(b[0] - a[0], b[1] - a[1])
                    if acc + l >= pos:
                        k = (pos - acc) / l; px, py = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
                        d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=(255, 250, 210, 255)); break
                    acc += l
    c.alpha_composite(L)
    c.alpha_composite(L.filter(ImageFilter.GaussianBlur(8)))
    allf = sum(fixed(k, t) for k in range(REPS)) / REPS
    paste(c, radial_glow(int(150 + 120 * allf), (250, 206, 90, int(60 + 120 * allf)), 1.8), CX, CY)
    paste(c, text_img("رَبِّ انْصُرْنِي", "amiri_b", 54, mix((120, 130, 130), ACC, allf) + (255,)), CX, CY)
    card_intro(c, t, 152, "Tolonglah Aku", "Doa Nabi Luth · QS. Al-‘Ankabut: 30", INK, ACC, y=420)
    if not cov:
        a = window(t, *T_CUE, 0.5, 0.5)
        paste(c, text_img("Ketika kerusakan merajalela,", "serif", 64, INK, weight=600), W / 2, 280, a)
        paste(c, text_img("hanya pertolongan Allah yang memulihkan…", "hand", 54, ACC), W / 2, 380, a)
        show_seq(c, t, SEQ, PH * REPS, 330, INK, ACC, t1 + 0.1)
        if SEQ[0][0] - 0.3 < t < t1 + 0.1:
            nq = sum(t >= s for s, e, _ in SEQ)
            counter_dots(c, nq - 1, REPS, 690, ACC, gap=40, r=8)
        a = window(t, *T_MSG, 0.6, 0.6)
        if a > 0:
            paste(c, text_img("Jangan lelah menyeru kebaikan,", "serif", 64, INK, weight=600), W / 2, 300, a)
            paste(c, text_img("mintalah pertolongan-Nya", "serif", 68, ACC, weight=700), W / 2, 400, a)
    dark_panel(c, window(t, *T_FAD, 0.7, 0.6), (50, 170, W - 50, 1780), (6, 26, 20), 246)
    card_text(c, t, *T_FAD, "Nabi Luth ‘alaihissalam berdoa: “Ya Rabbku, tolonglah aku (dengan menimpakan azab) atas kaum yang berbuat kerusakan itu.” Lalu para malaikat datang membawa kabar gembira kepada Nabi Ibrahim dan kabar keselamatan bagi Luth beserta keluarganya.",
              "QS. AL-‘ANKABUT: 30–33", INK, ACC, y=920, size=46, label="DALIL", says="Allah Ta‘ala mengisahkan:")
    card_outro(c, t, *T_OUT, INK, ACC, dy=-260)
    watermark(c, col=INK)
    return c


def audio():
    m = int(DUR * SR); u = np.arange(m) / SR
    fv = np.array([sum(fixed(k, tt) for k in range(REPS)) / REPS for tt in np.arange(0, DUR, 0.1)]); fv = np.interp(u, np.arange(len(fv)) * 0.1, fv)
    rng = np.random.default_rng(1521)
    crackle = np.zeros(m)
    for k in range(int(DUR * 10)):
        st = rng.uniform(0, DUR); a = int(st * SR); n = int(0.006 * SR)
        if a + n < m: crackle[a:a + n] += rng.standard_normal(n) * 0.05 * (1 - fv[a])
    hum = np.sin(2 * np.pi * 100 * u) * 0.004 * (1 - fv) + np.sin(2 * np.pi * 50 * u) * 0.003
    pad = sum(np.sin(2 * np.pi * f * u) * a for f, a in ((110, 0.4), (164.8, 0.3), (220, 0.25), (329.6, 0.08))) * 0.012 * np.clip(u / 5, 0, 1) * (0.4 + 0.6 * fv)
    x = np.stack([crackle + hum + pad, crackle * 0.7 + hum + pad], 1).astype(np.float32)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ):
        place(s, sfx("thump", 1522 + i), st + 0.5, 0.2)
        place(s, sfx("sparkle", 1530 + i), st + 1.2, 0.1)
    place(s, sfx("whoosh"), T_FAD[0] - 0.3, 0.08)
    ev = [(st, nm) for st, en, nm in SEQ]
    return master(fade_audio(with_voice(reverb(x, 1.4, 0.2), s, ev, sfx_gain=0.8)))


CAPTION = f"""
Doa Nabi Luth: Rabbinshurnii 'alal Qaumil Mufsidiin ⚡
Seri Dzikir Harian #152

{PH[0][0]}

{PH[0][1]}

Artinya: "{PH[0][2]}."

📖 Dalil
Doa Nabi Luth 'alaihissalam ketika kaumnya terus-menerus berbuat kerusakan dan menantang datangnya azab. Allah pun mengabulkan doanya dan menyelamatkan beliau beserta keluarganya. (QS. Al-'Ankabut: 30–33)

Doa yang ringkas untuk dibaca ketika kerusakan terasa begitu luas di sekitar kita 🤍

💾 Simpan · 📤 Bagikan
👉 Follow {HANDLE} untuk dzikir harian berikutnya

#doanabiluth #alankabut #doapertolongan #doaquran #dzikir #dzikirharian #amalanharian #muslim #reelsislami
"""


def cover(im):
    cover_overlay(im, BG, [], h=760)
    paste(im, text_img("DZIKIR HARIAN · 152", "sans", 32, ACC, weight=700, track=7), W / 2, 210)
    paste(im, text_img("Tolonglah Aku", "serif", 124, INK, weight=600), W / 2, 340)
    paste(im, text_img("doa Nabi Luth", "serif", 96, ACC, weight=600), W / 2, 460)
    paste(im, text_img("rabbinshurnii ‘alal qaumil mufsidiin", "hand", 52, INK), W / 2, 590)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
