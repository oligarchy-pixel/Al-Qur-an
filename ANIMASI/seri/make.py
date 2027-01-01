"""Produksi satu episode seri: video 9:16 (~63 detik) + cover HD + caption.
Pakai:  EP=9 python3 make.py full      (atau: EP=9 python3 make.py still 2 6 20)"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from episodes import EPISODES, SAW

EPN = int(os.environ.get("EP", "9"))
EP = next(e for e in EPISODES if e["no"] == EPN)
OUT = os.environ.get("SERI_OUT", f"/tmp/claude-0/s/168649344305/scratchpad/seri/ep{EPN:02d}")
T_HOOK, T_TITLE, T_SC, T_Q, T_L, T_END = 3.2, 5.0, 7.2, 10.0, 4.0, 5.0
S0 = T_HOOK + T_TITLE
QS = S0 + T_SC * len(EP["scenes"])
LS = QS + T_Q
ES = LS + T_L
TOTAL = ES + T_END
G = {}

def tblock(text, size, col, italic=False, max_w=940, bold=False):
    f = F(LORA_B if bold else (LORA_I if italic else LORA_R), size)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1))); words = text.split(); lines = []; cur = ""
    for w_ in words:
        tt = (cur + " " + w_).strip()
        if tmp.textlength(tt, font=f) <= max_w: cur = tt
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    lh = int(size * 1.34); h = lh * len(lines) + 30
    dark_text = sum(col) < 300
    shc = (255, 250, 240, 235) if dark_text else (0, 0, 0, 235)
    im = Image.new("RGBA", (W, h), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    d, sd = ImageDraw.Draw(im), ImageDraw.Draw(sh)
    for i, l in enumerate(lines):
        y = 15 + lh * i + lh / 2
        sd.text((W / 2, y), l, font=f, fill=shc, anchor="mm"); d.text((W / 2, y), l, font=f, fill=col + (255,), anchor="mm")
    out = sh.filter(ImageFilter.GaussianBlur(6)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(2))); out.alpha_composite(im)
    return out

def ar_block(text, size, col):
    im = arabic(text, size, col, max_w=960)
    if sum(col) < 300:   # tinta gelap: beri cahaya terang di belakang
        a = im.getchannel("A"); g = Image.new("RGBA", im.size, (255, 248, 236, 0)); g.putalpha(a.filter(ImageFilter.GaussianBlur(8)))
        g.alpha_composite(im); im = g
    return im

def build():
    if G: return
    ctx = Ctx(EP["style"]); G["ctx"] = ctx
    main, acc = ctx.tcol, ctx.acc
    arcol = acc if sum(acc) < 300 else (244, 214, 150)
    T = {}
    T["h1"] = tblock(EP["hook"][0], 96, main, bold=True, max_w=1000)
    T["h2"] = tblock(EP["hook"][1], 60, acc, italic=True, max_w=1000)
    T["kick"] = spaced_text(f"KISAH PARA SAHABAT  ·  #{EPN:02d}", 26, acc, 8)
    T["tar"] = ar_block(EP["ar"], 104, arcol)
    T["tl"] = tblock(EP["title"], 76 if len(EP["title"]) < 24 else 62, main, bold=True, max_w=1000)
    T["tra"] = tblock(EP["ra"], 46, acc, italic=True) if EP["ra"] else None
    T["tsub"] = spaced_text(EP["sub"], 24, main, 6)
    T["sc"] = [tblock(s[2], 50, main) for s in EP["scenes"]]
    T["qar"] = ar_block(EP["quote"][0], 78, arcol)
    T["qtr"] = tblock(EP["quote"][1], 46, acc, italic=True)
    T["qsrc"] = spaced_text(EP["quote"][2], 20 if len(EP["quote"][2]) < 44 else 17, main, 3)
    T["les"] = tblock(EP["lesson"], 58, main, bold=True)
    T["fol"] = tblock("Follow @alurziyadahku untuk kisah sahabat berikutnya.", 42, acc, italic=True)
    T["wm"] = spaced_text("@ALURZIYADAHKU", 20, main, 6)
    G["T"] = T
    G["shade"] = radial(W, H, 540, 560, 640, 480, (0, 0, 0) if sum(main) > 300 else (255, 250, 240), 1.2, 0.55)

def scene_at(t):
    ctx = G["ctx"]
    if t < T_HOOK:
        tpl, prm, _ = EP["scenes"][0]; return SCENES[tpl](ctx, t + 1.0, T_HOOK + 1.0, prm)
    if t < S0: return SCENES["quote"](ctx, t - T_HOOK, T_TITLE, {"role": "hero2" if EP["scenes"][0][1].get("role") != "woman" else "woman"})
    if t < QS:
        i = int((t - S0) // T_SC); tl = t - S0 - i * T_SC
        tpl, prm, _ = EP["scenes"][i]; return SCENES[tpl](ctx, tl, T_SC, prm)
    if t < LS: return SCENES["quote"](ctx, t - QS, T_Q, {"role": "woman" if EP["key"] == "sumayyah" else "hero2"})
    return SCENES["walk"](ctx, t - LS, T_L, {"role": "ally"})

BTN = [("like", "Like", "Liked", 0.45, 1.6), ("comment", "Comment", "Comment", 0.7, 2.3), ("follow", "Follow", "Following", 0.95, 3.0), ("sub", "Subscribe", "Subscribed", 1.2, 3.7)]
def heart(d, cx, cy, s, fill):
    d.ellipse((cx - s, cy - s * 0.8, cx, cy + s * 0.2), fill=fill); d.ellipse((cx, cy - s * 0.8, cx + s, cy + s * 0.2), fill=fill)
    d.polygon([(cx - s * 0.97, cy - s * 0.15), (cx + s * 0.97, cy - s * 0.15), (cx, cy + s * 0.95)], fill=fill)
def endcard(tt):
    fr = vgrad(H, [(0, (8, 8, 12)), (0.5, (18, 14, 16)), (1, (6, 6, 8))]); fr.alpha_composite(radial(W, H, 540, 900, 600, 700, (255, 200, 130), 1.6, 0.16))
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text((540, 430), "Jangan lewatkan", font=F(LORA_R, 54), fill=(244, 240, 230, 255), anchor="mm")
    d.text((540, 505), "kisah sahabat berikutnya", font=F(LORA_I, 56), fill=(236, 206, 140, 255), anchor="mm")
    d.text((540, 640), "@alurziyadahku", font=F(MONT, 64), fill=(245, 242, 235, 255), anchor="mm")
    d.line((440, 690, 640, 690), fill=(236, 206, 140, 170), width=2)
    for i, (kind, lab, lab_on, t_in, t_tap) in enumerate(BTN):
        p = ease((tt - t_in) / 0.35)
        if p <= 0: continue
        on = tt >= t_tap + 0.08; y = 840 + i * 165; sc = 0.85 + 0.15 * p
        if t_tap <= tt < t_tap + 0.18: sc *= 0.94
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
        if t_tap - 0.35 <= tt < t_tap + 0.6:
            tx, ty = bx0 + bw - 52, y + 8; ap = fade(tt, t_tap - 0.35, 0.2) * (1 - fade(tt, t_tap + 0.3, 0.3)); dd = ImageDraw.Draw(L)
            dd.ellipse((tx - 26, ty - 26, tx + 26, ty + 26), fill=(255, 255, 255, int(150 * ap)))
            if tt >= t_tap:
                r = 30 + (tt - t_tap) * 220; dd.ellipse((tx - r, ty - r, tx + r, ty + r), outline=(255, 255, 255, int(200 * (1 - (tt - t_tap) / 0.6))), width=4)
    fr.alpha_composite(alpha_mul(L, fade(tt, 0, 0.5) * (1 - fade(tt, T_END - 0.4, 0.4))))
    return fr

def render(fi, cover=False):
    build(); t = fi / FPS; T = G["T"]; ctx = G["ctx"]
    if t >= ES and not cover: return endcard(t - ES)
    fr = ctx.post(scene_at(t), fi, t)
    cuts = [T_HOOK, S0] + [S0 + i * T_SC for i in range(1, len(EP["scenes"]))] + [QS, LS]
    for c in cuts:
        if c <= t < c + 0.07: fr.alpha_composite(Image.new("RGBA", (W, H), (255, 250, 240, 45)))
    if t < T_HOOK:
        a = fade(t, 0.15, 0.3) * (1 - fade(t, T_HOOK - 0.3, 0.3)); fr.alpha_composite(alpha_mul(G["shade"], a * 0.8))
        sc = 1 + 0.06 * math.exp(-max(0, t - 0.15) * 4)
        h1 = T["h1"] if sc < 1.003 else T["h1"].resize((int(W * sc), int(T["h1"].height * sc)))
        fr.alpha_composite(alpha_mul(h1, a), (int((W - h1.width) / 2), 470)); place(fr, T["h2"], 470 + h1.height + 10, a * fade(t, 0.8, 0.4))
    elif t < S0:
        tt = t - T_HOOK; a = fade(tt, 0.3, 0.7) * (1 - fade(tt, T_TITLE - 0.5, 0.5)) if not cover else 1.0
        fr.alpha_composite(alpha_mul(G["shade"], a))
        y = 280; place(fr, T["kick"], y, a); y += 70; place(fr, T["tar"], y, a); y += T["tar"].height + 10
        place(fr, T["tl"], y, a); y += T["tl"].height
        if T["tra"]: place(fr, T["tra"], y - 10, a * (fade(tt, 0.8, 0.6) if not cover else 1)); y += T["tra"].height
        place(fr, T["tsub"], y + 20, a * (fade(tt, 1.2, 0.6) if not cover else 1))
    elif t < QS:
        i = int((t - S0) // T_SC); tl = t - S0 - i * T_SC
        place(fr, T["sc"][i], 330, fade(tl, 0.3, 0.4) * (1 - fade(tl, T_SC - 0.4, 0.4)), (1 - fade(tl, 0.3, 0.4)) * 10)
    elif t < LS:
        tq = t - QS; a = 1 - fade(tq, T_Q - 0.5, 0.5); fr.alpha_composite(alpha_mul(G["shade"], a * 0.9))
        place(fr, T["qar"], 260, a * fade(tq, 0.3, 0.8)); y = 260 + T["qar"].height + 20
        place(fr, T["qtr"], y, a * fade(tq, 1.6, 0.8)); place(fr, T["qsrc"], y + T["qtr"].height + 20, a * fade(tq, 3.0, 0.8))
    else:
        tl = t - LS; a = 1 - fade(tl, T_L - 0.4, 0.4); fr.alpha_composite(alpha_mul(G["shade"], a * 0.8))
        place(fr, T["les"], 420, a * fade(tl, 0.2, 0.5)); place(fr, T["fol"], 420 + T["les"].height + 30, a * fade(tl, 1.0, 0.5))
    fr.alpha_composite(T["wm"], (0, 60))
    if t < 0.3: fr = Image.eval(fr.convert("RGB"), lambda v: int(v * t / 0.3)).convert("RGBA")
    return fr

def make_audio(path):
    au = Audio(TOTAL, seed=EPN)
    au.wind([(0, 0.5), (ES, 0.4), (ES + 0.1, 0), (TOTAL, 0)], 0.1)
    root = [146.8, 164.8, 174.6, 196.0, 220.0][EPN % 5]
    au.pad([root, root * 1.5, root * 2], [(0, 0), (1, 0.35), (QS, 0.35), (QS + 1, 0.7), (ES - 0.5, 0.6), (ES, 0), (TOTAL, 0)], 0.035)
    def ting(t0, g=0.12):
        lt = au.seg(0.5); au.add((np.sin(2 * np.pi * 1800 * lt) + 0.5 * np.sin(2 * np.pi * 3400 * lt)) * np.exp(-lt / 0.05), t0, g)
    au.boom(0.05, 0.3); au.whoosh(T_HOOK - 0.4, 0.5, 0.15); ting(T_HOOK + 0.3, 0.15); ting(QS + 0.3, 0.15)
    for i, (tpl, prm, _) in enumerate(EP["scenes"]):
        t0 = S0 + i * T_SC; ting(t0 + 0.3)
        if tpl == "ride": au.gallop(t0, t0 + T_SC, 2.3, 0.18)
        elif tpl == "armies":
            for k in np.arange(t0, t0 + T_SC, 0.6): au.drum(k, 0.16)
            if prm.get("clash"): au.boom(t0 + T_SC * 0.5, 0.25)
        elif tpl in ("walk", "caravan"):
            for k in np.arange(t0, t0 + T_SC, 0.5): au.step(k, 0.07)
        elif tpl == "run":
            for k in np.arange(t0, t0 + T_SC, 0.3): au.step(k, 0.1)
        elif tpl in ("storm",): au.whoosh(t0, T_SC, 0.3, 200, 3000)
        elif tpl == "shield":
            for k in np.arange(t0 + 0.3, t0 + T_SC, 0.7): au.arrow(k, 0.15); au.thunk(k + 0.4, 0.15)
        elif tpl == "swords":
            for k in np.arange(t0 + 0.3, t0 + T_SC, T_SC / 9.5): au.stones(k, 0.1)
        elif tpl == "trench":
            for k in np.arange(t0, t0 + T_SC, 0.8): au.thunk(k, 0.1)
        elif tpl == "give":
            for k in np.arange(t0 + 0.5, t0 + T_SC * 0.7, 0.5): au.stones(k, 0.06)
        elif tpl == "hill" and prm.get("leave"): au.whoosh(t0 + T_SC * 0.45, 1.5, 0.15)
        elif tpl == "sea": au.whoosh(t0, T_SC, 0.12, 100, 1200)
    for (_, _, _, t_in, t_tap) in BTN:
        lt = au.seg(0.12)
        au.add(np.sin(2 * np.pi * (500 + 400 * np.exp(-lt * 40)) * lt) * np.exp(-lt / 0.03), ES + t_in, 0.12)
        au.add((np.sin(2 * np.pi * 1800 * lt) + 0.5 * np.sin(2 * np.pi * 3400 * lt)) * np.exp(-lt / 0.012), ES + t_tap, 0.35)
    au.save(path)

def src_en(s):
    rep = {"SAHIH AL-BUKHARI": "Sahih al-Bukhari", "SAHIH MUSLIM": "Sahih Muslim", "SUNAN AT-TIRMIDZI": "Sunan at-Tirmidhi", "SUNAN IBNU MAJAH": "Sunan Ibn Majah",
           "MUSNAD AHMAD": "Musnad Ahmad", "SURAH": "Surah", "AYAT": "verse", "NOMOR": "number", "DAN": "and", "SAHIH IBNU HIBBAN": "Sahih Ibn Hibban",
           "AL-MUSTADRAK AL-HAKIM": "al-Mustadrak al-Hakim", "DIRIWAYATKAN AL-HAKIM": "narrated by al-Hakim", "SIRAH IBNU HISYAM": "Sirah Ibn Hisham", "SIRAH IBNU ISHAQ": "Sirah Ibn Ishaq"}
    out = s
    for k in sorted(rep, key=len, reverse=True): out = out.replace(k, rep[k])
    import re
    out = re.sub(r"\b([A-Z][A-Z'\-]+)\b", lambda m: m.group(1).title() if m.group(1) not in ("AND",) else m.group(1), out)
    return out

def write_caption(path):
    title, hook, lines, quote = EP["en"]
    base = ["sahabah", "companionsoftheprophet", "islamichistory", "islamicstories", "seerah", "islamicanimation", "islam", "muslim", "islamicreminder", "shorts", "alurziyadahku"]
    tags = " ".join("#" + x for x in EP["tags"] + base)
    txt = f"""TITLE
{title}


