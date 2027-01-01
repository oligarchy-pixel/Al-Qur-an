"""Buat ulang poster DAFTAR_VIDEO.png dari semua folder di DAFTAR-VIDEO (cover bila ada, selain itu satu adegan video)."""
import os, sys, glob, subprocess
os.environ["ANIM_W"] = "1080"; os.environ["ANIM_H"] = "1920"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
from anim2d import F, LORA_R, LORA_B, MONO, vgrad, radial
from PIL import Image, ImageDraw

REPO = "/home/user/Al-Qur-an"; R = os.path.join(REPO, "DAFTAR-VIDEO")
TMP = "/tmp/claude-0/s/168649344305/scratchpad/idx"; os.makedirs(TMP, exist_ok=True)
FRAME_T = {"02": 37, "03": 18, "04": 26.5, "07": 8.6}
GOLD = (226, 196, 128); WHITE = (238, 236, 230)

items = []
for d in sorted(os.listdir(R)):
    p = os.path.join(R, d)
    if not os.path.isdir(p): continue
    no = d[:2]; title = d[3:].replace("-", " ")
    covers = sorted(glob.glob(os.path.join(p, "*cover*9x16*.png")) + glob.glob(os.path.join(p, "*cover_EN.png")))
    if covers: img = covers[0]
    else:
        mp4 = glob.glob(os.path.join(p, "*.mp4"))[0]; img = os.path.join(TMP, f"f{no}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(FRAME_T.get(no, 6)), "-i", mp4, "-frames:v", "1", img], check=True)
    items.append((img, no, title))

cols = 4; w = 230; hh = int(w * 16 / 9); gx = 30; rows = (len(items) + cols - 1) // cols
W = 1080; H = 240 + rows * (hh + 140) + 40
bg = vgrad(H, [(0, (8, 8, 12)), (1, (16, 14, 16))], W); bg.alpha_composite(radial(W, H, 540, 200, 700, 500, (255, 210, 140), 1.6, 0.12))
d = ImageDraw.Draw(bg)
def spaced(y, txt, f, col, tr=4):
    tw = sum(d.textlength(c, font=f) for c in txt) + tr * (len(txt) - 1); xx = (W - tw) / 2
    for c in txt: d.text((xx, y), c, font=f, fill=col, anchor="lm"); xx += d.textlength(c, font=f) + tr
d.text((540, 90), "Daftar Video", font=F(LORA_B, 76), fill=WHITE, anchor="mm")
spaced(155, f"@ALURZIYADAHKU  ·  {len(items)} VIDEO", F(MONO, 24), GOLD, 6)
d.line((440, 190, 640, 190), fill=GOLD + (160,), width=2)
x0 = (W - (cols * w + (cols - 1) * gx)) // 2
for i, (p, no, title) in enumerate(items):
    r, c = i // cols, i % cols
    x = x0 + c * (w + gx); y = 240 + r * (hh + 140)
    bg.paste(Image.open(p).convert("RGB").resize((w, hh)), (x, y))
    d.rectangle((x - 2, y - 2, x + w + 1, y + hh + 1), outline=(90, 80, 60), width=2)
    d.ellipse((x + w / 2 - 28, y + hh - 28, x + w / 2 + 28, y + hh + 28), fill=(16, 14, 16, 255), outline=GOLD, width=3)
    d.text((x + w / 2, y + hh), no, font=F(MONO, 26), fill=GOLD, anchor="mm")
    words = title.split(); lines = []; cur = ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=F(LORA_R, 22)) <= w + 10: cur = t
        else: lines.append(cur); cur = wd
    lines.append(cur)
    for k, ln in enumerate(lines[:3]): d.text((x + w / 2, y + hh + 50 + k * 26), ln, font=F(LORA_R, 22), fill=WHITE, anchor="mm")
bg.convert("RGB").save(os.path.join(REPO, "DAFTAR_VIDEO.png"))
print(len(items), "video")
