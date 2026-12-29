"""298 · Amalan Nabi: shalat Dhuha — sedekah bagi 360 ruas tulang tercukupi dengan dua rakaat Dhuha (HR. Muslim no. 720); Nabi shalat Dhuha empat rakaat dan menambah sekehendak Allah (HR. Muslim no. 719).
Gaya: sinar matahari Art Deco — kipas 360 garis emas memancar dari matahari pagi di atas cakrawala bertingkat, menyala satu per satu seperti sedekah setiap ruas tulang."""
from rich3 import *

NAME = "298_dua_rakaat_dhuha"
INK = (246, 240, 222); ACC = (232, 192, 108); BG = (18, 52, 56)
PH = [("يُصْبِحُ عَلَىٰ كُلِّ سُلَامَىٰ مِنْ أَحَدِكُمْ صَدَقَةٌ", "Yushbihu ‘alaa kulli sulaamaa min ahadikum shadaqah", "Setiap pagi, tiap ruas tulang kalian wajib bersedekah", 62),
      ("وَيُجْزِئُ مِنْ ذَٰلِكَ رَكْعَتَانِ يَرْكَعُهُمَا مِنَ الضُّحَىٰ", "wa yujzi-u min dzaalika rak‘ataani yarka‘uhumaa minadh dhuhaa", "semua itu tercukupi dengan dua rakaat di waktu Dhuha", 54)]
REPS = 5
E = dict(no=298, title="Dua Rakaat di Waktu Dhuha", sub="Sedekah untuk 360 ruas tulang",
         story=[("Setiap pagi tubuh kita bangun dengan 360 sendi", "yang bergerak tanpa rasa sakit."),
                ("Nabi shallallahu ‘alaihi wa sallam bersabda: setiap sendi itu", "wajib bersedekah setiap hari."),
                ("Tasbih, tahmid, amar ma‘ruf adalah sedekah…", "dan semua itu tercukupi dengan dua rakaat Dhuha.")],
         words=[("يُصْبِحُ", "memasuki pagi"), ("سُلَامَىٰ", "ruas tulang, sendi"), ("صَدَقَةٌ", "sedekah"),
                ("يُجْزِئُ", "mencukupi"), ("الضُّحَىٰ", "waktu Dhuha")],
         tips=["Shalat Dhuha saat matahari mulai meninggi", "Minimal dua rakaat, boleh lebih",
               "Waktu terbaik saat terik mulai terasa", "Jadikan jeda Dhuha di sela pekerjaan",
               "Syukuri kesehatan setiap sendi", "Amalan pagi yang ringan namun agung"],
         msg=("Tiga ratus enam puluh sinar menyala", "dua rakaat Dhuha mencukupi semuanya"),
         dalil="Nabi shallallahu ‘alaihi wa sallam bersabda: “Setiap pagi, setiap ruas tulang salah seorang dari kalian ada kewajiban sedekah. Setiap tasbih sedekah, setiap tahmid sedekah… dan semua itu tercukupi dengan dua rakaat yang dikerjakan di waktu Dhuha.”",
         src="HR. MUSLIM NO. 720", says="", dsize=40,
         virt=[("Aisyah berkata: Rasulullah shalat Dhuha empat rakaat dan menambah sekehendak Allah.", "HR. MUSLIM NO. 719"),
               ("Kekasihku berwasiat kepadaku tiga hal: puasa tiga hari setiap bulan, dua rakaat Dhuha, dan witir sebelum tidur.", "HR. BUKHARI NO. 1981")],
         when=[("WAKTU DHUHA", "Sejak matahari naik setinggi tombak hingga sebelum zawal"),
               ("WAKTU TERBAIK", "Saat panas mulai terasa (shalatul awwabin)"),
               ("JUMLAH RAKAAT", "Dua, empat, atau lebih, salam setiap dua rakaat")],
         points=["Kesehatan sendi adalah nikmat yang menuntut syukur setiap hari.",
                 "Dua rakaat Dhuha menjadi sedekah untuk seluruh tubuh.",
                 "Nabi mengamalkan dan mewasiatkannya kepada sahabat."],
         reflect="Sudahkah tubuhku bersedekah hari ini dengan dua rakaat Dhuha?",
         panel=(22, 60, 64, 240), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=2.6) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
SX, SY = W / 2, 1500
_c = {}


def frame(t):
    cov = FLAGS["cover"]
    P = 0.85 if cov else prog(t, SEQ)
    tt = 30 if cov else t
    c = vgrad(W, H, [(0, BG + (255,)), (0.7, (30, 80, 82, 255)), (1, (60, 110, 100, 255))])
    l = layer(); d = ImageDraw.Draw(l)
    on = clamp(P / 0.85) * 360
    for k in range(360):
        a = math.pi + math.pi * (k + 0.5) / 360
        q = clamp(on - k * 1.0)
        R0 = 200; R1 = 520 + (60 if k % 10 == 0 else 0) + (30 if k % 5 == 0 else 0)
        col = (232, 192, 108, int(40 + 200 * q)) if q > 0 else (232, 192, 108, 28)
        d.line([(SX + R0 * math.cos(a), SY + R0 * math.sin(a)), (SX + R1 * math.cos(a), SY + R1 * math.sin(a))], fill=col, width=2 if k % 10 else 4)
    c.alpha_composite(l)
    # matahari bertingkat Art Deco
    d = ImageDraw.Draw(c)
    rise = 40 * (1 - ease(clamp(P * 2)))
    for k, col in enumerate([(250, 214, 140), (242, 190, 110), (232, 160, 90)]):
        r = 170 - k * 40
        d.pieslice((SX - r, SY - r + rise, SX + r, SY + r + rise), 180, 360, fill=col)
    paste(c, radial_glow(260, (255, 220, 150, 80), 1.4), SX, SY, 0.6 + 0.4 * clamp(P))
    d = ImageDraw.Draw(c)
    # cakrawala bertingkat
    for k, col in enumerate([(24, 70, 72), (20, 60, 62), (16, 50, 52), (12, 40, 42)]):
        y = SY + k * 60
        d.rectangle((0, y, W, y + 60), fill=col)
        d.line([(0, y), (W, y)], fill=(232, 192, 108), width=2 if k == 0 else 1)
    d.text((SX, SY + 150), f"{int(on):03d} / 360", font=font("mono", 34, 700), fill=ACC, anchor="mm")
    d.text((SX, SY + 200), "ruas tulang bersedekah", font=font("sans", 24, 600), fill=(200, 220, 210), anchor="mm")
    top = vgrad(W, 780, [(0, BG + (255,)), (0.85, BG + (235,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 2980, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("sparkle", "bead"))


CAPTION = make_caption2(E, "☀️", PH,
    "Setiap pagi, setiap ruas tulang kalian ada kewajiban sedekah… dan semua itu tercukupi dengan dua rakaat yang dikerjakan di waktu Dhuha.",
    "Nabi shallallahu 'alaihi wa sallam bersabda: \"Yushbihu 'alaa kulli sulaamaa min ahadikum shadaqah… wa yujzi-u min dzaalika rak'ataani yarka'uhumaa minadh dhuhaa.\" (HR. Muslim no. 720)",
    "#shalatdhuha #sunnahnabi #amalanrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 298, "Dua Rakaat", "Dhuha", "rak‘ataani minadh dhuhaa", INK, ACC, 136, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
