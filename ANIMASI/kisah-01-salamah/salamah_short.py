"""Kisah Para Sahabat #01 (versi Short 9:16, < 3 menit) - Salamah bin al-Akwa' radhiyallahu 'anhu.
Sumber: Sahih al-Bukhari nomor 4194 dan Sahih Muslim nomor 1807. Karakter tanpa wajah;
Rasulullah shalallahu alaihi wasallam tidak digambarkan; tanpa adegan kekerasan grafis."""
import sys, os, math
os.environ.setdefault("ANIM_W", "1080"); os.environ.setdefault("ANIM_H", "1920")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
from anim2d import *

TOTAL = 165.0
OUT = os.environ.get("ANIM_OUT", "/tmp/claude-0/s/168649344305/scratchpad/anim/out01s")
HZ = 1120          # ufuk
GR = 1660          # garis kaki (dekat)
A = {}

def build():
    if A: return
    A["night"] = Desert("dawn", width=2600, horizon=HZ, sun_x=760, sun_y=1180, seed=31)
    A["dawn"] = Desert("dawn", width=3000, horizon=HZ, sun_x=760, sun_y=1020, seed=11)
    A["gold"] = Desert("golden", width=12000, horizon=HZ, sun_x=300, sun_y=930, seed=4)
    A["sunset"] = Desert("sunset", width=3000, horizon=HZ, sun_x=540, sun_y=1040, seed=8, trees=False)
    A["sal"] = Human("salamah", 1.6); A["sal_m"] = Human("salamah", 1.15); A["sal_s"] = Human("salamah", 0.8)
    A["servant"] = Human("muslim", 1.3)
    A["raider"] = Human("raider", 1.05); A["raider_s"] = Human("raider", 0.55); A["mus"] = Human("muslim", 1.0)
    A["horses"] = [Horse(c, 1.05) for c in ("black", "bay", "black", "dun")]
    A["horse_s"] = Horse("black", 0.55)
    A["mh"] = [Horse(c, 0.95) for c in ("grey", "bay", "dun")]
    A["camel"] = Camel(1.0); A["camel_s"] = Camel(0.55)
    A["post"] = Post()
    hill = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(hill)
    yv = ridge(256, 0.45, 21); xs = np.linspace(-50, W + 50, 256)
    d.polygon([(-50, H)] + [(x, 1500 - 300 * math.exp(-((x - 620) / 380) ** 2) - 30 * y) for x, y in zip(xs, yv)] + [(W + 50, H)], fill=(52, 30, 26, 255))
    A["hill"] = hill
    cliff = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cliff)
    d.polygon([(-40, H), (-40, 1180), (220, 1130), (430, 1190), (520, 1300), (470, 1500), (540, 1700), (500, H)], fill=(70, 40, 30, 255))
    d.polygon([(W + 40, H), (W + 40, 1150), (860, 1120), (650, 1230), (600, 1450), (640, 1700), (600, H)], fill=(60, 34, 26, 255))
    d.polygon([(220, 1130), (430, 1190), (380, 1205), (200, 1150)], fill=(150, 96, 64, 255))
    A["cliff"] = cliff
    A["tshade"] = radial(W, H, 540, 560, 640, 460, (16, 10, 8), 1.2, 0.65)
    A["T"] = texts()

TX = {}
def texts():
    T = {}
    sub = lambda s, size=50, **kw: subtitle(s, size, max_w=940, **kw)
    gold = (236, 206, 140)
    T["h1"] = subtitle("SATU ORANG", 110, (250, 244, 232), max_w=1000)
    T["h2"] = subtitle("melawan perampok berkuda", 66, gold, italic=True, max_w=1000)
    T["kicker"] = spaced_text("KISAH PARA SAHABAT", 28, gold, 10)
    T["t_ar"] = arabic("سَلَمَةُ بْنُ الْأَكْوَعِ", 110, max_w=960)
    T["t_lat"] = subtitle("Salamah bin al-Akwa'", 84, (250, 244, 232), max_w=1000)
    T["t_ra"] = subtitle("radhiyallahu 'anhu", 48, gold, italic=True)
    T["t_sub"] = spaced_text("PELARI DARI DZI QARAD", 26, (230, 224, 210), 8)
    def s(key, text, size=50, **kw): T[key] = sub(text, size, **kw)
    s("a1", "Menjelang subuh, Salamah bin al-Akwa' keluar menuju al-Ghabah, di pinggir kota Madinah.")
    s("a2", "Seorang pelayan datang tergopoh-gopoh membawa kabar:")
    s("a2b", "\u201cUnta-unta Rasulullah shalallahu alaihi wasallam dirampas kabilah Ghathafan!\u201d", 50, col=gold, italic=True)
    s("a3", "Para perampok berkuda menggiring unta-unta itu menjauh dari Madinah.")
    s("a4", "Salamah naik ke bukit menghadap Madinah dan berseru tiga kali:")
    T["a4ar"] = arabic("يَا صَبَاحَاهْ", 140, max_w=900)
    s("a4b", "\u201cYa Sabahah!\u201d \u2014 seruannya terdengar hingga ke antara dua dataran berbatu Madinah.", 46, col=gold, italic=True)
    s("a5", "Lalu ia mengejar mereka seorang diri, berlari tanpa kuda.")
    T["a5ar"] = arabic("أَنَا ابْنُ الْأَكْوَعِ، وَالْيَوْمُ يَوْمُ الرُّضَّعِ", 76, max_w=960)
    s("a5b", "\u201cAkulah putra al-Akwa'! Hari ini hari binasanya orang-orang tercela.\u201d", 48, col=gold, italic=True)
    s("a6", "Ia seorang pemanah yang jitu. Panah demi panah membuat para perampok kewalahan.")
    s("a7", "Setiap kali ada penunggang yang berbalik mengejarnya, ia berlindung di balik pohon lalu memanah.")
    s("a8", "Satu per satu, unta-unta itu berhasil ia rebut kembali.")
    s("a8b", "Agar lari lebih ringan, mereka membuang lebih dari tiga puluh mantel dan tiga puluh tombak.")
    s("a8c", "Salamah menandai semuanya dengan tumpukan batu agar dikenali para sahabat.")
    s("a9", "Di sebuah celah gunung yang sempit, ia naik ke atas dan menghujani mereka dengan batu.")
    s("a10", "Pasukan berkuda kaum muslimin pun menyusul:")
    s("a10b", "al-Akhram al-Asadi, Abu Qatadah, dan al-Miqdad bin al-Aswad radhiyallahu 'anhum.", 48, col=gold, italic=True)
    s("a11", "Menjelang terbenam matahari, para perampok tiba di mata air Dzi Qarad hendak minum.")
    s("a11b", "Salamah terus mengusir mereka, hingga tak setetes pun sempat mereka minum.")
    s("a12", "Rasulullah shalallahu alaihi wasallam bersabda:", 48)
    T["a12ar"] = arabic("خَيْرُ فُرْسَانِنَا الْيَوْمَ أَبُو قَتَادَةَ\nوَخَيْرُ رَجَّالَتِنَا سَلَمَةُ".split("\n")[0], 76, max_w=960)
    T["a12ar2"] = arabic("وَخَيْرُ رَجَّالَتِنَا سَلَمَةُ", 76, max_w=960)
    s("a12b", "\u201cPasukan berkuda terbaik kita hari ini adalah Abu Qatadah, dan pejalan kaki terbaik kita adalah Salamah.\u201d", 46, col=gold, italic=True)
    s("a12c", "Beliau memberinya dua bagian sekaligus: bagian penunggang kuda dan bagian pejalan kaki.", 46)
    T["src"] = spaced_text("SAHIH AL-BUKHARI 4194  ·  SAHIH MUSLIM 1807", 22, (220, 200, 150), 4)
    s("a13", "Keberanian, kecepatan, dan keikhlasan seorang sahabat.", 54)
    s("a13b", "Follow @alurziyadahku untuk kisah sahabat berikutnya.", 44, col=gold, italic=True)
    T["wm"] = spaced_text("@ALURZIYADAHKU", 20, (240, 236, 226), 6)
    return T

