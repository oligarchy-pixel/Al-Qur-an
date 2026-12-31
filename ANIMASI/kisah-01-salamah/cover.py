"""Cover HD kisah Salamah bin al-Akwa'. Pakai: ANIM_W=1080 ANIM_H=1920 python3 cover.py out.png  (atau 1920x1080)"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
from anim2d import *

out = sys.argv[1]
vertical = H > W
hz = int(H * (0.62 if vertical else 0.66))
D = Desert("golden", width=2000, horizon=hz, sun_x=int(W * (0.62 if vertical else 0.66)), sun_y=int(hz - (260 if vertical else 170)), seed=4)
P = D.p
fr = D.render(900)
# matahari besar di belakang pemanah
sx, sy = D.sun
fr.alpha_composite(radial(W, H, sx, sy, 520, 520, (255, 226, 170), 1.4, 0.75))
ImageDraw.Draw(fr).ellipse((sx - 210, sy - 210, sx + 210, sy + 210), fill=(255, 236, 196, 255))
# perampok di kejauhan
for i in range(4):
    hzr = Horse("black", 0.42 if vertical else 0.36)
    x = (W * 0.18 if vertical else W * 0.08) + i * (90 if vertical else 80)
    draw_horse_sprite(fr, hzr, hzr.gallop(i * 1.3), -1, x, hz + 70 + i * 6, 0.4, P, Human("raider", 0.42 if vertical else 0.36), pose_ride(i), i % 2 == 0)
dust_puffs(fr, [lambda ts, i=i: ((W * 0.18 if vertical else W * 0.08) + i * 80 + 60, hz + 70) for i in range(4)], 1.0, P, life=1.2, rate=0.1, max_r=60, alpha=0.4)
# pemanah besar
s = 2.3 if vertical else 2.0
hero = Human("salamah", s)
gy = H - (260 if vertical else 60)
draw_human_sprite(fr, hero, pose_aim(1.0), -1, sx + (40 if vertical else 230), gy - 144 * s, 1.3, P, wind=1.4, bow=1.0)
motes(fr, 2.0, P, 90, 3, 0.9)
fr = Post().apply(fr, 0, vig=0.85)
# teks
gold = (240, 208, 140)
shade = radial(W, H, W // 2 if vertical else int(W * 0.28), int(H * (0.2 if vertical else 0.4)), int(W * (0.7 if vertical else 0.4)), int(H * (0.2 if vertical else 0.45)), (14, 8, 6), 1.2, 0.6)
fr.alpha_composite(shade)
if vertical:
    place(fr, spaced_text("KISAH PARA SAHABAT", 30, gold, 10), 120)
    place(fr, arabic("سَلَمَةُ بْنُ الْأَكْوَعِ", 120, max_w=960), 190)
    place(fr, subtitle("Salamah bin al-Akwa'", 96, (252, 246, 234), max_w=1000), 360)
    place(fr, subtitle("radhiyallahu 'anhu", 50, gold, italic=True), 485)
    place(fr, subtitle("SATU ORANG", 84, (252, 246, 234), max_w=1000), H - 330)
    place(fr, subtitle("melawan perampok berkuda", 56, gold, italic=True, max_w=1000), H - 225)
    place(fr, spaced_text("@ALURZIYADAHKU", 24, (240, 236, 226), 8), H - 120)
else:
    def left(im, x, y):
        bb = im.getbbox(); fr.alpha_composite(im.crop((bb[0], 0, bb[2], im.height)), (x, y))
    left(spaced_text("KISAH PARA SAHABAT", 28, gold, 10), 110, 130)
    left(arabic("سَلَمَةُ بْنُ الْأَكْوَعِ", 110, max_w=900), 100, 190)
    left(subtitle("Salamah bin al-Akwa'", 100, (252, 246, 234), max_w=1100), 100, 340)
    left(subtitle("radhiyallahu 'anhu", 52, gold, italic=True), 105, 470)
    left(subtitle("Satu orang melawan perampok berkuda", 54, (252, 246, 234), italic=True, max_w=1100), 100, 560)
    left(spaced_text("@ALURZIYADAHKU", 24, (240, 236, 226), 8), 112, 690)
fr.convert("RGB").save(out, quality=95)
