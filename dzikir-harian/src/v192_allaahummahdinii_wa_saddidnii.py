"""192 · “Allaahummahdinii wa saddidnii” (HR. Muslim no. 2725). Gaya: panahan — busur, anak panah, dan sasaran; jalan setapak lurus menuju sasaran. Tiap bacaan meluruskan bidikan, dan panah dilepas tepat mengenai pusat di akhir dzikir."""
from common import *
from rich import *

NAME = "192_allaahummahdinii_wa_saddidnii"
INK = (40, 36, 34); ACC = (186, 60, 40); BG = (238, 232, 220)
PH = [("اللَّهُمَّ اهْدِنِي وَسَدِّدْنِي", "Allaahummahdinii wa saddidnii", "Ya Allah, berilah aku petunjuk dan luruskanlah aku", 108),
      ("اللَّهُمَّ إِنِّي أَسْأَلُكَ الْهُدَىٰ وَالسَّدَادَ", "Allaahumma innii as-alukal hudaa was sadaad", "Ya Allah, aku memohon kepada-Mu petunjuk dan kelurusan", 96)]
REPS = 5
E = dict(no=192, title="Luruskan Aku seperti Anak Panah", sub="Doa singkat yang diajarkan kepada Ali",
         story=[("Ali bin Abi Thalib diajari doa yang sangat singkat,", "namun maknanya sangat dalam…"),
                ("“Ingatlah petunjuk seperti engkau ditunjuki jalan,", "dan kelurusan seperti lurusnya anak panah.”"),
                ("Seorang pejalan tak mau tersesat sejengkal pun,", "pemanah tak mau melenceng sedikit pun")],
         words=[("اهْدِنِي", "berilah aku petunjuk"), ("سَدِّدْنِي", "luruskanlah aku"), ("الْهُدَىٰ", "petunjuk"), ("السَّدَادَ", "ketepatan, kelurusan")],
         points=["Baca saat hendak memutuskan, berbicara, atau beramal.",
                 "Hidayah: tahu jalan yang benar. Sadad: tepat dalam menjalaninya.",
                 "Bayangkan jalan yang lurus dan anak panah yang tepat sasaran saat berdoa."],
         msg=("Tahu arah saja tidak cukup,", "mohon pula agar langkah tepat sasaran"),
         dalil="Ali radhiyallahu ‘anhu berkata: Rasulullah shallallahu ‘alaihi wa sallam bersabda kepadaku: “Katakanlah: ‘Allaahummahdinii wa saddidnii.’ Dan ingatlah dengan petunjuk itu petunjukmu di jalan, dan dengan kelurusan itu lurusnya anak panah.”\n\nDalam riwayat lain: “Allaahumma innii as-alukal hudaa was sadaad.”",
         src="HR. MUSLIM NO. 2725", says="", panel=(244, 240, 230, 248), dsize=40, dot_y=700)
SEQ, T = plan(3, 4, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.4)
DUR = T["DUR"]
TGX, TGY = 540, 1000
BX, BY = 540, 1640