# (mulai, selesai, kunci, y)
SUBS = [(11.6, 19.6, "a1", 430), (20.4, 23.6, "a2", 400), (23.4, 28.6, "a2b", 520), (29.4, 37.4, "a3", 430),
        (38.4, 41.4, "a4", 330), (48.4, 53.6, "a5", 430), (54.0, 61.6, "a5b", 560), (62.4, 67.6, "a6", 430),
        (76.4, 85.6, "a7", 430), (86.4, 90.2, "a8", 430), (90.4, 95.0, "a8b", 410), (95.2, 99.6, "a8c", 410),
        (100.4, 111.6, "a9", 430), (112.4, 116.4, "a10", 380), (115.8, 123.6, "a10b", 500),
        (124.4, 129.6, "a11", 410), (129.8, 135.6, "a11b", 410), (152.4, 160.0, "a13", 520), (154.4, 160.0, "a13b", 700)]

def human(fr, key, P, facing, x, y, t, D, **kw): draw_human_sprite(fr, A[key] if isinstance(key, str) else key, P, facing, x, y, t, D.p, **kw)

def arrow(fr, x0, y0, x1, y1, trail=True, L=110):
    d = ImageDraw.Draw(fr); ang = math.atan2(y1 - y0, x1 - x0)
    tx, ty = x1 - math.cos(ang) * L, y1 - math.sin(ang) * L
    if trail:
        tl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(tl).line((tx - math.cos(ang) * 300, ty - math.sin(ang) * 300, tx, ty), fill=(255, 240, 210, 120), width=7)
        fr.alpha_composite(tl.filter(ImageFilter.GaussianBlur(4)))
    d.line((tx, ty, x1, y1), fill=(110, 76, 46, 255), width=6)
    d.polygon([(x1, y1), (x1 - math.cos(ang - 0.4) * 26, y1 - math.sin(ang - 0.4) * 26), (x1 - math.cos(ang + 0.4) * 26, y1 - math.sin(ang + 0.4) * 26)], fill=(200, 196, 186, 255))
    d.polygon([(tx, ty), (tx - math.cos(ang - 0.6) * 22, ty - math.sin(ang - 0.6) * 22), (tx + math.cos(ang) * 16, ty + math.sin(ang) * 16)], fill=(176, 40, 34, 255))

# ------------------------------------------------------------ adegan
def sc_hook(t):
    D = A["gold"]
    if t < 1.6:     # kuda menyerbu dekat
        fr = D.render(3000)
        for i in range(2):
            hz = A["horses"][i]; x = -300 + t * 900 - i * 500
            draw_horse_sprite(fr, hz, hz.gallop(t * 10 + i), 1, x, GR - 40, t, D.p, A["raider"], pose_ride(t * 10), True)
        dust_puffs(fr, [lambda ts: (-400 + ts * 900, GR - 50)], t, D.p, life=1.0, rate=0.05, max_r=160, alpha=0.6)
        return camera(fr, 1.3, 540, 1350, shake=0.8, t=t, blur=2)
    if t < 3.2:     # busur ditarik, close-up
        fr = D.render(6000)
        human(fr, "sal", pose_aim(ease((t - 1.6) / 1.0)), 1, 420, GR - 230, t * 0.3, D, bow=ease((t - 1.6) / 1.0), wind=0.9)
        return camera(fr, 2.2, 560, GR - 470)
    fr = D.render(4000 + t * 300)   # siluet berlari di depan matahari
    human(fr, "sal", pose_run(t * 10.5), 1, 460, GR - 220, t, D, wind=1.6)
    return camera(fr, 1.0, blur=2)

