"""379 · Adil kepada anak-anak — An-Nu‘man bin Basyir diberi hadiah oleh ayahnya, lalu ayahnya meminta Rasulullah menjadi saksi. Beliau bertanya: “Apakah semua anakmu engkau beri seperti ini?” Ia menjawab tidak. Beliau bersabda: “Ittaqullaaha wa‘diluu baina aulaadikum” (HR. Bukhari no. 2587; Muslim no. 1623).
Gaya: patung gantung kinetik (mobile) gaya modernis — batang-batang kawat hitam dan bentuk-bentuk datar berwarna primer tergantung dari langit-langit; satu bentuk diberi tambahan sehingga mobile miring, lalu bentuk-bentuk lain ikut diberi bagian yang sama dan seluruh mobile kembali seimbang, berputar pelan. Tanpa sosok manusia."""
from rich3 import *

NAME = "379_wa_diluu_baina_aulaadikum"
INK = (30, 30, 34); ACC = (210, 50, 40); BG = (242, 238, 228)
PH = [("اتَّقُوا اللهَ وَاعْدِلُوا بَيْنَ أَوْلَادِكُمْ", "Ittaqullaaha wa‘diluu baina aulaadikum", "Bertakwalah kepada Allah dan berlaku adillah di antara anak-anak kalian", 88)]
REPS = 12
E = dict(no=379, title="Adil kepada Anak", sub="Keseimbangan kasih dalam keluarga",
         story=[("Basyir memberi hadiah kepada anaknya, An-Nu‘man,", "lalu meminta Rasulullah shallallahu ‘alaihi wa sallam menjadi saksi."),
                ("Beliau bertanya: “Apakah semua anakmu engkau beri seperti ini?”", "Basyir menjawab: “Tidak.”"),
                ("Beliau bersabda: “Bertakwalah kepada Allah dan berlaku adillah di antara anak-anak kalian.”", "Basyir pun menarik kembali hadiah itu.")],
         words=[("اتَّقُوا", "bertakwalah"), ("اعْدِلُوا", "berlaku adillah"), ("بَيْنَ", "di antara"),
                ("أَوْلَادِكُمْ", "anak-anak kalian"), ("أَشْهَدُ", "aku bersaksi")],
         tips=["Beri hadiah yang setara kepada setiap anak", "Bagi waktu dan perhatian dengan adil",
               "Jangan membandingkan anak satu dengan lainnya", "Dengarkan setiap anak dengan sungguh-sungguh",
               "Puji usaha masing-masing anak", "Hindari pilih kasih di depan saudaranya"],
         msg=("Setiap bagian seimbang", "keluarga pun tenang berputar"),
         dalil="Allah Ta'ala berfirman: “Sesungguhnya Allah menyuruh (kamu) berlaku adil dan berbuat kebajikan, memberi kepada kaum kerabat.”",
         src="QS. AN-NAHL: 90", says="", dsize=44,
         virt=[("Orang-orang yang adil di sisi Allah berada di atas mimbar-mimbar cahaya: mereka yang adil dalam hukum, keluarga, dan apa yang mereka urus.", "HR. MUSLIM NO. 1827"),
               ("Berlaku adillah, karena adil itu lebih dekat kepada takwa.", "QS. AL-MA'IDAH: 8")],
         when=[("SAAT MEMBERI HADIAH", "Setarakan"),
               ("SAAT MENEGUR", "Adil dan lembut"),
               ("SETIAP HARI", "Perhatian untuk semua")],
         points=["Adil kepada anak adalah perintah takwa.",
                 "Pilih kasih menumbuhkan permusuhan antarsaudara.",
                 "Orang yang adil berada di atas mimbar cahaya."],
         reflect="Apakah semua anakku (atau adikku) merasa diperlakukan adil?",
         panel=(248, 244, 236, 238), dot_y=720, tip_y=1770, ph_y=330)
SEQ, T = plan2(3, 5, [rlen(p[0], base=3.2) for p in PH] * REPS, 1.0, 2, 3, 3)
DUR = T["DUR"]
_c = {}
TOPX, TOPY = W / 2, 900
COLS = [(220, 50, 40), (30, 70, 160), (240, 190, 40), (30, 30, 34)]


def shape(d, x, y, k, s):
    col = COLS[k % 4]
    if k % 3 == 0:
        d.ellipse((x - 46 * s, y - 46 * s, x + 46 * s, y + 46 * s), fill=col)
    elif k % 3 == 1:
        d.polygon([(x - 60 * s, y - 10 * s), (x + 50 * s, y - 40 * s), (x + 40 * s, y + 40 * s)], fill=col)
    else:
        d.ellipse((x - 70 * s, y - 30 * s, x + 70 * s, y + 30 * s), fill=col)


