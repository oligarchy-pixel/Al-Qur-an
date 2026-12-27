"""235 · Doa perlindungan dari lilitan utang dan kemenangan musuh: “Allaahumma innii a‘uudzu bika min ghalabatid daini, wa ghalabatil ‘aduwwi, wa syamaatatil a‘daa’” (HR. An-Nasa’i no. 5475; shahih).
Gaya: cetak risograf dua warna (merah muda fluoresen & biru) dengan registrasi sedikit bergeser — rantai besar yang mata rantainya terlepas satu per satu, lalu burung terbang bebas."""
from common import *
from rich2 import *

NAME = "235_ghalabatid_daini_wa_ghalabatil_aduww"
INK = (34, 50, 120); ACC = (236, 80, 130); BG = (244, 240, 232)
PH = [("اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ غَلَبَةِ الدَّيْنِ", "Allaahumma innii a‘uudzu bika min ghalabatid daini", "Ya Allah, aku berlindung kepada-Mu dari lilitan utang", 84),
      ("وَغَلَبَةِ الْعَدُوِّ", "wa ghalabatil ‘aduwwi", "dan dari dikalahkan oleh musuh", 120),
      ("وَشَمَاتَةِ الْأَعْدَاءِ", "wa syamaatatil a‘daa’", "serta dari kegembiraan musuh atas musibah yang menimpaku", 116)]
REPS = 4
E = dict(no=235, title="Lepas dari Lilitan Utang", sub="Doa Rasulullah dari tiga beban yang menghimpit",
         story=[("Utang yang menumpuk bisa membuat orang", "berbohong ketika bicara dan ingkar ketika berjanji…"),
                ("Rasulullah berlindung dari utang yang “menguasai”,", "dari musuh yang menang, dan dari musuh yang bersorak"),
                ("Tiga beban yang menghimpit dada,", "dan hanya Allah yang mampu melepaskannya")],
         words=[("غَلَبَةِ", "dikuasai, dikalahkan"), ("الدَّيْنِ", "utang"), ("الْعَدُوِّ", "musuh"),
                ("شَمَاتَةِ", "gembira atas musibahku"), ("الْأَعْدَاءِ", "para musuh")],
         tips=["Allah mampu melunasi utang sebesar gunung", "Berutang seperlunya, lunasi segera",
               "Niat kuat melunasi, Allah akan menolong", "Jangan biarkan utang menguasai hidup",
               "Musuh tak akan menang tanpa izin Allah", "Biarkan Allah yang menjaga kehormatanku"],
         msg=("Setiap rantai punya kunci,", "dan kuncinya ada di sisi Allah"),
         dalil="Dari ‘Abdullah bin ‘Amr radhiyallahu ‘anhuma, bahwa Rasulullah shallallahu ‘alaihi wa sallam biasa berdoa dengan kalimat-kalimat ini: “Allaahumma innii a‘uudzu bika min ghalabatid daini, wa ghalabatil ‘aduwwi, wa syamaatatil a‘daa’.”",
         src="HR. AN-NASA’I NO. 5475", says="", dsize=42,
         virt=[("Siapa mengambil harta orang dengan niat melunasinya, Allah akan melunasinya untuknya.", "HR. AL-BUKHARI NO. 2387"),
               ("Seseorang berutang lalu berbicara dan berdusta, berjanji dan mengingkari.", "HR. AL-BUKHARI NO. 832")],
         when=[("SAAT TERLILIT UTANG", "Bersama usaha nyata untuk melunasinya"),
               ("SAAT DIZALIMI", "Ketika ada pihak yang memusuhi"),
               ("SETELAH SHALAT", "Rasulullah biasa membacanya")],
         points=["Utang bukan aib, tetapi jangan sampai ia menguasai diri.",
                 "Niat jujur melunasi mengundang pertolongan Allah.",
                 "Serahkan kehormatanmu kepada Allah, bukan kepada balas dendam."],
         reflect="Rantai apa yang paling membebaniku hari ini, dan langkah kecil apa untuk melepasnya?",
         panel=(248, 244, 238, 248), dot_y=650, tip_y=1770, ph_y=340)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.3) for p in PH] * REPS, 1.2, 2, 3, 3)