def sc_title(t):
    D = A["dawn"]; fr = D.sky.copy()
    for f, L in D.layers[:3]: fr.alpha_composite(L.crop((int(200 + 600 * f), 0, int(200 + 600 * f) + W, H)))
    fr.alpha_composite(A["hill"])
    human(fr, "sal_m", pose_stand(t), 1, 620, 1185 - 170, t, D, wind=1.0, shadow=False)
    motes(fr, t, D.p, 70, 4, 0.6)
    return camera(fr, 1.0 + 0.04 * (t - 5) / 6, 540, 1200)

def sc_walk(t):     # menjelang subuh, berjalan dengan busur
    D = A["night"]; cx = 600 + (t - 11) * 110
    fr = D.render(cx)
    fr.alpha_composite(Image.new("RGBA", (W, H), (10, 14, 40, int(120 * (1 - fade(t, 13, 6))))))
    human(fr, "sal", pose_walk(t * 4.2), 1, 470, GR - 225, t, D, wind=0.7)
    D.foreground(fr, cx)
    motes(fr, t, D.p, 40, 6, 0.4)
    return camera(fr, 1.0 + 0.05 * (t - 11) / 9, 540, 1350)

def sc_servant(t):
    D = A["dawn"]; fr = D.render(1200)
    sx = lerp(1300, 700, ease((t - 20) / 2.6))
    run = t < 22.6
    human(fr, "servant", pose_run(t * 10) if run else pose_stand(t), -1, sx, GR - 190 - (0 if run else 0), t, D, wind=1.2 if run else 0.5)
    human(fr, "sal", pose_stand(t), 1, 290, GR - 225, t, D, wind=0.6)
    D.foreground(fr, 1200)
    return camera(fr, 1.05 + 0.08 * ease((t - 22) / 6), 520, 1380)

def raider_x(i, t, t0): return 500 + (t - t0) * 420 - i * 300

def sc_raid(t):
    D = A["gold"]; t0 = 29.0
    if t < 33.4:
        cx = 1000 + (t - t0) * 300; fr = D.render(cx)
        for i in range(3):
            cm = A["camel_s"]; x = raider_x(0, t, t0) + 200 + i * 120 - (cx - 1000) * 0.0 - (t - t0) * 300 + 300
            draw_camel_sprite(fr, cm, cm.walk(t * 6 + i), 1, x, HZ + 220 + i * 18, t, D.p)
        for i in range(3):
            hz = Horse("black" if i % 2 == 0 else "bay", 0.6); x = raider_x(i, t, t0) - (t - t0) * 300 - 100
            draw_horse_sprite(fr, hz, hz.gallop(t * 9 + i), 1, x, HZ + 260 + (i % 2) * 30, t, D.p, A["raider_s"], pose_ride(t * 9 + i), i % 2 == 0)
        dust_puffs(fr, [lambda ts, i=i: (raider_x(i, ts, t0) - (ts - t0) * 300 - 160, HZ + 260 + (i % 2) * 30) for i in range(3)], t, D.p, life=1.4, rate=0.06, max_r=70, alpha=0.45)
        D.foreground(fr, cx)
        return camera(fr, 1.0, 540, 1300, blur=2)
    fr = D.render(2600)        # kaki kuda dari dekat
    for i in range(2):
        hz = A["horses"][i]; x = (t - 33.4) * 330 - 150 - i * 480
        draw_horse_sprite(fr, hz, hz.gallop(t * 10 + i), 1, x, GR + 40, t, D.p, A["raider"], pose_ride(t * 10))
    dust_puffs(fr, [lambda ts, i=i: ((ts - 33.4) * 330 - 250 - i * 480, GR + 30) for i in range(2)], t, D.p, life=1.2, rate=0.05, max_r=150, alpha=0.6)
    return camera(fr, 1.7, 540, GR - 160, shake=0.6, t=t)

def sc_shout(t):
    D = A["dawn"]; fr = D.sky.copy()
    for f, L in D.layers[:3]: fr.alpha_composite(L.crop((int(200 + 900 * f), 0, int(200 + 900 * f) + W, H)))
    fr.alpha_composite(A["hill"])
    human(fr, "sal_m", pose_shout(ease((t - 39.2) / 0.8)), 1, 620, 1185 - 170, t, D, wind=1.3, shadow=False)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for c0 in (40.0, 42.4, 44.8):
        dt = t - c0
        if 0 < dt < 2.0:
            for j in range(3):
                r = 70 + (dt - j * 0.15) * 560
                if r > 70: d.arc((690 - r, 980 - r * 0.6, 690 + r, 980 + r * 0.6), -50, 50, fill=(255, 236, 200, int(170 * (1 - dt / 2.0))), width=5)
    fr.alpha_composite(L)
    motes(fr, t, D.p, 50, 7, 0.6)
    return camera(fr, 1.0 + 0.12 * ease((t - 38) / 10), 600, 1150)

def sal_x(t): return 2000 + (t - 48) * 480