_c = {}
def assets():
    if _c: return _c
    n = value_noise(W, H, 100, 2, 1921)
    bg = Image.fromarray(np.clip(np.array(BG)[None, None] * (0.95 + 0.06 * n[..., None]), 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # padang & jalan lurus menuju sasaran
    d.polygon([(0, 1040), (W, 1040), (W, H), (0, H)], fill=(196, 206, 160))
    d.polygon([(TGX - 20, 1040), (TGX + 20, 1040), (TGX + 260, H), (TGX - 260, H)], fill=(222, 210, 180))
    for k in range(12):
        f = (k + 1) / 13; y = 1040 + (H - 1040) * f ** 1.4
        d.line([(TGX - 5, y), (TGX + 5, y + 20 * f)], fill=(200, 186, 150), width=max(2, int(6 * f)))
    _c["bg"] = bg
    # sasaran
    tg = Image.new("RGBA", (400, 400), (0, 0, 0, 0)); td = ImageDraw.Draw(tg)
    for k, col in enumerate(((246, 240, 228), (40, 36, 34), (60, 120, 190), (186, 60, 40), (240, 196, 60))):
        r = 150 - k * 30
        td.ellipse((200 - r, 200 - r, 200 + r, 200 + r), fill=col, outline=(30, 26, 24), width=2)
    td.line([(150, 340), (120, 395)], fill=(110, 80, 50), width=10); td.line([(250, 340), (280, 395)], fill=(110, 80, 50), width=10)
    _c["tg"] = tg
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    paste(c, A["tg"], TGX, TGY - 60, 1.0, 0.8)
    # bidikan: sudut menyimpang yang mengecil
    dev = 0.0 if cov else (1 - P) * 0.22 * math.sin(t * 1.3)
    rel = 1.0 if cov else clamp((t - T["T1"] + 1.5) / 1.0)
    d = ImageDraw.Draw(c)
    # garis bidik putus-putus
    ang = -math.pi / 2 + dev
    if rel < 1:
        for k in range(0, 600, 30):
            x0 = BX + math.cos(ang) * (120 + k); y0 = BY + math.sin(ang) * (120 + k)
            x1 = BX + math.cos(ang) * (135 + k); y1 = BY + math.sin(ang) * (135 + k)
            d.line([(x0, y0), (x1, y1)], fill=ACC + (int(180 * (1 - P * 0.5)),), width=3)
    # busur
    bw = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); bd = ImageDraw.Draw(bw)
    draw_pull = 1 - rel
    bd.arc((40, 160, 380, 360), 180, 360, fill=(110, 70, 40), width=14)
    sx = 210; sy = 260 + 70 * draw_pull
    bd.line([(40, 260), (sx, sy)], fill=(240, 236, 226), width=3); bd.line([(380, 260), (sx, sy)], fill=(240, 236, 226), width=3)
    if rel <= 0:
        bd.line([(sx, sy), (sx, sy - 260)], fill=(80, 60, 40), width=6)
        bd.polygon([(sx - 12, sy - 255), (sx + 12, sy - 255), (sx, sy - 290)], fill=(60, 60, 70))
        bd.polygon([(sx - 14, sy + 4), (sx, sy - 26), (sx + 14, sy + 4)], fill=ACC)
    paste(c, bw.rotate(-math.degrees(dev), resample=Image.BICUBIC), BX, BY - 120)
    # panah terbang & menancap
    if rel > 0:
        hit = TGY - 60
        y = BY - 300 + (hit - (BY - 300)) * ease(rel)
        d.line([(TGX, y + 200 * (1 - rel) + 130), (TGX, y)], fill=(80, 60, 40), width=6)
        d.polygon([(TGX - 14, y + 200 * (1 - rel) + 134), (TGX, y + 200 * (1 - rel) + 104), (TGX + 14, y + 200 * (1 - rel) + 134)], fill=ACC)
        if rel >= 1:
            paste(c, radial_glow(90, (255, 220, 120, 200), 2), TGX, hit)
    std_layers(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((110, 0.4), (164.8, 0.3), (220, 0.2), (277.2, 0.08)), 0.011, (300, 3000, 0.005), 1922)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick", 1923 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    place(s, sfx("whoosh", 1940), T["T1"] - 1.5, 0.14); place(s, sfx("thump", 1941), T["T1"] - 0.5, 0.18); place(s, sfx("sparkle", 1942), T["T1"] - 0.4, 0.1)
    rich_sfx(s, T, E["words"], E["points"], 2000)
    return finish(x, s, SEQ)


CAPTION = make_caption(192, "Luruskan Aku seperti Anak Panah", "🏹", PH,
    "Ya Allah, berilah aku petunjuk dan luruskanlah aku. Ya Allah, aku memohon kepada-Mu petunjuk dan kelurusan.",
    "Rasulullah shallallahu 'alaihi wa sallam bersabda kepada Ali: \"Katakanlah: 'Allaahummahdinii wa saddidnii.' Dan ingatlah dengan petunjuk itu petunjukmu di jalan, dan dengan kelurusan itu lurusnya anak panah.\" (HR. Muslim no. 2725)",
    E["words"], E["points"], "#doapetunjuk #hidayah #istiqamah #doasingkat #panah")


def cover(im):
    std_cover(im, BG, 192, "Luruskan Aku", "seperti Anak Panah", "allaahummahdinii wa saddidnii", INK, ACC, 116, 104)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