DUR = T["DUR"]
NL = 12

_c = {}
def assets():
    if _c: return _c
    bg = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(bg)
    for k in range(0, H, 60):
        for x in range(0 if (k // 60) % 2 else 30, W, 60):
            if k > 760: d.ellipse((x - 3, k - 3, x + 3, k + 3), fill=(236, 220, 220))
    _c["bg"] = bg
    return _c


def link_pts(k):
    x = 540 + 30 * math.sin(k * 0.5)
    y = 840 + k * 80
    return x, y


def frame(t):
    A = assets(); cov = FLAGS["cover"]
    c = A["bg"].copy()
    P = 0.4 if cov else prog(t, SEQ)
    lay = {}
    for nm, col, off in (("b", INK, (0, 0)), ("p", ACC, (7, -5))):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        for k in range(NL):
            x, y = link_pts(k)
            st = 0.08 + 0.7 * (NL - 1 - k) / (NL - 1)
            q = clamp((P - st) / 0.12)
            land = 1630 - (k % 3) * 40
            fall = ease(q) * (land - y)
            x += ease(q) * (-380 + (k * 67) % 760)
            a = 255 - 90 * q
            vertical = k % 2 == 0
            w_, h_ = (84, 130) if vertical else (26, 130)
            if q > 0.5: w_, h_ = 130, 70
            if nm == "b":
                d.rounded_rectangle((x - w_ / 2 + off[0], y - h_ / 2 + off[1] + fall, x + w_ / 2 + off[0], y + h_ / 2 + off[1] + fall), 30, outline=col + (int(a * 0.9),), width=16)
            else:
                d.rounded_rectangle((x - w_ / 2 + off[0], y - h_ / 2 + off[1] + fall, x + w_ / 2 + off[0], y + h_ / 2 + off[1] + fall), 30, outline=col + (int(a * 0.6),), width=8)
        if nm == "p":
            # burung bebas
            nb = int(8 * clamp((P - 0.3) / 0.7))
            for k in range(nb):
                ph = (t * 0.07 + k * 0.13) % 1
                bx = 140 + k * 110 + 40 * math.sin(t + k); by = 1700 - ph * 900
                wv = 18 * math.sin(t * 7 + k)
                d.line([(bx - 26, by - wv), (bx, by), (bx + 26, by - wv)], fill=ACC + (230,), width=7)
        lay[nm] = L
    c.alpha_composite(lay["b"]); c.alpha_composite(lay["p"])
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    x = pad_bed(DUR, ((73.4, 0.4), (110, 0.3), (146.8, 0.2), (220, 0.05)), 0.011, (800, 3000, 0.003), 2351)
    s = np.zeros_like(x)
    for i, (st, en, nm) in enumerate(SEQ): place(s, sfx("tick" if i % 2 else "thump", 2352 + i), st + 0.3, 0.05, (-1) ** i * 0.3)
    rich_sfx2(s, T, E, 2380)
    return finish(x, s, SEQ)


CAPTION = make_caption2(E, "⛓️", PH,
    "Ya Allah, aku berlindung kepada-Mu dari lilitan utang, dari dikalahkan oleh musuh, dan dari kegembiraan musuh atas musibah yang menimpaku.",
    "Dari 'Abdullah bin 'Amr radhiyallahu 'anhuma, bahwa Rasulullah shallallahu 'alaihi wa sallam biasa berdoa: \"Allaahumma innii a'uudzu bika min ghalabatid daini, wa ghalabatil 'aduwwi, wa syamaatatil a'daa'.\" (HR. An-Nasa'i no. 5475)",
    "#doalunasutang #doaperlindungan #doanabi #dzikirharian #lepasutang")


def cover(im):
    std_cover(im, BG, 235, "Lepas dari", "Lilitan Utang", "min ghalabatid daini wa ghalabatil ‘aduww", INK, ACC, 140, 126)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