def sc_chase(t):
    D = A["gold"]
    tt = t if t < 51.6 else (51.6 + (t - 51.6) * 0.3 if t < 53.2 else 52.08 + (t - 53.2))
    cx = sal_x(tt) - 100; fr = D.render(cx)
    sx = 380
    rock_x = sal_x(52.0) - cx + W / 2 - 160
    d = ImageDraw.Draw(fr); d.chord((rock_x - 110, GR - 70, rock_x + 110, GR + 36), 180, 360, fill=(96, 62, 40, 255))
    d.chord((rock_x - 86, GR - 66, rock_x + 24, GR + 4), 190, 300, fill=(180, 128, 80, 255))
    jump = max(0.0, math.sin(clamp((tt - 51.75) / 0.75) * math.pi)) * 160 if 51.75 < tt < 52.5 else 0
    P = pose_run(tt * 10.5, lean=16)
    if jump: P.update(thR=60, kbR=90, thL=-30, kbL=60)
    dust_puffs(fr, [lambda ts: (sx - 20, GR)], t, D.p, life=0.8, rate=0.12, max_r=36, alpha=0.35)
    human(fr, "sal", P, 1, sx, GR - 225 - jump, t, D, wind=1.6)
    for i in range(3):
        x = 760 + i * 110 + 30 * math.sin(t + i)
        draw_horse_sprite(fr, A["horse_s"], A["horse_s"].gallop(t * 9 + i), 1, x, HZ + 90 + i * 10, t, D.p, A["raider_s"], pose_ride(t * 9))
    D.foreground(fr, cx)
    slow = 51.6 <= t < 53.2
    return camera(fr, 1.0 + (0.22 if slow else 0.0), sx + 120, GR - 260, blur=0 if slow else 2)

def sc_archery(t):
    D = A["gold"]
    if t < 65.2:
        fr = D.render(7200); k = ease((t - 62.2) / 2.2)
        human(fr, "sal", pose_aim(k), 1, 400, GR - 230, t * 0.3, D, bow=k, wind=0.8)
        motes(fr, t, D.p, 60, 9, 0.8)
        return camera(fr, lerp(1.6, 2.1, ease((t - 62) / 3)), 560, GR - 470)
    if t < 68.0:
        p = (t - 65.2) / 2.8; cx = 7200 + p * 3000; fr = D.render(cx)
        ax = 620; ay = 1000 - math.sin(p * math.pi) * 200
        arrow(fr, ax - 60, ay + math.cos(p * math.pi) * 40, ax, ay)
        D.foreground(fr, cx)
        return camera(fr, 1.1, 540, 1100, blur=3)
    if t < 71.6:
        fr = D.render(10200); hz = A["horses"][1]; hit = 68.4
        rear = ease((t - hit) / 0.3) * (1 - ease((t - hit - 1.2) / 0.7))
        G = hz.gallop(t * 4) if t < hit else hz.gallop(0)
        if t >= hit: G["pitch"] = -22 * rear; G["FL"] = (60 * rear, 70 * rear); G["FR"] = (50 * rear, 80 * rear)
        hx = 640 + (t - 68) * 60
        if t >= hit: dust_puffs(fr, [lambda ts: (420, GR - 10) if ts >= hit else None], t, D.p, life=1.2, rate=0.04, max_r=130, alpha=0.6)
        draw_horse_sprite(fr, hz, G, 1, hx, GR - 40, t, D.p, A["raider"], pose_ride(0), True)
        if t < hit:
            p = (t - 68.0) / (hit - 68.0); arrow(fr, lerp(-100, 400, p) - 90, lerp(1200, GR - 40, p) - 40, lerp(-100, 400, p), lerp(1200, GR - 40, p))
        else: arrow(fr, 400 - 80, GR - 90, 400, GR - 40, trail=False)
        return camera(fr, 1.2, 560, 1420, shake=1.2 * (1 - ease((t - hit) / 0.6)) if t >= hit else 0, t=t)
    cx = 5000 + (t - 71.6) * 280; fr = D.render(cx); k = t - 71.6
    if k < 1.2: P = pose_aim(ease(k / 0.6)); bowv = ease(k / 0.6)
    else: P = pose_run(t * 10.5); bowv = None
    human(fr, "sal_m", P, 1, 260 + max(0, k - 1.2) * 120, GR - 330, t, D, wind=1.3, bow=bowv)
    if 1.2 < k < 2.4:
        p = (k - 1.2) / 1.2; arrow(fr, lerp(340, 900, p) - 70, lerp(1240, 1180, p) + 10, lerp(340, 900, p), lerp(1240, 1180, p), L=80)
    for i in range(3):
        x = 700 + (t - 71.6) * 160 + i * 110
        draw_horse_sprite(fr, A["horse_s"], A["horse_s"].gallop(t * 9 + i), 1, x, HZ + 160 + i * 14, t, D.p, A["raider_s"], pose_ride(t * 9 + i))
    D.foreground(fr, cx)
    return camera(fr, 1.0, 540, 1300)

def sc_tree(t):     # berlindung di balik pohon
    D = A["gold"]; fr = D.render(8200); d = ImageDraw.Draw(fr)
    acacia(d, 420, GR + 20, 5.0, D.p)
    turn = ease((t - 76.5) / 1.0); back = ease((t - 81.4) / 1.0)
    hx = lerp(1300, 820, turn) + lerp(0, 600, back)
    hz = A["horses"][0]; G = hz.gallop(t * 9)
    draw_horse_sprite(fr, hz, G, -1 if back < 0.5 else 1, hx, GR - 60, t, D.p, A["raider"], pose_ride(t * 9), True)
    peek = ease((t - 78.6) / 0.6) * (1 - ease((t - 82.6) / 0.6))
    sx = lerp(340, 470, peek)
    human(fr, "sal", pose_aim(peek) if peek > 0.2 else pose_stand(t), 1, sx, GR - 230, t, D, wind=0.6, bow=peek if peek > 0.2 else None)
    acacia(ImageDraw.Draw(fr), 420, GR + 20, 5.0, D.p)   # batang menutup sebagian badan
    if 80.2 < t < 81.2:
        p = (t - 80.2) / 1.0; arrow(fr, lerp(560, 1000, p) - 80, lerp(1300, 1350, p) - 6, lerp(560, 1000, p), lerp(1300, 1350, p))
    return camera(fr, 1.05, 600, 1350)

