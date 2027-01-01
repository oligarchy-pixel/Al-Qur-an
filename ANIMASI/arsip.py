"""Bangun ARSIP.html: satu file berisi seluruh video di DAFTAR-VIDEO (cover, unduh video HD & cover, caption, hashtag).
Jalankan setiap kali ada video baru:  python3 ANIMASI/arsip.py
(ANIMASI/seri/batch.py memanggilnya otomatis setelah setiap episode.)"""
import os, re, io, sys, json, glob, base64, subprocess, html
from urllib.parse import quote
from PIL import Image

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OWNER_REPO = "oligarchy-pixel/Al-Qur-an"
BRANCH = os.environ.get("ARSIP_BRANCH", "ccr-f3ae93c1-tp8z2u")
RAW = f"https://raw.githubusercontent.com/{OWNER_REPO}/{BRANCH}/"
BLOB = f"https://github.com/{OWNER_REPO}/blob/{BRANCH}/"
OUT = os.path.join(REPO, "ARSIP.html")

NAMES = {1: "Malam Pertama di Alam Barzakh", 2: "Saat Sangkakala Ditiup", 3: "Catatan Amal", 4: "Mizan: Hari Perhitungan",
         5: "Nama-Nama Malaikat dan Tugasnya", 6: "Silsilah Nabi Muhammad shalallahu alaihi wasallam", 7: "Titian Sirat",
         8: "Salamah bin al-Akwa' radhiyallahu 'anhu"}
sys.path.insert(0, os.path.join(REPO, "ANIMASI", "seri"))
try:
    from episodes import EPISODES
    for e in EPISODES:
        t, ra = e["title"], e["ra"]
        NAMES[e["no"]] = (t.replace(" di ", f" {ra} di ", 1) if " di " in t else f"{t} {ra}") if ra else t
except Exception: EPISODES = []

def series(no, folder):
    info = os.path.join(folder, "_info.json")
    if os.path.exists(info):
        try: return json.load(open(info))["series"]
        except Exception: pass
    if no in (1, 2, 3, 4, 7): return "Perjalanan Akhirat"
    if no in (5, 6): return "Mengenal Iman"
    return "Kisah Para Sahabat"

def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration",
                        "-of", "json", p], capture_output=True, text=True)
    j = json.loads(r.stdout or "{}"); s = (j.get("streams") or [{}])[0]
    return float(j.get("format", {}).get("duration", 0)), s.get("width", 0), s.get("height", 0)

def parse_caption(path):
    t = open(path, encoding="utf-8").read().strip()
    out = {"title": "", "alts": [], "caption": "", "tags": ""}
    if t.startswith("TITLE"):
        parts = re.split(r"\n(?=(?:TITLE|ALTERNATIVE TITLES|CAPTION|HASHTAGS)\n)", t)
        for p in parts:
            head, _, body = p.partition("\n"); body = body.strip()
            if head == "TITLE": out["title"] = body
            elif head == "ALTERNATIVE TITLES": out["alts"] = [l.lstrip("- ").strip() for l in body.splitlines() if l.strip()]
            elif head == "CAPTION": out["caption"] = body
            elif head == "HASHTAGS": out["tags"] = body
    else:
        lines = t.splitlines()
        tags = [l for l in lines if l.strip().startswith("#")]
        out["tags"] = " ".join(tags).strip()
        out["caption"] = "\n".join(l for l in lines if l not in tags).strip()
    return out

