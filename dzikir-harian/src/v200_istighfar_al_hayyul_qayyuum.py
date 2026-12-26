"""200 · Istighfar “Astaghfirullaahal ‘azhiimal ladzii laa ilaaha illaa huwal hayyul qayyuumu wa atuubu ilaih” (HR. Abu Dawud no. 1517, Tirmidzi no. 3577).
Gaya: episode ke-200 — gerbang ampunan berornamen arabesk zamrud-emas yang terbuka sedikit demi sedikit setiap istighfar, cahaya dan debu berkilau mengalir keluar."""
from common import *
from rich2 import *

NAME = "200_istighfar_al_hayyul_qayyuum"
INK = (240, 234, 214); ACC = (226, 186, 96); BG = (10, 40, 38)
PH = [("أَسْتَغْفِرُ اللهَ الْعَظِيمَ الَّذِي لَا إِلَٰهَ إِلَّا هُوَ", "Astaghfirullaahal ‘azhiimal ladzii laa ilaaha illaa huwa", "Aku memohon ampun kepada Allah Yang Mahaagung, yang tiada sesembahan yang benar selain Dia", 70),
      ("الْحَيُّ الْقَيُّومُ وَأَتُوبُ إِلَيْهِ", "al-hayyul qayyuumu wa atuubu ilaih", "Yang Mahahidup lagi terus-menerus mengurus makhluk-Nya, dan aku bertaubat kepada-Nya", 84)]
REPS = 4
E = dict(no=200, title="Istighfar yang Menghapus Dosa Besar", sub="Episode ke-200 · pintu ampunan selalu terbuka",
         story=[("Lari dari medan perang termasuk dosa besar,", "dosa yang membuat banyak orang putus asa…"),
                ("Namun Rasulullah mengabarkan sebuah istighfar:", "dosa itu pun diampuni bagi yang mengucapkannya"),
                ("Jika dosa sebesar itu bisa diampuni,", "jangan pernah merasa pintu taubat tertutup untukmu")],
         words=[("أَسْتَغْفِرُ", "aku memohon ampun"), ("الْعَظِيمَ", "Yang Mahaagung"), ("الْحَيُّ", "Yang Mahahidup"),
                ("الْقَيُّومُ", "Yang terus mengurus"), ("أَتُوبُ", "aku bertaubat"), ("إِلَيْهِ", "kepada-Nya")],
         tips=["Ingat satu dosa yang paling kusesali", "Menyesal dengan sungguh-sungguh, bukan sekadar lisan",
               "Bertekad untuk tidak mengulanginya", "Yakin: Allah Mahahidup, Dia mendengar istighfarku saat ini",
               "Ampunan-Nya lebih luas daripada dosaku"],
         msg=("Sebesar apa pun dosamu,", "ampunan Allah jauh lebih besar"),
         dalil="“Barangsiapa mengucapkan: ‘Astaghfirullaahal ‘azhiimal ladzii laa ilaaha illaa huwal hayyul qayyuumu wa atuubu ilaih,’ niscaya dosa-dosanya diampuni, walaupun ia pernah lari dari medan perang.”",
         src="HR. ABU DAWUD NO. 1517 · TIRMIDZI NO. 3577", says="Rasulullah shallallahu ‘alaihi wa sallam bersabda:", dsize=44,
         virt=[("Diampuni dosanya, walaupun ia pernah lari dari medan perang.", "HR. ABU DAWUD NO. 1517"),
               ("Menyebut dua nama agung: Al-Hayyu dan Al-Qayyum.", "QS. AL-BAQARAH: 255"),
               ("Rasulullah sendiri beristighfar lebih dari 70 kali sehari.", "HR. BUKHARI NO. 6307")],
         when=[("KAPAN SAJA", "Terutama setelah terjatuh dalam dosa"),
               ("WAKTU SAHUR", "Mereka yang memohon ampun di waktu sahur dipuji Allah"),
               ("SETIAP HARI", "Jadikan wirid harian bersama istighfar lainnya")],
         how="Syarat taubat: menyesal, berhenti, bertekad tidak mengulang",
         points=["Tidak ada dosa yang terlalu besar bagi ampunan Allah.",
                 "Istighfar sejati disertai penyesalan dan perubahan.",
                 "Mengenal nama-nama Allah menambah kekhusyukan doa."],
         reflect="Dosa apa yang selama ini kuanggap terlalu besar untuk diampuni?",
         panel=(8, 34, 32, 244), dot_y=628, tip_y=1740, ph_y=330)
SEQ, T = plan2(3, 6, [rlen(p[0], base=3.4) for p in PH] * REPS, 1.4, 3, 3, 3)
DUR = T["DUR"]
DX, DY, DW, DH = 540, 1260, 560, 820   # pusat & ukuran gerbang

_c = {}
def door_leaf(w, h, flip):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w - 1, h - 1), fill=(16, 82, 70), outline=(214, 172, 84), width=8)
    # pola bintang 8 bergrid
    for gy in range(3):
        for gx in range(2):
            cx = w * (0.28 + 0.44 * gx); cy = h * (0.2 + 0.3 * gy); r = w * 0.17
            pts = [(cx + (r if i % 2 == 0 else r * 0.5) * math.cos(math.pi * i / 8), cy + (r if i % 2 == 0 else r * 0.5) * math.sin(math.pi * i / 8)) for i in range(16)]
            d.polygon(pts, outline=(214, 172, 84), width=4)
            d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=(214, 172, 84))
    kx = w - 30 if not flip else 30
    d.ellipse((kx - 14, h * 0.55 - 14, kx + 14, h * 0.55 + 14), fill=(230, 196, 110))
    return im