def pile(d, x, y, n, k=1.0):
    d.polygon([(x - 110, y), (x - 86, y - 30), (x + 96, y - 36), (x + 116, y)], fill=(120, 30, 28, 255))
    d.line((x - 150, y - 6, x + 170, y - 48), fill=(80, 56, 36, 255), width=7)
    d.polygon([(x + 170, y - 48), (x + 158, y - 60), (x + 194, y - 60)], fill=(200, 196, 186, 255))
    for i in range(n):
        sx = x - 36 + (i % 3) * 34; sy = y - 30 - (i // 3) * 26
        d.ellipse((sx - 22, sy - 16, sx + 22, sy + 14), fill=(150, 126, 100, 255))
        d.chord((sx - 20, sy - 15, sx + 12, sy + 4), 190, 300, fill=(214, 180, 140, 255))

def sc_stones(t):
    D = A["gold"]
    if t < 90.4:    # unta direbut kembali
        cx = 9000 + (t - 86) * 160; fr = D.render(cx)
        for i in range(3):
            cm = A["camel"]; x = 180 + i * 260 + (t - 86) * 40
            draw_camel_sprite(fr, cm, cm.walk(t * 2 + i), 1, x, GR - 80 + i * 30, t, D.p)
        D.foreground(fr, cx); return camera(fr, 1.0, 540, 1350)
    if t < 95.2:    # benda dibuang
        cx = 9800 + (t - 90.4) * 200; fr = D.render(cx)
        hz = A["horses"][2]; hx = 500 + (t - 90.4) * 220
        draw_horse_sprite(fr, hz, hz.gallop(t * 9), 1, hx, GR - 120, t, D.p, A["raider"], pose_ride(t * 9))
        d = ImageDraw.Draw(fr)
        for j, t0 in enumerate((91.0, 91.9, 92.8, 93.7)):
            if t > t0:
                p = clamp((t - t0) / 0.8); bx = 500 + (t0 - 90.4) * 220 - 120 - (t - t0) * 120; by = GR - 520 + p * p * 420
                if j % 2: d.line((bx - 100, by + 26, bx + 100, by - 26), fill=(80, 56, 36, 255), width=7)
                else: d.polygon([(bx - 60, by), (bx + 50, by - 24), (bx + 70, by + 24), (bx - 50, by + 36)], fill=(120, 30, 28, 255))
        D.foreground(fr, cx); return camera(fr, 1.0, 540, 1350)
    fr = D.render(10800); d = ImageDraw.Draw(fr)   # menumpuk batu
    for i, (x, y) in enumerate([(700, GR - 40), (860, GR - 150), (300, GR - 170)]):
        pile(d, x, y, 6 if i else int(clamp((t - 95.8) / 3.4) * 6))
    human(fr, "sal", pose_kneel(ease((t - 95.3) / 0.6), 0.5 + 0.5 * math.sin(t * 3)), 1, 520, GR - 230, t, D, wind=0.6)
    motes(fr, t, D.p, 60, 11, 0.7)
    return camera(fr, lerp(1.1, 1.3, ease((t - 95.2) / 4.4)), 600, GR - 250)

def sc_pass(t):     # celah gunung: batu digulingkan dari atas
    D = A["gold"]; fr = D.sky.copy()
    for f, L in D.layers[:3]: fr.alpha_composite(L.crop((int(200 + 3000 * f), 0, int(200 + 3000 * f) + W, H)))
    d = ImageDraw.Draw(fr); d.rectangle((0, 1450, W, H), fill=(120, 76, 48, 255))
    for i in range(3):   # perampok di dasar celah
        x = 760 - (t - 100) * 40 - i * 90
        flee = ease((t - 104.5) / 1.0)
        draw_horse_sprite(fr, A["horse_s"], A["horse_s"].gallop(t * (4 + 6 * flee) + i), -1, x - flee * (t - 104.5) * 260, 1640 + i * 10, t, D.p, A["raider_s"], pose_ride(t * 6))
    fr.alpha_composite(A["cliff"])
    human(fr, "sal_s", pose_throw(clamp(((t - 102.0) % 1.6) / 0.5)) if t > 102 else pose_stand(t), 1, 330, 1130 - 120, t, D, wind=1.2, shadow=False)
    d = ImageDraw.Draw(fr)
    for j, t0 in enumerate((102.3, 103.9, 105.5, 107.1, 108.7)):
        if t0 < t < t0 + 1.4:
            p = (t - t0) / 1.4; bx = lerp(380, 700 - j * 30, p); by = 1130 + p * p * 520
            r = 22 + j % 2 * 8; d.ellipse((bx - r, by - r, bx + r, by + r), fill=(150, 120, 90, 255))
        if t0 + 1.4 <= t < t0 + 2.4:
            dust_puffs(fr, [lambda ts, j=j, t0=t0: (700 - j * 30, 1650) if ts >= t0 + 1.4 else None], t, D.p, life=1.0, rate=0.05, max_r=90, alpha=0.5)
    return camera(fr, 1.0 + 0.06 * ease((t - 100) / 12), 540, 1300, shake=0.4 if any(t0 + 1.4 <= t < t0 + 1.7 for t0 in (102.3, 103.9, 105.5, 107.1, 108.7)) else 0, t=t)

def sc_riders(t):
    D = A["sunset"]; cx = 600 + (t - 112) * 50; fr = D.render(cx)
    for i in range(3):
        hz = A["mh"][i]; x = -300 + (t - 112.0) * 230 + i * -260; y = 1520 + i * 50
        draw_horse_sprite(fr, hz, hz.gallop(t * 8.5 + i), 1, x, y, t, D.p, A["mus"], pose_ride(t * 8.5 + i), rider_spear=True)
    dust_puffs(fr, [lambda ts, i=i: (-300 + (ts - 112.0) * 230 + i * -260 - 120, 1520 + i * 50) for i in range(3)], t, D.p, life=1.6, rate=0.07, max_r=90, alpha=0.45)
    for i in range(3):
        x = 900 + i * 90 + (t - 112) * 70
        draw_horse_sprite(fr, A["horse_s"], A["horse_s"].gallop(t * 9 + i), 1, x, HZ + 70 + i * 8, t, D.p, A["raider_s"], pose_ride(t * 9))
    motes(fr, t, D.p, 60, 13, 0.6)
    return camera(fr, 1.0 + 0.05 * ease((t - 112) / 12), 540, 1300)

def water_frame(t, D, figs):
    fr = D.sky.copy()
    for f, L in D.layers[:3]: fr.alpha_composite(L.crop((200, 0, 200 + W, H)))
    wy = 1360; d = ImageDraw.Draw(fr); d.rectangle((0, wy + 80, W, H), fill=(40, 22, 24, 255))
    figs(fr, wy)
    top = fr.crop((0, wy - 420, W, wy + 80)).transpose(Image.FLIP_TOP_BOTTOM)
    arr = np.array(top); rows = arr.shape[0]
    for r in range(rows): arr[r] = np.roll(arr[r], int(6 * math.sin(r * 0.25 + t * 3) * (r / rows)), axis=0)
    refl = Image.blend(Image.fromarray(arr).convert("RGB"), Image.new("RGB", (W, rows), (60, 30, 40)), 0.45).convert("RGBA")
    fr.paste(refl, (0, wy + 80))
    return fr

def sc_spring(t):   # mata air Dzi Qarad
    D = A["sunset"]
    def figs(fr, wy):
        flee = ease((t - 130.0) / 1.2)
        for i in range(3):
            x = 640 + i * 110 + flee * (t - 130) * 260
            draw_horse_sprite(fr, A["horse_s"], A["horse_s"].gallop(t * 9 + i) if flee > 0.1 else A["horse_s"].stand(t), 1, x, wy + 70 - i * 6, t, D.p, A["raider_s"], pose_ride(0))
        k = t - 124
        P = pose_run(t * 10.5) if k < 3.6 else (pose_aim(ease((k - 3.6) / 0.6)) if k < 6 else pose_stand(t))
        sx = lerp(-100, 260, ease(k / 3.6))
        draw_human_sprite(fr, A["sal_m"], P, 1, sx, wy + 70 - 165, t, D.p, wind=1.2, bow=ease((k - 3.6) / 0.6) if 3.6 <= k < 6 else None, shadow=False)
    fr = water_frame(t, D, figs)
    return camera(fr, 1.0 + 0.05 * ease((t - 124) / 12), 540, 1250)

def sc_hadith(t):
    D = A["sunset"]
    def figs(fr, wy):
        draw_human_sprite(fr, Human("salamah", 1.3), pose_stand(t), -1, 540, wy + 70 - 190, t, D.p, wind=0.5, bow=0.0, shadow=False)
    fr = water_frame(t, D, figs)
    return camera(fr, lerp(1.0, 1.1, ease((t - 136) / 16)), 540, 1250)

def sc_end(t):
    D = A["sunset"]; fr = D.render(900 + (t - 152) * 30)
    human(fr, "sal_m", pose_walk(t * 4.0), 1, 380 + (t - 152) * 30, GR - 330, t, D, wind=0.8)
    for i in range(3):
        cm = A["camel_s"]; draw_camel_sprite(fr, cm, cm.walk(t * 2 + i), 1, 640 + i * 120 + (t - 152) * 30, HZ + 120 + i * 6, t, D.p)
    k = fade(t, 159.4, 0.6)
    if k > 0: fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * k))))
    return camera(fr, 1.0, 540, 1300)