def thumb(path):
    im = Image.open(path).convert("RGB")
    w = 360; h = int(im.height * w / im.width)
    buf = io.BytesIO(); im.resize((w, h), Image.LANCZOS).save(buf, "JPEG", quality=72, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

def frame_thumb(mp4):
    tmp = "/tmp/_arsip_frame.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "6", "-i", mp4, "-frames:v", "1", tmp], check=True)
    return thumb(tmp)

items = []
base = os.path.join(REPO, "DAFTAR-VIDEO")
for d in sorted(os.listdir(base)):
    folder = os.path.join(base, d)
    if not os.path.isdir(folder) or not d[:2].isdigit(): continue
    no = int(d[:2]); rel = lambda p: os.path.relpath(p, REPO)
    mp4s = sorted(glob.glob(os.path.join(folder, "*.mp4")))
    if not mp4s: continue
    mp4 = mp4s[0]; dur, w, h = probe(mp4); mb = os.path.getsize(mp4) / 1e6
    covers = sorted(glob.glob(os.path.join(folder, "*cover*.png")) + glob.glob(os.path.join(folder, "*cover*.jpg")))
    vert = [c for c in covers if "16x9" not in c and "_ID" not in c] or covers
    caps = {}
    for c in sorted(glob.glob(os.path.join(folder, "*caption*.txt"))):
        lang = "ID" if "_ID" in c else "EN"; caps[lang] = parse_caption(c)
    def label(c):
        n = os.path.basename(c)
        return "Cover 16:9" if "16x9" in n else ("Cover ID" if "_ID" in n else "Cover 9:16")
    items.append(dict(no=no, name=NAMES.get(no, d[3:].replace("-", " ")), series=series(no, folder),
                      dur=round(dur), w=w, h=h, mb=round(mb, 1),
                      video=RAW + quote(rel(mp4)), page=BLOB + quote(rel(mp4)),
                      covers=[dict(label=label(c), url=RAW + quote(rel(c))) for c in covers],
                      img=thumb(vert[0]) if vert else frame_thumb(mp4), caps=caps))
    print(f"{no:02d} {items[-1]['name'][:40]:40s} {w}x{h} {dur:5.1f}s {mb:5.1f}MB cover={len(covers)} caption={'+'.join(caps) or '-'}")

total = sum(i["dur"] for i in items)
DATA = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")

PAGE = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Arsip video alurziyadahku</title>
<meta name="claude:search" content="Arsip semua video kajian dan kisah para sahabat kanal alurziyadahku dalam satu halaman. Setiap video punya cover, tombol unduh video HD dan cover, serta caption dan hashtag yang bisa disalin. Tampilan galeri bergaya hijau zamrud dengan pencarian dan saringan seri.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Lora:ital,wght@0,500;0,700;1,500&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f4efe3,#07130f);--band:light-dark(#0f3b2e,#0f3b2e);--ink:light-dark(#142019,#ece6d8);--mut:light-dark(#5b665f,#9aa89f);--card:light-dark(#fffdf7,#0e1f19);--line:light-dark(#e1d8c4,#1f3a30);--gold:light-dark(#9a6b12,#e3bd6d);--btn:light-dark(#0f3b2e,#e3bd6d);--btnink:light-dark(#fff,#0b1a14)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}
header{background:var(--band);color:#f6efdf;padding:40px 16px 28px}
.wrap{max-width:1240px;margin:0 auto;padding:0 16px}
h1{font:700 clamp(32px,6vw,52px)/1.05 Lora,serif;margin:6px 0 10px}
.ar{font:700 30px/1.2 Amiri,serif;color:#e3bd6d;direction:rtl}
.sum{display:flex;flex-wrap:wrap;gap:10px 28px;margin:18px 0 22px;color:#d8e6dc}
.sum b{display:block;font:700 30px/1.1 Lora,serif;color:#fff}
.tools{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
input[type=search]{flex:1 1 260px;font-size:16px;padding:12px 14px;border-radius:10px;border:1px solid #2c5a49;background:#0a2b21;color:#fff;min-height:44px}
input[type=search]::placeholder{color:#9fbcad}
.chip{font:600 14px Inter,sans-serif;padding:10px 14px;border-radius:999px;border:1px solid #3b6e5b;background:transparent;color:#e8f1ea;cursor:pointer;min-height:44px}
.chip[aria-pressed=true]{background:#e3bd6d;color:#0b1a14;border-color:#e3bd6d}
main{padding:26px 0 60px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;display:flex;flex-direction:column}
.cov{position:relative;aspect-ratio:9/16;background:#000}
.cov img{width:100%;height:100%;object-fit:cover;display:block}
.no{position:absolute;left:12px;top:12px;font:700 20px Lora,serif;background:rgba(7,19,15,.82);color:#e3bd6d;border-radius:10px;padding:2px 10px}
.body{padding:14px 14px 16px;display:flex;flex-direction:column;gap:10px;flex:1}
.ser{font-size:13px;color:var(--gold);font-weight:600}
h2{font:700 20px/1.25 Lora,serif;margin:0}
.en{font:italic 500 15px/1.4 Lora,serif;color:var(--mut);margin:0}
.meta{font-size:13px;color:var(--mut)}
.acts{display:flex;flex-wrap:wrap;gap:8px}
a.b,button.b{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:44px;padding:10px 14px;border-radius:10px;font:600 14px Inter,sans-serif;text-decoration:none;cursor:pointer;border:1px solid var(--btn)}
a.p{background:var(--btn);color:var(--btnink)}
a.s,button.s{background:transparent;color:var(--ink);border-color:var(--line)}
details{border-top:1px solid var(--line);padding-top:10px}
summary{cursor:pointer;font-weight:600;min-height:32px}
.tabs{display:flex;gap:6px;margin:8px 0}
.tabs button{font:600 13px Inter;padding:6px 12px;border-radius:8px;border:1px solid var(--line);background:transparent;color:var(--ink);cursor:pointer;min-height:36px}
.tabs button[aria-pressed=true]{background:var(--btn);color:var(--btnink);border-color:var(--btn)}
.cap{white-space:pre-wrap;font-size:14px;line-height:1.5;max-height:260px;overflow:auto;background:light-dark(#f7f2e6,#0a1813);border-radius:10px;padding:10px;border:1px solid var(--line)}
.tags{font-size:14px;color:var(--gold);word-break:break-word}
.ok{color:#2f9e6a;font-size:13px;min-height:18px}
footer{border-top:1px solid var(--line);padding:22px 0 40px;color:var(--mut);font-size:14px}
:focus-visible{outline:3px solid #e3bd6d;outline-offset:2px}
</style>
</head>
<body>
<header><div class="wrap">
<div class="ar">أَرْشِيفُ الْفِيدِيُو</div>
<h1>Arsip video @alurziyadahku</h1>
<div class="sum" id="sum"></div>
<div class="tools">
<input type="search" id="q" placeholder="Cari judul, nomor, atau kata dalam caption…" aria-label="Cari video">
<div id="chips" class="tools"></div>
</div>
</div></header>
<main><div class="wrap"><div class="grid" id="grid"></div><p id="none" hidden>Tidak ada video yang cocok.</p></div></main>
<footer><div class="wrap">Tombol <b>Unduh</b> membuka file HD langsung dari GitHub ("""+OWNER_REPO+""", branch """+BRANCH+"""). Arsip ini diperbarui setiap kali video baru dibuat. Diperbarui: __DATE__.</div></footer>
<script>
{
const V = __DATA__;
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const mm = s => Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
const total = V.reduce((a, v) => a + v.dur, 0), gb = V.reduce((a, v) => a + v.mb, 0) / 1000;
document.getElementById("sum").innerHTML = [["Video", V.length], ["Total durasi", Math.round(total / 60) + " menit"], ["Ukuran", gb.toFixed(2) + " GB"], ["Seri", new Set(V.map(v => v.series)).size]]
  .map(([k, v]) => `<div>${k}<b>${v}</b></div>`).join("");
const series = ["Semua", ...new Set(V.map(v => v.series))];
let cur = "Semua";
try { cur = localStorage.getItem("arsip-seri") || "Semua"; if (!series.includes(cur)) cur = "Semua"; } catch (e) {}
const chips = document.getElementById("chips");
const drawChips = () => chips.innerHTML = series.map(s => `<button class="chip" aria-pressed="${s === cur}" data-s="${esc(s)}">${esc(s)}</button>`).join("");
const card = v => {
  const langs = Object.keys(v.caps), c0 = langs[0] ? v.caps[langs[0]] : null;
  return `<article class="card" data-no="${v.no}">
  <div class="cov"><img loading="lazy" src="${v.img}" alt="Cover ${esc(v.name)}"><span class="no">${String(v.no).padStart(2, "0")}</span></div>
  <div class="body">
    <div class="ser">${esc(v.series)}</div>
    <h2>${esc(v.name)}</h2>
    ${c0 && c0.title ? `<p class="en">${esc(c0.title)}</p>` : ""}
    <div class="meta">${mm(v.dur)} · ${v.w}×${v.h} · ${v.mb} MB</div>
    <div class="acts">
      <a class="b p" href="${esc(v.video)}" target="_blank" rel="noopener">Unduh video HD</a>
      ${v.covers.map(c => `<a class="b s" href="${esc(c.url)}" target="_blank" rel="noopener">Unduh ${esc(c.label)}</a>`).join("")}
    </div>
    ${c0 ? `<details><summary>Judul, caption &amp; hashtag</summary>
      ${langs.length > 1 ? `<div class="tabs">${langs.map((l, i) => `<button data-lang="${l}" aria-pressed="${i === 0}">${l === "EN" ? "English" : "Indonesia"}</button>`).join("")}</div>` : ""}
      <div class="capbox"></div></details>` : `<div class="meta">Caption belum tersedia.</div>`}
  </div></article>`;
};
const capbox = (v, lang) => {
  const c = v.caps[lang];
  return `${c.title ? `<p><b>${esc(c.title)}</b></p><div class="acts"><button class="b s" data-copy="title">Salin judul</button></div>` : ""}
  ${c.alts && c.alts.length ? `<p class="meta">Judul lain: ${c.alts.map(esc).join(" · ")}</p>` : ""}
  <div class="cap">${esc(c.caption)}</div>
  <div class="acts" style="margin-top:8px"><button class="b s" data-copy="caption">Salin caption</button><button class="b s" data-copy="all">Salin caption + hashtag</button></div>
  ${c.tags ? `<p class="tags">${esc(c.tags)}</p><div class="acts"><button class="b s" data-copy="tags">Salin hashtag</button></div>` : ""}
  <div class="ok" aria-live="polite"></div>`;
};
const grid = document.getElementById("grid"), q = document.getElementById("q");
const render = () => {
  const s = q.value.trim().toLowerCase();
  const list = V.filter(v => (cur === "Semua" || v.series === cur) &&
    (!s || [String(v.no).padStart(2, "0"), v.name, v.series, ...Object.values(v.caps).flatMap(c => [c.title, c.caption, c.tags])].join(" ").toLowerCase().includes(s)));
  grid.innerHTML = list.map(card).join("");
  grid.querySelectorAll(".card").forEach(el => {
    const v = V.find(x => x.no == el.dataset.no), box = el.querySelector(".capbox");
    if (box) { box.dataset.lang = Object.keys(v.caps)[0]; box.innerHTML = capbox(v, box.dataset.lang); }
  });
  document.getElementById("none").hidden = list.length > 0;
};
const copy = async (text, el) => {
  let ok = false;
  try { await navigator.clipboard.writeText(text); ok = true; } catch (e) {
    const t = document.createElement("textarea"); t.value = text; document.body.appendChild(t); t.select();
    try { ok = document.execCommand("copy"); } catch (e2) {} t.remove();
  }
  const msg = el.closest(".capbox").querySelector(".ok"); msg.textContent = ok ? "Tersalin." : "Gagal menyalin — pilih teksnya lalu salin manual.";
  setTimeout(() => msg.textContent = "", 2500);
};
grid.addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  const el = b.closest(".card"), v = V.find(x => x.no == el.dataset.no), box = el.querySelector(".capbox");
  if (b.dataset.lang) { el.querySelectorAll(".tabs button").forEach(x => x.setAttribute("aria-pressed", x === b)); box.dataset.lang = b.dataset.lang; box.innerHTML = capbox(v, b.dataset.lang); return; }
  if (b.dataset.copy) {
    const c = v.caps[box.dataset.lang];
    const t = {title: c.title, caption: c.caption, tags: c.tags, all: c.caption + (c.tags ? "\\n\\n" + c.tags : "")}[b.dataset.copy];
    copy(t, b);
  }
});
chips.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; cur = b.dataset.s; try { localStorage.setItem("arsip-seri", cur); } catch (e) {} drawChips(); render(); });
q.addEventListener("input", render);
drawChips(); render();
}
</script>
</body>
</html>
"""
import datetime
page = PAGE.replace("__DATA__", DATA).replace("__DATE__", datetime.date.today().strftime("%d-%m-%Y"))
open(OUT, "w", encoding="utf-8").write(page)
print(f"ARSIP.html: {len(items)} video, {total/60:.0f} menit, {os.path.getsize(OUT)/1e6:.2f} MB")