def frame(t):
    cov = FLAGS["cover"]
    tt = 60 if cov else t
    cyc = 0.8 if cov else (tt / 36.0) % 1
    c = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(c)
    # bagian (pemberian): satu anak dulu, lalu semua setara
    extra = [0, 0, 0, 0]
    a1 = ease(clamp((cyc - 0.1) / 0.1))
    extra[0] = a1
    for k in (1, 2, 3):
        extra[k] = ease(clamp((cyc - 0.4 - (k - 1) * 0.08) / 0.08))
    fade = 1 - ease(clamp((cyc - 0.92) / 0.08))
    extra = [e * fade for e in extra]
    # ketidakseimbangan
    tilt_main = 0.28 * (extra[0] + extra[1] - extra[2] - extra[3]) / 2 + 0.02 * math.sin(tt * 0.9)
    tilt_l = 0.3 * (extra[0] - extra[1]) + 0.03 * math.sin(tt * 1.1)
    tilt_r = 0.3 * (extra[2] - extra[3]) + 0.03 * math.sin(tt * 1.3 + 1)
    spin = math.cos(tt * 0.35)  # rotasi semu (proyeksi)
    d.line([(TOPX, 860), (TOPX, 1000)], fill=INK, width=3)
    L = 330 * (0.75 + 0.25 * abs(spin))
    ax0 = (TOPX - L * math.cos(tilt_main), 1000 + L * math.sin(tilt_main))
    ax1 = (TOPX + L * math.cos(tilt_main), 1000 - L * math.sin(tilt_main))
    d.line([ax0, ax1], fill=INK, width=4)
    d.ellipse((TOPX - 6, 994, TOPX + 6, 1006), fill=INK)
    subs = [(ax0, tilt_l, 0, 1), (ax1, tilt_r, 2, 3)]
    for (p, tl, ka, kb) in subs:
        hang = (p[0], p[1] + 160)
        d.line([p, hang], fill=INK, width=3)
        l2 = 150 * (0.75 + 0.25 * abs(spin))
        b0 = (hang[0] - l2 * math.cos(tl), hang[1] + l2 * math.sin(tl))
        b1 = (hang[0] + l2 * math.cos(tl), hang[1] - l2 * math.sin(tl))
        d.line([b0, b1], fill=INK, width=3)
        for (q, k) in ((b0, ka), (b1, kb)):
            sy = q[1] + 150
            d.line([q, (q[0], sy)], fill=INK, width=2)
            shape(d, q[0], sy + 40, k, 1.0)
            if extra[k] > 0:
                # bagian tambahan (hadiah kecil) di bawah bentuk
                d.line([(q[0], sy + 86), (q[0], sy + 120)], fill=INK, width=2)
                r = 18 * extra[k]
                d.rounded_rectangle((q[0] - r, sy + 120, q[0] + r, sy + 120 + 2 * r), 4, fill=(250, 250, 250), outline=INK, width=2)
                d.line([(q[0], sy + 120), (q[0], sy + 120 + 2 * r)], fill=ACC, width=3)
    bal = abs(tilt_main) < 0.06 and abs(tilt_l) < 0.08 and abs(tilt_r) < 0.08
    lab = "seimbang: semua diberi sama" if bal and cyc > 0.5 else ("satu diberi lebih: miring" if cyc < 0.45 and extra[0] > 0.5 else "")
    if lab:
        d.text((W / 2, 1690), lab, font=font("hand", 44), fill=ACC, anchor="mm")
    top = vgrad(W, 880, [(0, BG + (255,)), (0.8, BG + (238,)), (1, BG + (0,))])
    c.alpha_composite(top, (0, 0))
    std_layers2(c, t, T, SEQ, PH, REPS, E, INK, ACC)
    return c


def audio():
    return ep_audio(DUR, SEQ, T, E, 3790, ((65.4, 0.4), (98, 0.3), (130.8, 0.15), (196, 0.05)), ("tick", "bead"))


CAPTION = make_caption2(E, "⚖️", PH,
    "Bertakwalah kepada Allah dan berlaku adillah di antara anak-anak kalian.",
    "Rasulullah shallallahu ‘alaihi wa sallam bersabda: \"Bertakwalah kepada Allah dan berlaku adillah di antara anak-anak kalian.\" (HR. Bukhari no. 2587; Muslim no. 1623)",
    "#adil #parenting #akhlakrasulullah #dzikirharian")


def cover(im):
    std_cover(im, BG, 379, "Adil kepada", "Anak", "wa‘diluu baina aulaadikum", INK, ACC, 124, 150)


if __name__ == "__main__":
    main(NAME, frame, audio, CAPTION, 4.5, cover, DUR)