# ---------------- end card: Like, Comment, Follow, Subscribe ----------------
BTN = [("like", "Like", "Liked", 160.45, 161.6), ("comment", "Comment", "Comment", 160.7, 162.3), ("follow", "Follow", "Following", 160.95, 163.0), ("sub", "Subscribe", "Subscribed", 161.2, 163.7)]
def heart(d, cx, cy, s, fill):
    d.ellipse((cx - s, cy - s * 0.8, cx, cy + s * 0.2), fill=fill); d.ellipse((cx, cy - s * 0.8, cx + s, cy + s * 0.2), fill=fill)
    d.polygon([(cx - s * 0.97, cy - s * 0.15), (cx + s * 0.97, cy - s * 0.15), (cx, cy + s * 0.95)], fill=fill)
def endcard(t):
    fr = vgrad(H, [(0, (8, 8, 12)), (0.5, (18, 14, 16)), (1, (6, 6, 8))]); fr.alpha_composite(radial(W, H, 540, 900, 600, 700, (255, 200, 130), 1.6, 0.16))
    d = ImageDraw.Draw(fr); a0 = fade(t, 160.0, 0.5) * (1 - fade(t, TOTAL - 0.4, 0.4))
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((540, 430), "Jangan lewatkan", font=F(LORA_R, 54), fill=(244, 240, 230, 255), anchor="mm")
    d.text((540, 505), "kisah sahabat berikutnya", font=F(LORA_I, 56), fill=(236, 206, 140, 255), anchor="mm")
    d.text((540, 640), "@alurziyadahku", font=F(MONT, 64), fill=(245, 242, 235, 255), anchor="mm")
    d.line((440, 690, 640, 690), fill=(236, 206, 140, 170), width=2)
    for i, (kind, lab, lab_on, t_in, t_tap) in enumerate(BTN):
        p = ease((t - t_in) / 0.35)
        if p <= 0: continue
        on = t >= t_tap + 0.08; y = 840 + i * 165; sc = 0.85 + 0.15 * p
        if t_tap <= t < t_tap + 0.18: sc *= 0.94
        bw, bh = 600 * sc, 120 * sc; bx0, by0 = 540 - bw / 2, y - bh / 2
        fill, tc = (30, 30, 36, 255), (240, 238, 232, 255)
        if kind == "sub": fill = (60, 60, 64, 255) if on else (220, 32, 38, 255)
        if kind == "follow": fill, tc = ((40, 40, 46, 255), (240, 240, 240, 255)) if on else ((238, 236, 230, 255), (20, 20, 24, 255))
        btn = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(btn)
        bd.rounded_rectangle((bx0, by0, bx0 + bw, by0 + bh), radius=int(bh / 2), fill=fill, outline=(90, 88, 84, 255) if kind in ("like", "comment") else None, width=2)
        ix = bx0 + 90 * sc
        if kind == "like": heart(bd, ix, y - 2, 20, (235, 64, 82, 255) if on else tc)
        elif kind == "comment": bd.rounded_rectangle((ix - 22, y - 18, ix + 22, y + 12), radius=9, fill=tc); bd.polygon([(ix - 10, y + 10), (ix - 14, y + 24), (ix + 4, y + 10)], fill=tc)
        elif kind == "follow":
            if on: bd.line((ix - 16, y, ix - 4, y + 12, ix + 18, y - 12), fill=tc, width=7)
            else: bd.line((ix - 18, y, ix + 18, y), fill=tc, width=7); bd.line((ix, y - 18, ix, y + 18), fill=tc, width=7)
        else: bd.chord((ix - 18, y - 20, ix + 18, y + 18), 180, 360, fill=tc); bd.rectangle((ix - 18, y - 2, ix + 18, y + 12), fill=tc); bd.ellipse((ix - 5, y + 12, ix + 5, y + 22), fill=tc)
        bd.text((540 + 30 * sc, y), lab_on if on else lab, font=F(MONT, 40), fill=tc, anchor="mm")
        L.alpha_composite(alpha_mul(btn, p))
        if t_tap - 0.35 <= t < t_tap + 0.6:
            tx, ty = bx0 + bw - 52, y + 8; ap = fade(t, t_tap - 0.35, 0.2) * (1 - fade(t, t_tap + 0.3, 0.3)); dd = ImageDraw.Draw(L)
            dd.ellipse((tx - 26, ty - 26, tx + 26, ty + 26), fill=(255, 255, 255, int(150 * ap)))
            if t >= t_tap:
                r = 30 + (t - t_tap) * 220; dd.ellipse((tx - r, ty - r, tx + r, ty + r), outline=(255, 255, 255, int(200 * (1 - (t - t_tap) / 0.6))), width=4)
    fr.alpha_composite(alpha_mul(L, a0))
    return fr