def assets():
    if _c: return _c
    bg = vgrad(W, H, [(0, (10, 36, 36)), (0.6, (14, 50, 46)), (1, (8, 28, 28))])
    d = ImageDraw.Draw(bg)
    # dinding & lengkung
    x0, y0 = DX - DW / 2, DY - DH / 2
    d.rectangle((x0 - 90, y0 - 40, x0 + DW + 90, DY + DH / 2 + 40), fill=(22, 62, 56))
    d.pieslice((x0 - 90, y0 - 250, x0 + DW + 90, y0 + 250), 180, 360, fill=(22, 62, 56))
    d.arc((x0 - 60, y0 - 220, x0 + DW + 60, y0 + 220), 180, 360, fill=(214, 172, 84), width=8)
    d.rectangle((0, DY + DH / 2 + 40, W, H), fill=(10, 30, 30))
    _c["bg"] = bg
    _c["L"] = door_leaf(DW // 2, DH, False); _c["R"] = door_leaf(DW // 2, DH, True)
    lt = vgrad(DW, DH, [(0, (255, 244, 210)), (1, (255, 214, 150))])
    _c["light"] = lt
    return _c


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = prog(t, SEQ)
    o = ease(P) if not cov else 0.55
    x0, y0 = DX - DW / 2, DY - DH / 2
    # cahaya di balik gerbang
    c.alpha_composite(fade(A["light"], 0.25 + 0.75 * o), (int(x0), int(y0)))
    paste(c, radial_glow(700, (255, 220, 150, 110), 2), DX, DY, o)
    # daun pintu menyempit (berayun)
    hw = DW // 2
    wl = max(8, int(hw * math.cos(o * 1.35)))
    Lf = A["L"].resize((wl, DH)); Rf = A["R"].resize((wl, DH))
    c.alpha_composite(Lf, (int(x0), int(y0))); c.alpha_composite(Rf, (int(x0 + DW - wl), int(y0)))
    # berkas cahaya ke lantai
    if o > 0.05:
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        gap0, gap1 = x0 + wl, x0 + DW - wl
        ld.polygon([(gap0, DY + DH / 2), (gap1, DY + DH / 2), (gap1 + 260 * o, H), (gap0 - 260 * o, H)], fill=(255, 226, 160, int(70 * o)))
        c.alpha_composite(L.filter(ImageFilter.GaussianBlur(8)))
    # debu berkilau
    rng = np.random.default_rng(200); d = ImageDraw.Draw(c)
    for i in range(40):
        bx = DX + rng.uniform(-1, 1) * DW * 0.5 * o; ph = rng.uniform(0, 30); sp = rng.uniform(10, 26)
        by = DY + DH / 2 - ((t * sp + ph * 20) % (DH + 200)); r = rng.uniform(1.5, 3.5)
        al = int(200 * o * (0.5 + 0.5 * math.sin(t * 2 + i)))
        d.ellipse((bx - r, by - r, bx + r, by + r), fill=(255, 240, 200, al))
    # lencana 200 di intro
    if not cov:
        a = window(t, 0.2, 4.2, 0.6, 0.6)
        if a > 0:
            b = Image.new("RGBA", (260, 260), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
            bd.ellipse((10, 10, 250, 250), outline=ACC + (255,), width=6); bd.ellipse((26, 26, 234, 234), outline=ACC + (140,), width=2)
            bd.text((130, 120), "200", font=font("serif", 92, 700), fill=ACC + (255,), anchor="mm")
            bd.text((130, 185), "EPISODE", font=font("sans", 22, 700), fill=ACC + (255,), anchor="mm")
            paste(c, b, W / 2, 760, a, 0.9 + 0.1 * back_out(clamp((t - 0.2) / 0.8)))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((98, 0.4), (146.8, 0.3), (196, 0.22), (293.7, 0.06)), 0.011, (200, 1600, 0.004), 2001)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("bead", 2002 + i), st + 0.2, 0.06, (-1) ** i * 0.2)
    for r in range(REPS): place(s, sfx("thump", 2030 + r), SEQ[r * 2][0], 0.05)
    place(s, sfx("sparkle", 2040), T["T1"] - 1, 0.1)
    rich_sfx2(s, T, E, 2050)
    return finish(x, s, SEQ, rv=(1.8, 0.25))


CAPTION = make_caption2(E, "🚪✨", PH,
    "Aku memohon ampun kepada Allah Yang Mahaagung, yang tiada sesembahan yang benar selain Dia, Yang Mahahidup lagi terus-menerus mengurus makhluk-Nya, dan aku bertaubat kepada-Nya.",
    "Rasulullah shallallahu 'alaihi wa sallam bersabda: \"Barangsiapa mengucapkan: Astaghfirullaahal 'azhiimal ladzii laa ilaaha illaa huwal hayyul qayyuumu wa atuubu ilaih, niscaya dosa-dosanya diampuni, walaupun ia pernah lari dari medan perang.\" (HR. Abu Dawud no. 1517, Tirmidzi no. 3577)",
    "#istighfar #taubat #ampunan #alhayyulqayyum #episode200")


def cover(im):
    std_cover(im, BG, 200, "Istighfar yang", "Menghapus Dosa Besar", "astaghfirullaahal ‘azhiim · al-hayyul qayyuum", INK, ACC, 116, 96)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