CAPTION
{hook} 🤍

""" + "\n\n".join(lines) + f"""

{quote}
({src_en(EP['quote'][2])})

💬 What lesson from this story touched you the most? Tell us in the comments.
📌 Save this and share it with someone who needs this reminder today.

Follow @alurziyadahku for more stories of the Companions.


HASHTAGS
{tags}
"""
    open(path, "w").write(txt)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    mode = sys.argv[1]
    if mode == "still":
        for tt in map(float, sys.argv[2:]): render(int(tt * FPS)).convert("RGB").save(os.path.join(OUT, f"still_{tt:05.1f}.png"))
    elif mode == "cover":
        render(int((T_HOOK + 2.5) * FPS), cover=True).convert("RGB").save(os.path.join(OUT, "cover.png"))
        write_caption(os.path.join(OUT, "caption.txt"))
    else:
        make_audio(os.path.join(OUT, "audio.wav"))
        render_video(render, build, TOTAL, os.path.join(OUT, "video.mp4"), os.path.join(OUT, "audio.wav"), crf=24, maxrate="3200k")
        render(int((T_HOOK + 2.5) * FPS), cover=True).convert("RGB").save(os.path.join(OUT, "cover.png"))
        write_caption(os.path.join(OUT, "caption.txt"))
        print("done", EPN, TOTAL)