SCENES = [(0, 5.0, sc_hook), (5.0, 11.2, sc_title), (11.0, 20.2, sc_walk), (20.0, 29.2, sc_servant), (29.0, 38.2, sc_raid),
          (38.0, 48.0, sc_shout), (48.0, 62.0, sc_chase), (62.0, 76.0, sc_archery), (76.0, 86.0, sc_tree), (86.0, 100.0, sc_stones),
          (100.0, 112.2, sc_pass), (112.0, 124.2, sc_riders), (124.0, 136.2, sc_spring), (136.0, 152.2, sc_hadith), (152.0, 160.0, sc_end),
          (160.0, TOTAL + 0.1, endcard)]
HARD = {5.0, 29.0, 48.0, 62.0, 76.0, 86.0, 100.0, 160.0}
CUTS = [1.6, 3.2, 5.0, 33.4, 48.0, 62.0, 65.2, 68.0, 71.6, 76.0, 86.0, 90.4, 95.2, 100.0]

def compose(t):
    act = [(a, b, f) for (a, b, f) in SCENES if a <= t < b]
    if len(act) == 1 or act[1][0] in HARD: return act[-1][2](t)
    (a1, b1, f1), (a2, b2, f2) = act[0], act[1]
    return Image.blend(f1(t).convert("RGB"), f2(t).convert("RGB"), ease((t - a2) / (b1 - a2))).convert("RGBA")

def render(fi):
    t = fi / FPS
    fr = compose(t)
    if t < 160: fr = A["post"].apply(fr, fi)
    for c in CUTS:
        if c <= t < c + 0.06: fr.alpha_composite(Image.new("RGBA", (W, H), (255, 250, 240, 50)))
    T = A["T"]
    if t < 5.0:   # hook
        a = fade(t, 0.2, 0.3) * (1 - fade(t, 4.6, 0.4))
        sc = 1 + 0.06 * math.exp(-max(0, t - 0.2) * 4)
        h1 = T["h1"] if sc < 1.003 else T["h1"].resize((int(W * sc), int(T["h1"].height * sc)))
        fr.alpha_composite(alpha_mul(h1, a), (int((W - h1.width) / 2), 520))
        place(fr, T["h2"], 690, a * fade(t, 0.9, 0.4))
    if 5.0 <= t < 11.0:
        a = fade(t, 5.4, 0.8) * (1 - fade(t, 10.4, 0.6)); fr.alpha_composite(alpha_mul(A["tshade"], a))
        place(fr, T["kicker"], 300, a); place(fr, T["t_ar"], 370, a); place(fr, T["t_lat"], 540, a)
        place(fr, T["t_ra"], 660, a * fade(t, 6.0, 0.8)); place(fr, T["t_sub"], 760, a * fade(t, 6.6, 0.8))
    for (t0, t1, key, y) in SUBS:
        if t0 <= t < t1: place(fr, T[key], y, fade(t, t0, 0.35) * (1 - fade(t, t1 - 0.35, 0.35)), (1 - fade(t, t0, 0.35)) * 10)
    if 39.6 <= t < 47.6:
        a = fade(t, 39.8, 0.5) * (1 - fade(t, 47.2, 0.4)); place(fr, T["a4ar"], 430, a); place(fr, T["a4b"], 640, a * fade(t, 41.0, 0.5))
    if 54.0 <= t < 61.6: place(fr, T["a5ar"], 330, fade(t, 54.0, 0.4) * (1 - fade(t, 61.2, 0.4)))
    if 136.4 <= t < 151.8:
        a = 1 - fade(t, 151.2, 0.6)
        place(fr, T["a12"], 150, a * fade(t, 136.4, 0.6)); place(fr, T["a12ar"], 330, a * fade(t, 137.6, 0.8)); place(fr, T["a12ar2"], 440, a * fade(t, 138.4, 0.8))
        place(fr, T["a12b"], 570, a * fade(t, 140.0, 0.8) * (1 - fade(t, 145.4, 0.5))); place(fr, T["a12c"], 570, a * fade(t, 146.0, 0.7)); place(fr, T["src"], 800, a * fade(t, 141.5, 0.8))
    if 5.0 <= t < 159.5: fr.alpha_composite(T["wm"], (0, 70))
    g = fade(t, 0, 0.3)
    if g < 0.999: fr = Image.eval(fr.convert("RGB"), lambda v: int(v * g)).convert("RGBA")
    return fr

