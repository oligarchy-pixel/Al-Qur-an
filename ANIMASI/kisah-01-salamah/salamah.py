"""Kisah Para Sahabat #01 - Salamah bin al-Akwa' radhiyallahu 'anhu: Pelari dari Dzi Qarad.
Sumber kisah: Sahih Muslim nomor 1807. Karakter tanpa wajah; Rasulullah shalallahu alaihi wasallam tidak digambarkan."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
from anim2d import *

TOTAL = 76.0
OUT = os.environ.get("ANIM_OUT", "/tmp/claude-0/s/168649344305/scratchpad/anim/out01")
GROUND = 900
A = {}

def build():
    if A: return
    A["dawn"] = Desert("dawn", width=2500, horizon=600, sun_x=1450, sun_y=560, seed=11)
    A["gold"] = Desert("golden", width=9000, horizon=620, sun_x=500, sun_y=470, seed=4)
    A["sunset"] = Desert("sunset", width=2500, horizon=600, sun_x=960, sun_y=560, seed=8, trees=False)
    A["sal"] = Human("salamah", 1.0); A["sal_s"] = Human("salamah", 0.55)
    A["raider"] = Human("raider", 0.85); A["mus"] = Human("muslim", 0.85)
    A["horses"] = [Horse(c, 0.85) for c in ("black", "bay", "black", "dun")]
    A["mh"] = [Horse(c, 0.8) for c in ("grey", "bay", "dun")]
    A["camel"] = Camel(0.75); A["camel_s"] = Camel(0.45)
    A["post"] = Post()
    # bukit untuk adegan seruan
    hill = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(hill)
    yv = ridge(256, 0.45, 21); xs = np.linspace(-50, W + 50, 256)
    d.polygon([(-50, H)] + [(x, 760 - 260 * math.exp(-((x - 1380) / 520) ** 2) - 30 * y) for x, y in zip(xs, yv)] + [(W + 50, H)], fill=(52, 30, 26, 255))
    A["hill"] = hill
    A["T"] = texts()
    A["tshade"] = radial(W, H, 960, 470, 900, 330, (20, 12, 10), 1.2, 0.6)

def texts():
    T = {}
    T["kicker"] = spaced_text("KISAH PARA SAHABAT", 26, (236, 206, 140), 10)
    T["t_ar"] = arabic("سَلَمَةُ بْنُ الْأَكْوَعِ", 96)
    T["t_lat"] = subtitle("Salamah bin al-Akwa'", 82, (250, 244, 232))
    T["t_ra"] = subtitle("radhiyallahu 'anhu", 44, (236, 206, 140), italic=True)
    T["t_sub"] = spaced_text("PELARI DARI DZI QARAD", 24, (230, 224, 210), 8)
    T["s1"] = subtitle("Pagi itu, unta-unta milik Rasulullah shalallahu alaihi wasallam sedang digembalakan.")
    T["s2"] = subtitle("Tiba-tiba sekelompok perampok menyerbu dan menggiring unta-unta itu pergi.")
    T["s3a"] = subtitle("Salamah naik ke atas bukit dan berseru tiga kali ke arah Madinah:")
    T["s3ar"] = arabic("يَا صَبَاحَاهْ", 120)
    T["s3b"] = subtitle("\u201cYa Sabahah!\u201d \u2014 seruan tanda bahaya", 42, (236, 206, 140), italic=True)
    T["s4"] = subtitle("Lalu ia mengejar mereka seorang diri, berlari sambil memanah.")
    T["s5ar"] = arabic("أَنَا ابْنُ الْأَكْوَعِ، وَالْيَوْمُ يَوْمُ الرُّضَّعِ", 72)
    T["s5"] = subtitle("\u201cAkulah putra al-Akwa'! Hari ini hari binasanya orang-orang tercela.\u201d", 44, (236, 206, 140), italic=True)
    T["s6"] = subtitle("Panah demi panah membuat para perampok kewalahan.")
    T["s7a"] = subtitle("Satu per satu, unta-unta itu berhasil ia rebut kembali.")
    T["s7b"] = subtitle("Agar lari lebih ringan, mereka membuang lebih dari tiga puluh mantel dan tiga puluh tombak.")
    T["s7c"] = subtitle("Salamah menandai semuanya dengan tumpukan batu.")
    T["s8"] = subtitle("Kemudian pasukan berkuda kaum muslimin pun tiba.")
    T["s9a"] = subtitle("Rasulullah shalallahu alaihi wasallam bersabda:", 44)
    T["s9ar"] = arabic("خَيْرُ فُرْسَانِنَا الْيَوْمَ أَبُو قَتَادَةَ، وَخَيْرُ رَجَّالَتِنَا سَلَمَةُ", 66)
    T["s9b"] = subtitle("\u201cPasukan berkuda terbaik kita hari ini adalah Abu Qatadah, dan pejalan kaki terbaik kita adalah Salamah.\u201d", 44, (236, 206, 140), italic=True)
    T["src"] = spaced_text("SAHIH MUSLIM NOMOR 1807", 22, (220, 200, 150), 6)
    T["wm"] = spaced_text("@ALURZIYADAHKU", 20, (240, 236, 226), 6)
    T["end1"] = spaced_text("KISAH PARA SAHABAT  ·  @ALURZIYADAHKU", 26, (236, 206, 140), 8)
    return T

# subtitle: (mulai, selesai, kunci, y)
SUBS = [(7.6, 12.7, "s1", 940), (13.4, 18.8, "s2", 940), (19.6, 25.6, "s3a", 940), (26.4, 30.8, "s4", 940),
        (31.4, 35.8, "s5", 960), (43.4, 45.8, "s6", 940), (46.4, 49.2, "s7a", 940), (49.4, 52.4, "s7b", 920),
        (52.6, 54.8, "s7c", 940), (55.4, 62.6, "s8", 940)]

def P_(name): return A[name].p

# ------------------------------------------------------------ adegan
def sc_title(t):
    D = A["dawn"]; cx = 300 + t * 60
    fr = D.render(cx)
    for i, (x0, dz) in enumerate([(1500, 0.0), (1700, 0.1), (1300, 0.2)]):
        cm = A["camel_s"]; draw_camel_sprite(fr, cm, cm.walk(t * 1.5 + i), -1, x0 - cx * 0.7, 690 + i * 6, t, D.p)
    motes(fr, t, D.p, 60, 4, 0.5)
    return camera(fr, 1.0 + 0.04 * t / 7, 960, 600)

def sc_graze(t):
    D = A["dawn"]; cx = 900
    fr = D.render(cx)
    for i, (x, y, s, ph) in enumerate([(700, 830, 1.0, 0.3), (1050, 860, 1.05, 1.7), (1400, 800, 0.9, 2.9), (1700, 790, 0.82, 0.9)]):
        cm = Camel(0.75 * s); g = cm.walk(t * 0.6 + ph); g["FL"] = (g["FL"][0] * 0.2, 5); g["FR"] = (g["FR"][0] * 0.2, 5)
        draw_camel_sprite(fr, cm, g, -1 if i % 2 else 1, x + 10 * math.sin(t * 0.3 + i), y, t, D.p)
    D.foreground(fr, cx)
    motes(fr, t, D.p, 60, 5, 0.6)
    return camera(fr, 1.0 + 0.06 * ease((t - 7) / 6), 1000, 720)

def raider_x(i, t):  # posisi perampok di dunia (bergerak ke kanan)
    return 600 + (t - 13.0) * 520 + i * -260 + (i % 2) * 90

def sc_raid(t):
    D = A["gold"]
    if t < 16.0:   # lebar: perampok menyerbu, kamera ikut
        cx = 1200 + (t - 13) * 380
        fr = D.render(cx)
        emit = []
        for i in range(4):
            def pos(ts, i=i):
                return (raider_x(i, ts) - (1200 + (ts - 13) * 380) + W / 2 + 60, GROUND - (i % 2) * 40)
            emit.append(pos)
        dust_puffs(fr, emit, t, D.p, life=1.4, rate=0.06, max_r=80, alpha=0.45)
        for i in range(3):   # unta digiring di depan
            x = raider_x(0, t) + 420 + i * 200 - cx + W / 2; cm = A["camel"]
            draw_camel_sprite(fr, cm, cm.walk(t * 6 + i), 1, x, GROUND - 60 + i * 20, t, D.p)
        for i in range(4):
            hz = A["horses"][i]; x = raider_x(i, t) - cx + W / 2
            draw_horse_sprite(fr, hz, hz.gallop(t * 9 + i), 1, x, GROUND - (i % 2) * 40, t, D.p, A["raider"], pose_ride(t * 9 + i), rider_spear=(i % 2 == 0))
        D.foreground(fr, cx)
        return camera(fr, 1.0, blur=2)
    # rendah & dekat: kaki kuda melintas, debu menghantam lensa
    cx = 2400
    fr = D.render(cx)
    for i in range(2):
        hz = A["horses"][i]; x = (t - 16.0) * 600 - 150 - i * 520
        draw_horse_sprite(fr, hz, hz.gallop(t * 10 + i), 1, x, GROUND + 60, t, D.p, A["raider"], pose_ride(t * 10))
    dust_puffs(fr, [lambda ts: ((ts - 16.0) * 600 - 250, GROUND + 50), lambda ts: ((ts - 16.0) * 600 - 770, GROUND + 50)], t, D.p, life=1.2, rate=0.05, max_r=140, alpha=0.6)
    return camera(fr, 1.9, 900, 860, shake=0.6, t=t)

def sc_shout(t):
    D = A["dawn"]; fr = D.sky.copy()
    for f, L in D.layers[:3]: fr.alpha_composite(L.crop((int(200 + 900 * f), 0, int(200 + 900 * f) + W, H)))
    fr.alpha_composite(A["hill"])
    k = ease((t - 20.6) / 0.8)
    P = pose_shout(k)
    draw_human_sprite(fr, A["sal"], P, 1, 1380, 500 - 0, t, D.p, wind=1.3, shadow=False)
    # gelombang suara seruan (tiga kali)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for c0 in (21.0, 22.6, 24.2):
        dt = t - c0
        if 0 < dt < 1.8:
            for j in range(3):
                r = 60 + (dt - j * 0.15) * 520
                if r > 60: d.arc((1440 - r, 380 - r * 0.6, 1440 + r, 380 + r * 0.6), -40, 40, fill=(255, 236, 200, int(170 * (1 - dt / 1.8))), width=4)
    fr.alpha_composite(L)
    motes(fr, t, D.p, 50, 7, 0.6)
    return camera(fr, 1.0 + 0.12 * ease((t - 19) / 6.5), 1000, 560)

def sal_world_x(t):  # Salamah berlari ke kanan
    return 1500 + (t - 26) * 480

def sc_chase(t):
    D = A["gold"]
    # speed-ramp: lompatan di atas batu diperlambat
    tt = t if t < 29.6 else (29.6 + (t - 29.6) * 0.3 if t < 31.0 else 30.02 + (t - 31.0))
    cx = sal_world_x(tt) - 260
    fr = D.render(cx)
    sx = sal_world_x(tt) - cx + W / 2 - 200
    # batu yang dilompati
    rock_x = sal_world_x(30.2) - cx + W / 2 - 200
    d = ImageDraw.Draw(fr); d.chord((rock_x - 90, GROUND - 60, rock_x + 90, GROUND + 30), 180, 360, fill=(96, 62, 40, 255))
    d.chord((rock_x - 70, GROUND - 56, rock_x + 20, GROUND + 4), 190, 300, fill=(180, 128, 80, 255))
    ph = tt * 10.5
    jump = max(0.0, math.sin(clamp((tt - 29.8) / 0.75) * math.pi)) * 120 if 29.8 < tt < 30.55 else 0
    P = pose_run(ph, lean=16)
    if jump: P.update(thR=60, kbR=90, thL=-30, kbL=60)
    hip_y = GROUND - 150 - jump
    dust_puffs(fr, [lambda ts: (sal_world_x(ts) - (sal_world_x(ts) - 260) + W / 2 - 200 - 20, GROUND)], t, D.p, life=0.8, rate=0.12, max_r=30, alpha=0.35)
    draw_human_sprite(fr, A["sal"], P, 1, sx, hip_y, t, D.p, wind=1.5)
    # perampok di kejauhan
    for i in range(3):
        hz = Horse("black", 0.4); x = W - 380 + i * 120 + 40 * math.sin(t + i)
        draw_horse_sprite(fr, hz, hz.gallop(t * 9 + i), 1, x, 700 + i * 8, t, D.p, A["raider"].__class__("raider", 0.4), pose_ride(t * 9))
    D.foreground(fr, cx)
    slow = 29.6 <= t < 31.0
    return camera(fr, 1.0 + (0.18 if slow else 0.0), sx + 200, hip_y, blur=0 if slow else 2)

def arrow_draw(fr, x0, y0, x1, y1, col=(230, 220, 200), trail=True):
    d = ImageDraw.Draw(fr); ang = math.atan2(y1 - y0, x1 - x0); L = 90
    hx, hy = x1, y1; tx, ty = x1 - math.cos(ang) * L, y1 - math.sin(ang) * L
    if trail:
        tl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(tl).line((tx - math.cos(ang) * 260, ty - math.sin(ang) * 260, tx, ty), fill=(255, 240, 210, 120), width=6)
        fr.alpha_composite(tl.filter(ImageFilter.GaussianBlur(4)))
    d.line((tx, ty, hx, hy), fill=(110, 76, 46, 255), width=5)
    d.polygon([(hx, hy), (hx - math.cos(ang - 0.4) * 22, hy - math.sin(ang - 0.4) * 22), (hx - math.cos(ang + 0.4) * 22, hy - math.sin(ang + 0.4) * 22)], fill=(200, 196, 186, 255))
    d.polygon([(tx, ty), (tx - math.cos(ang - 0.6) * 18, ty - math.sin(ang - 0.6) * 18), (tx + math.cos(ang) * 14, ty + math.sin(ang) * 14)], fill=(176, 40, 34, 255))

def sc_archery(t):
    D = A["gold"]
    if t < 39.0:   # bidikan (gerak lambat), kamera dekat
        cx = 5200; fr = D.render(cx)
        draw_human_sprite(fr, A["sal"], pose_aim(ease((t - 36.2) / 2.0)), 1, 760, GROUND - 150, t * 0.3, D.p, wind=0.8, bow=ease((t - 36.2) / 2.0))
        motes(fr, t, D.p, 60, 9, 0.8)
        return camera(fr, lerp(1.9, 2.4, ease((t - 36) / 3)), 860, GROUND - 260)
    if t < 41.2:   # panah melesat: kamera mengikuti
        p = (t - 39.0) / 2.2
        cx = 5200 + p * 2600; fr = D.render(cx)
        ax = W / 2 + 120; ay = 520 - math.sin(p * math.pi) * 160
        arrow_draw(fr, ax - 60, ay + math.cos(p * math.pi) * 40, ax, ay)
        D.foreground(fr, cx)
        return camera(fr, 1.15, W / 2, 560, blur=3)
    if t < 43.3:   # panah menancap di tanah dekat kaki kuda, kuda terkejut
        cx = 8000; fr = D.render(cx)
        hz = A["horses"][1]; hit = 41.45
        rear = ease((t - hit) / 0.3) * (1 - ease((t - hit - 0.9) / 0.6))
        G = hz.gallop(t * 4) if t < hit else hz.gallop(0)
        if t >= hit: G["pitch"] = -22 * rear; G["FL"] = (60 * rear, 70 * rear); G["FR"] = (50 * rear, 80 * rear)
        hx = 1100 + (t - 41.2) * 120
        if t >= hit:
            dust_puffs(fr, [lambda ts: (980, GROUND + 10) if ts >= hit else None], t, D.p, life=1.2, rate=0.04, max_r=110, alpha=0.6)
        draw_horse_sprite(fr, hz, G, 1, hx, GROUND, t, D.p, A["raider"], pose_ride(0), True)
        if t < hit:
            p = (t - 41.2) / (hit - 41.2); arrow_draw(fr, lerp(300, 950, p) - 80, lerp(560, GROUND - 10, p) - 30, lerp(300, 950, p), lerp(560, GROUND - 10, p))
        else:
            arrow_draw(fr, 950 - 70, GROUND - 50, 950, GROUND - 10, trail=False)
        return camera(fr, 1.35, 1060, 760, shake=1.2 * (1 - ease((t - hit) / 0.6)) if t >= hit else 0, t=t)
    # lebar: berlari lagi & memanah, perampok menjauh
    cx = 3000 + (t - 43.3) * 300; fr = D.render(cx)
    k = (t - 43.3)
    if k < 1.1: P = pose_aim(ease(k / 0.6)); bowv = ease(k / 0.6)
    else: P = pose_run(t * 10.5); bowv = None
    draw_human_sprite(fr, A["sal"], P, 1, 520 + max(0, k - 1.1) * 200, GROUND - 120, t, D.p, wind=1.3, bow=bowv if bowv is not None else None)
    if 1.1 < k < 2.3:
        p = (k - 1.1) / 1.2; arrow_draw(fr, lerp(620, 1500, p) - 70, lerp(640, 600, p) + 10, lerp(620, 1500, p), lerp(640, 600, p))
    for i in range(3):
        hz = A["horses"][i]; x = 1400 + (t - 43.3) * 260 + i * 160
        draw_horse_sprite(fr, hz, hz.gallop(t * 9 + i), 1, x, GROUND - 120 + i * 18, t, D.p, A["raider"], pose_ride(t * 9 + i))
    dust_puffs(fr, [lambda ts, i=i: (1400 + (ts - 43.3) * 260 + i * 160 - 90, GROUND - 120 + i * 18) for i in range(3)], t, D.p, life=1.2, rate=0.07, max_r=70, alpha=0.4)
    D.foreground(fr, cx)
    return camera(fr, 1.05, 960, 700)

def pile(d, x, y, n_stone, k=1.0):
    d.polygon([(x - 90, y), (x - 70, y - 26), (x + 80, y - 30), (x + 96, y)], fill=(120, 30, 28, 255))   # mantel
    d.line((x - 120, y - 6, x + 140, y - 40), fill=(80, 56, 36, 255), width=6)                       # tombak
    d.polygon([(x + 140, y - 40), (x + 130, y - 50), (x + 160, y - 50)], fill=(200, 196, 186, 255))
    for i in range(n_stone):
        sx = x - 30 + (i % 3) * 28; sy = y - 26 - (i // 3) * 22
        d.ellipse((sx - 18, sy - 14, sx + 18, sy + 12), fill=(150, 126, 100, 255))
        d.chord((sx - 16, sy - 13, sx + 10, sy + 4), 190, 300, fill=(214, 180, 140, 255))

def sc_stones(t):
    D = A["gold"]
    if t < 49.4:   # unta direbut kembali + perampok melempar mantel & tombak
        cx = 6500 + (t - 46.0) * 200; fr = D.render(cx)
        for i in range(3):
            cm = A["camel"]; x = 500 + i * 190 + (t - 46) * 60
            draw_camel_sprite(fr, cm, cm.walk(t * 2 + i), 1, x, GROUND - 40 + i * 14, t, D.p)
        hz = A["horses"][2]; hx = 1350 + (t - 46) * 320
        draw_horse_sprite(fr, hz, hz.gallop(t * 9), 1, hx, GROUND - 60, t, D.p, A["raider"], pose_ride(t * 9))
        d = ImageDraw.Draw(fr)
        for j, t0 in enumerate((47.0, 47.7, 48.4)):   # benda dilempar
            if t > t0:
                p = clamp((t - t0) / 0.8); bx = hx - 160 + (t0 - 46) * 320 - (t - t0) * 140; by = GROUND - 330 + p * p * 300
                if j % 2: d.line((bx - 80, by + 20, bx + 80, by - 20), fill=(80, 56, 36, 255), width=6)
                else: d.polygon([(bx - 50, by), (bx + 40, by - 20), (bx + 60, by + 20), (bx - 40, by + 30)], fill=(120, 30, 28, 255))
        D.foreground(fr, cx)
        return camera(fr, 1.0)
    # Salamah berlutut menumpuk batu sebagai penanda
    cx = 7600; fr = D.render(cx); d = ImageDraw.Draw(fr)
    for i, (x, y) in enumerate([(1350, GROUND - 40), (1700, GROUND - 90), (1050, GROUND - 120)]):
        pile(d, x, y, 6 if i else int(clamp((t - 50.2) / 2.8) * 6))
    kneel = ease((t - 49.6) / 0.6)
    draw_human_sprite(fr, A["sal"], pose_kneel(kneel, 0.5 + 0.5 * math.sin(t * 3)), 1, 1180, GROUND - 150, t, D.p, wind=0.6)
    motes(fr, t, D.p, 60, 11, 0.7)
    return camera(fr, lerp(1.25, 1.45, ease((t - 49.4) / 5.6)), 1250, GROUND - 160)

def sc_riders(t):
    D = A["sunset"]; cx = 700 + (t - 55) * 50; fr = D.render(cx)
    for i in range(3):
        hz = A["mh"][i]; x = -300 + (t - 55.0) * 330 + i * -230; y = 720 + i * 30
        draw_horse_sprite(fr, hz, hz.gallop(t * 8.5 + i), 1, x, y, t, D.p, A["mus"], pose_ride(t * 8.5 + i), rider_spear=True)
    dust_puffs(fr, [lambda ts, i=i: (-300 + (ts - 55.0) * 330 + i * -230 - 100, 720 + i * 30) for i in range(3)], t, D.p, life=1.6, rate=0.07, max_r=80, alpha=0.4)
    for i in range(3):   # unta kembali, berjalan tenang
        cm = A["camel_s"]; draw_camel_sprite(fr, cm, cm.walk(t * 1.8 + i), 1, 1300 + i * 140 + (t - 55) * 25, 650 + i * 4, t, D.p)
    motes(fr, t, D.p, 60, 13, 0.6)
    return camera(fr, 1.0 + 0.05 * ease((t - 55) / 8), 960, 680)

def sc_water(t):
    D = A["sunset"]; fr = D.sky.copy()
    for f, L in D.layers[:3]: fr.alpha_composite(L.crop((200, 0, 200 + W, H)))
    d = ImageDraw.Draw(fr); wy = 700
    d.rectangle((0, wy + 60, W, H), fill=(40, 22, 24, 255))
    draw_human_sprite(fr, Human("salamah", 1.15), pose_stand(t), -1, 1460, wy - 105, t, D.p, wind=0.5, bow=0.0, shadow=False)
    # pantulan air
    top = fr.crop((0, wy - 340, W, wy + 60)).transpose(Image.FLIP_TOP_BOTTOM)
    arr = np.array(top); rows = arr.shape[0]
    for r in range(rows):
        shift = int(6 * math.sin(r * 0.25 + t * 3) * (r / rows))
        arr[r] = np.roll(arr[r], shift, axis=0)
    refl = Image.fromarray(arr); refl = Image.blend(refl.convert("RGB"), Image.new("RGB", refl.size, (60, 30, 40)), 0.45).convert("RGBA")
    fr.paste(refl, (0, wy + 60))
    d = ImageDraw.Draw(fr)
    for i in range(30):
        y = wy + 70 + i * 10; d.line((200 + 30 * math.sin(i + t), y, 1720 - 30 * math.sin(i * 1.3 + t), y), fill=(255, 190, 140, 18), width=1)
    k = fade(t, 74.5, 1.5)
    fr = camera(fr, lerp(1.0, 1.12, ease((t - 63) / 13)), 900, 640)
    if k > 0: fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * k))))
    return fr

SCENES = [(0, 7.2, sc_title), (7.0, 13.2, sc_graze), (13.0, 19.2, sc_raid), (19.0, 26.2, sc_shout), (26.0, 36.0, sc_chase),
          (36.0, 46.0, sc_archery), (46.0, 55.2, sc_stones), (55.0, 63.2, sc_riders), (63.0, TOTAL, sc_water)]
HARD = {13.0, 26.0, 36.0, 46.0}

def compose(t):
    act = [(a, b, f) for (a, b, f) in SCENES if a <= t < b]
    if len(act) == 1 or act[1][0] in HARD: return act[-1][2](t)
    (a1, b1, f1), (a2, b2, f2) = act[0], act[1]
    return Image.blend(f1(t).convert("RGB"), f2(t).convert("RGB"), ease((t - a2) / (b1 - a2))).convert("RGBA")

def render(fi):
    t = fi / FPS
    fr = compose(t)
    fr = A["post"].apply(fr, fi)
    T = A["T"]
    if t < 7.0:   # kartu judul
        a = fade(t, 1.0, 1.0) * (1 - fade(t, 6.2, 0.7))
        fr.alpha_composite(alpha_mul(A["tshade"], a))
        place(fr, T["kicker"], 250, a); place(fr, T["t_ar"], 320, a); place(fr, T["t_lat"], 470, a)
        place(fr, T["t_ra"], 575, a * fade(t, 1.8, 0.8)); place(fr, T["t_sub"], 660, a * fade(t, 2.4, 0.8))
    for (t0, t1, key, y) in SUBS:
        if t0 <= t < t1: place(fr, T[key], y, fade(t, t0, 0.4) * (1 - fade(t, t1 - 0.4, 0.4)), (1 - fade(t, t0, 0.4)) * 10)
    if 20.4 <= t < 25.6:
        a = fade(t, 20.6, 0.5) * (1 - fade(t, 25.2, 0.4)); place(fr, T["s3ar"], 120, a); place(fr, T["s3b"], 300, a * fade(t, 21.4, 0.5))
    if 31.4 <= t < 35.8: place(fr, T["s5ar"], 820, fade(t, 31.4, 0.4) * (1 - fade(t, 35.4, 0.4)))
    if 64.0 <= t < 75.0:
        a = 1 - fade(t, 74.2, 0.6)
        place(fr, T["s9a"], 140, a * fade(t, 64.0, 0.6)); place(fr, T["s9ar"], 240, a * fade(t, 65.4, 0.8))
        place(fr, T["s9b"], 360, a * fade(t, 67.0, 0.8)); place(fr, T["src"], 520, a * fade(t, 69.0, 0.8))
    if t >= 75.0: place(fr, T["end1"], 520, fade(t, 75.0, 0.4) * (1 - fade(t, TOTAL - 0.3, 0.3)))
    if 7.0 <= t < 74.5: fr.alpha_composite(T["wm"], (W // 2 - W // 2 + 760, 30))
    g = min(fade(t, 0, 1.0), 1.0)
    if g < 0.999: fr = Image.eval(fr.convert("RGB"), lambda v: int(v * g)).convert("RGBA")
    return fr

def make_audio(path):
    au = Audio(TOTAL)
    au.wind([(0, 0.3), (7, 0.5), (13, 0.7), (19, 0.8), (26, 0.6), (46, 0.5), (55, 0.5), (63, 0.4), (TOTAL, 0.1)], 0.13)
    for t0 in np.random.default_rng(2).uniform(1, 12, 16):   # burung pagi
        lt = au.seg(0.16); f = 2800 + 1500 * np.sin(np.pi * lt / 0.16); au.add(np.sin(2 * np.pi * np.cumsum(f) / au.sr) * np.sin(np.pi * lt / 0.16), t0, 0.02)
    au.pad([146.8, 220.0, 293.7], [(0, 0), (2, 0.6), (12, 0.5), (13, 0.0), (63, 0), (65, 0.8), (74, 0.6), (TOTAL, 0)], 0.05)
    au.gallop(13.0, 19.0, 2.3, 0.22); au.boom(13.0, 0.3); au.whoosh(15.8, 0.5, 0.25)
    au.boom(21.0, 0.25, 60); au.boom(22.6, 0.2, 60); au.boom(24.2, 0.2, 60)                       # seruan (gema)
    for t0 in np.arange(26.0, 36.0, 0.53): au.drum(t0, 0.22 if int((t0 - 26) / 0.53) % 2 == 0 else 0.14)   # genderang pengejaran
    for t0 in np.arange(26.0, 29.6, 0.3): au.step(t0, 0.12)
    au.whoosh(29.5, 1.6, 0.18); au.boom(30.9, 0.2)
    for t0 in np.arange(31.0, 36.0, 0.3): au.step(t0, 0.12)
    au.arrow(39.0, 0.35); au.whoosh(39.1, 2.0, 0.12); au.thunk(41.45, 0.4); au.boom(41.45, 0.25)
    au.gallop(41.2, 43.3, 2.0, 0.15); au.arrow(44.4, 0.3); au.gallop(43.3, 49.4, 2.3, 0.14)
    for t0 in (47.0, 47.7, 48.4): au.whoosh(t0, 0.5, 0.1); au.thunk(t0 + 0.75, 0.12)
    for t0 in np.arange(50.4, 54.8, 0.55): au.stones(t0, 0.12)
    au.gallop(55.0, 63.0, 2.3, 0.18); au.boom(55.0, 0.25)
    for t0 in np.arange(55.0, 63.0, 1.06): au.drum(t0, 0.2, 60)
    au.boom(63.0, 0.2); au.boom(75.0, 0.25)
    au.save(path)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1] == "still":
        build()
        for tt in map(float, sys.argv[2:]): render(int(tt * FPS)).convert("RGB").save(os.path.join(OUT, f"still_{tt:05.1f}.png"))
    else:
        make_audio(os.path.join(OUT, "audio.wav"))
        render_video(render, build, TOTAL, os.path.join(OUT, "salamah.mp4"), os.path.join(OUT, "audio.wav"), crf=23, maxrate="6500k")
        print("done")