def make_audio(path):
    au = Audio(TOTAL)
    au.wind([(0, 0.6), (5, 0.4), (11, 0.3), (20, 0.4), (29, 0.7), (48, 0.6), (100, 0.6), (112, 0.5), (124, 0.4), (152, 0.3), (160, 0), (TOTAL, 0)], 0.13)
    au.gallop(0, 1.6, 2.6, 0.25); au.boom(0.05, 0.35); au.arrow(2.9, 0.3); au.boom(3.2, 0.3)
    for t0 in np.arange(3.2, 5.0, 0.3): au.step(t0, 0.12)
    au.pad([146.8, 220.0, 293.7], [(0, 0), (5, 0), (6, 0.7), (11, 0.5), (20, 0.3), (29, 0), (136, 0), (138, 0.8), (159, 0.6), (160, 0), (TOTAL, 0)], 0.05)
    for t0 in np.random.default_rng(2).uniform(11, 20, 12):
        lt = au.seg(0.16); f = 2800 + 1500 * np.sin(np.pi * lt / 0.16); au.add(np.sin(2 * np.pi * np.cumsum(f) / au.sr) * np.sin(np.pi * lt / 0.16), t0, 0.02)
    for t0 in np.arange(11.2, 20.0, 0.48): au.step(t0, 0.08)
    for t0 in np.arange(20.0, 22.6, 0.3): au.step(t0, 0.12)
    au.boom(29.0, 0.3); au.gallop(29.0, 38.0, 2.3, 0.22); au.whoosh(33.2, 0.5, 0.25)
    for c in (40.0, 42.4, 44.8): au.boom(c, 0.22, 60)
    for t0 in np.arange(48.0, 62.0, 0.53): au.drum(t0, 0.22 if int((t0 - 48) / 0.53) % 2 == 0 else 0.14)
    for t0 in list(np.arange(48.0, 51.6, 0.3)) + list(np.arange(53.2, 62.0, 0.3)): au.step(t0, 0.12)
    au.whoosh(51.5, 1.8, 0.18); au.boom(53.1, 0.2)
    au.arrow(65.2, 0.35); au.whoosh(65.3, 2.4, 0.12); au.thunk(68.4, 0.4); au.boom(68.4, 0.25); au.arrow(72.8, 0.3)
    au.gallop(68.0, 76.0, 2.2, 0.14); au.gallop(76.0, 82.4, 2.3, 0.18); au.arrow(80.2, 0.32)
    au.gallop(90.4, 95.2, 2.3, 0.15)
    for t0 in (91.0, 91.9, 92.8, 93.7): au.whoosh(t0, 0.5, 0.1); au.thunk(t0 + 0.75, 0.12)
    for t0 in np.arange(95.8, 99.6, 0.55): au.stones(t0, 0.12)
    for t0 in (102.3, 103.9, 105.5, 107.1, 108.7): au.whoosh(t0, 1.3, 0.1); au.boom(t0 + 1.4, 0.22, 70); au.stones(t0 + 1.4, 0.15)
    au.gallop(112.0, 124.0, 2.3, 0.18); au.boom(112.0, 0.25)
    for t0 in np.arange(112.0, 124.0, 1.06): au.drum(t0, 0.2, 60)
    for t0 in np.arange(124.0, 127.6, 0.3): au.step(t0, 0.12)
    au.arrow(128.2, 0.28); au.gallop(130.0, 134.0, 2.4, 0.14)
    au.boom(136.0, 0.2); au.boom(152.0, 0.15)
    for (_, _, _, t_in, t_tap) in BTN:
        lt = au.seg(0.12)
        au.add(np.sin(2 * np.pi * (500 + 400 * np.exp(-lt * 40)) * lt) * np.exp(-lt / 0.03), t_in, 0.12)
        au.add((np.sin(2 * np.pi * 1800 * lt) + 0.5 * np.sin(2 * np.pi * 3400 * lt)) * np.exp(-lt / 0.012), t_tap, 0.35)
    au.save(path)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1] == "still":
        build()
        for tt in map(float, sys.argv[2:]): render(int(tt * FPS)).convert("RGB").save(os.path.join(OUT, f"still_{tt:06.1f}.png"))
    else:
        make_audio(os.path.join(OUT, "audio.wav"))
        render_video(render, build, TOTAL, os.path.join(OUT, "salamah_short.mp4"), os.path.join(OUT, "audio.wav"), crf=23, maxrate="6500k")
        print("done")
