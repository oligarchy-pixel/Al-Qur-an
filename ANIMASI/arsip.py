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
SITE = os.path.join(REPO, "_situs_arsip")          # salinan untuk halaman claude.ai (tidak di-commit)
CHUNK = 30_000_000                                  # batas file halaman claude.ai 32 MiB
CAP = 250 * 2**20                                   # batas isi satu halaman claude.ai 256 MiB (sisakan ruang)
LOK_PATH = os.path.join(REPO, "ANIMASI", "arsip_lokasi.json")
LOK = json.load(open(LOK_PATH))
import shutil
if os.path.isdir(SITE): shutil.rmtree(SITE)
def site_file(key, src, name):
    dst = os.path.join(SITE, key, name); os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy(src, dst); return name
ARSIP_CACHE = os.path.join(os.environ.get("ARSIP_CACHE", "/tmp/claude-0/s/168649344305/scratchpad/arsip_kecil"))
def versi_arsip(src):
    """Video di atas batas file halaman (30 MB) dipadatkan menjadi SATU file (resolusi sama, encode 2 lintasan)
    supaya bisa diputar langsung dan diunduh utuh. Master HD di DAFTAR-VIDEO tidak diubah."""
    if os.path.getsize(src) <= CHUNK: return src
    import hashlib
    h = hashlib.sha1(open(src, "rb").read()).hexdigest()[:16]
    os.makedirs(ARSIP_CACHE, exist_ok=True); out = os.path.join(ARSIP_CACHE, h + ".mp4")
    if os.path.exists(out): return out
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    vb = int((28.5e6 * 8 / dur - 130e3) / 1000)
    log = os.path.join(ARSIP_CACHE, h + "_2pass")
    base = ["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{vb}k", "-maxrate", f"{int(vb*1.6)}k", "-bufsize", f"{vb*2}k",
            "-pix_fmt", "yuv420p", "-passlogfile", log]
    subprocess.run(base + ["-pass", "1", "-an", "-f", "mp4", "/dev/null"], check=True)
    subprocess.run(base + ["-pass", "2", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out + ".tmp.mp4"], check=True)
    os.replace(out + ".tmp.mp4", out)
    for f in glob.glob(log + "*"): os.remove(f)
    assert os.path.getsize(out) <= 32 * 2**20, (src, os.path.getsize(out))
    return out
def site_video(key, src, no):
    return [site_file(key, versi_arsip(src), f"v/{no:02d}.mp4")]
def cover_local(hk, c):
    name = f"c/{os.path.basename(c)}"
    for k in {"utama", hk}: site_file(k, c, name)
    return name
def home_of(no, size):
    """Halaman tempat video disimpan; episode baru masuk jilid terakhir yang masih muat, atau jilid baru."""
    h = LOK["home"].get(str(no))
    if h: return h
    used = {}
    for n, k in LOK["home"].items():
        f = glob.glob(os.path.join(REPO, "DAFTAR-VIDEO", f"{int(n):02d}_*", "*.mp4"))
        used[k] = used.get(k, 0) + (os.path.getsize(f[0]) if f else 0)
    last = sorted([k for k in LOK["pages"] if k.startswith("jilid")], key=lambda k: int(k[5:]))[-1]
    if used.get(last, 0) + size + 15e6 > CAP:
        last = f"jilid{int(last[5:]) + 1}"; LOK["pages"][last] = {"title": f"Jilid {last[5:]}", "slug": "", "url": ""}
    LOK["home"][str(no)] = last
    json.dump(LOK, open(LOK_PATH, "w"), ensure_ascii=False, indent=2)
    return last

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
                      video=RAW + quote(rel(mp4)), file=os.path.basename(mp4),
                      home=(hk := home_of(no, os.path.getsize(mp4))), parts=site_video(hk, mp4, no),
                      covers=[dict(label=label(c), url=RAW + quote(rel(c)), file=os.path.basename(c),
                                   local=cover_local(hk, c)) for c in covers],
                      img=thumb(vert[0]) if vert else frame_thumb(mp4), caps=caps))
    items[-1]["mb"] = round(os.path.getsize(os.path.join(SITE, hk, items[-1]["parts"][0])) / 1e6, 1)   # ukuran file yang diunduh dari arsip
    print(f"{no:02d} {items[-1]['name'][:40]:40s} {w}x{h} {dur:5.1f}s {mb:5.1f}MB cover={len(covers)} caption={'+'.join(caps) or '-'}")

total = sum(i["dur"] for i in items)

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
.cap{-webkit-user-select:text;user-select:text;white-space:pre-wrap;font-size:14px;line-height:1.5;max-height:260px;overflow:auto;background:light-dark(#f7f2e6,#0a1813);border-radius:10px;padding:10px;border:1px solid var(--line)}
.tags{-webkit-user-select:all;user-select:all;font-size:14px;color:var(--gold);word-break:break-word}
.back{color:#d8e6dc;margin:0 0 6px}.back a{color:#e3bd6d}
a.b small{font-weight:400;opacity:.8}
.ok{color:#2f9e6a;font-size:14px;min-height:18px;font-weight:600}
.manual textarea{width:100%;font:14px/1.5 inherit;border-radius:10px;padding:10px;border:2px solid #e3bd6d;background:light-dark(#fff,#0a1813);color:inherit;-webkit-user-select:text;user-select:text}
.where{position:absolute;left:50%;top:calc(50% + 48px);transform:translateX(-50%);white-space:nowrap;font-size:13px;color:#fff;background:rgba(7,19,15,.78);padding:3px 10px;border-radius:999px}
a.play{display:grid;place-items:center;text-decoration:none}
.play{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:72px;height:72px;border-radius:50%;border:2px solid #e3bd6d;background:rgba(7,19,15,.72);color:#e3bd6d;font-size:28px;cursor:pointer}
.cov video{width:100%;height:100%;display:block;background:#000}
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
<footer><div class="wrap"><p id="mode">Memeriksa cara unduh…</p>Arsip ini diperbarui setiap kali video baru dibuat. Diperbarui: __DATE__.</div></footer>
<script>
{
const V = __DATA__, HERE = __HERE__, URLS = __URLS__, TITLES = __TITLES__;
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
  const langs = Object.keys(v.caps);
  return `<article class="card" id="ep${String(v.no).padStart(2, "0")}" data-no="${v.no}">
  <div class="cov"><img loading="lazy" src="${v.img}" alt="Cover ${esc(v.name)}"><span class="no">${String(v.no).padStart(2, "0")}</span>
    ${v.home !== HERE && URLS[v.home]
      ? `<a class="play" href="${esc(URLS[v.home])}#ep${String(v.no).padStart(2, "0")}" target="_blank" rel="noopener" aria-label="Putar ${esc(v.name)} di ${esc(TITLES[v.home])}">▶</a><span class="where">Putar &amp; unduh di ${esc(TITLES[v.home])}</span>`
      : `<button class="play" data-play aria-label="Putar ${esc(v.name)}">▶</button>`}</div>
  <div class="body">
    <div class="ser">${esc(v.series)}</div>
    <h2>${esc(v.name)}</h2>
    ${langs[0] && v.caps[langs[0]].title ? `<p class="en">${esc(v.caps[langs[0]].title)}</p>` : ""}
    <div class="meta">${mm(v.dur)} · ${v.w}×${v.h} · ${v.mb} MB</div>
    <div class="acts">
      ${v.home !== HERE && URLS[v.home]
        ? `<a class="b p" href="${esc(URLS[v.home])}#ep${String(v.no).padStart(2, "0")}" target="_blank" rel="noopener">⬇ Unduh video HD <small>(${esc(TITLES[v.home])})</small></a>`
        : `<a class="b p" data-dl="video" href="${esc(v.video)}" target="_blank" rel="noopener">⬇ Unduh video HD</a>`}
      ${v.covers.map((c, i) => `<a class="b s" data-dl="cover" data-i="${i}" href="${esc(c.url)}" target="_blank" rel="noopener">⬇ ${esc(c.label)}</a>`).join("")}
      ${langs.length ? `<button class="b s" data-dl="caption">⬇ Caption (.txt)</button>` : ""}
    </div>
    <div class="ok st" aria-live="polite"></div>
    ${langs.length ? `<details open><summary>Judul, caption &amp; hashtag</summary>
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
  <div class="ok cp" aria-live="polite"></div>
  <div class="manual" hidden><textarea readonly rows="6" aria-label="Teks untuk disalin"></textarea></div>`;
};
const capText = (c) => [c.title && "TITLE\\n" + c.title, c.alts && c.alts.length && "ALTERNATIVE TITLES\\n" + c.alts.map(a => "- " + a).join("\\n"), "CAPTION\\n" + c.caption, c.tags && "HASHTAGS\\n" + c.tags].filter(Boolean).join("\\n\\n\\n") + "\\n";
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
const say = (el, sel, t, keep) => { const m = el.querySelector(sel); m.textContent = t; if (!keep) setTimeout(() => { if (m.textContent === t) m.textContent = ""; }, 4000); };
const copy = async (text, btn) => {
  const el = btn.closest(".card") || document.body;
  let ok = false;
  try { await navigator.clipboard.writeText(text); ok = true; } catch (e) {
    const t = document.createElement("textarea"); t.value = text; t.setAttribute("readonly", "");
    t.style.cssText = "position:fixed;top:0;left:0;width:2px;height:2px;opacity:0";
    document.body.appendChild(t); t.focus(); t.select(); t.setSelectionRange(0, text.length);
    try { ok = document.execCommand("copy"); } catch (e2) {} t.remove();
  }
  const box = el.querySelector(".manual");
  if (ok) { if (box) box.hidden = true; say(el, ".cp", "Tersalin ✓"); return; }
  // aplikasi menolak menyalin otomatis: tampilkan teksnya sudah terpilih, tinggal tekan Salin
  if (box) {
    box.hidden = false; const ta = box.querySelector("textarea"); ta.value = text;
    ta.focus(); ta.select(); ta.setSelectionRange(0, text.length);
    say(el, ".cp", "Teks sudah dipilih di kotak bawah — tekan lama lalu pilih Salin.", true);
  }
};
// unduhan langsung di halaman claude.ai; di luar itu tombol membuka file di GitHub
let DL = null;
const mode = document.getElementById("mode");
mode.textContent = "Tombol unduh membuka file HD di GitHub.";
(window.claude?.use ? window.claude.use("downloads") : Promise.resolve(null)).then(d => {
  DL = d;
  if (d) { mode.textContent = "Tombol unduh menyimpan file HD langsung ke perangkat Anda."; render(); jump(); }
}).catch(() => {});
const fetchParts = async (v, el) => {
  const blobs = []; let got = 0; const total = v.mb * 1e6;
  for (const p of v.parts) {
    const r = await fetch(p); if (!r.ok) throw new Error("HTTP " + r.status);
    const rd = r.body.getReader(), chunks = [];
    for (;;) { const {done, value} = await rd.read(); if (done) break; chunks.push(value); got += value.length;
      say(el, ".st", `Mengambil video… ${Math.min(99, Math.round(got / total * 100))}%`, true); }
    blobs.push(new Blob(chunks));
  }
  return new Blob(blobs, {type: "video/mp4"});
};
const cache = {};
const save = async (el, filename, getData) => {
  try {
    const data = await getData();
    say(el, ".st", "Konfirmasi penyimpanan…", true);
    await DL.save({filename, data});
    say(el, ".st", "Tersimpan ✓");
  } catch (e) {
    const c = e && e.code;
    say(el, ".st", c === "declined" ? "Dibatalkan." : c === "host_unavailable" ? "Aplikasi ini belum bisa menyimpan file. Buka arsip di browser atau komputer." : c === "rate_limited" ? "Tunggu sebentar lalu coba lagi." : "Gagal mengunduh: " + (e && (e.message || c) || "coba lagi"), c === "host_unavailable");
  }
};
grid.addEventListener("click", e => {
  const b = e.target.closest("button, a[data-dl]"); if (!b) return;
  const el = b.closest(".card"), v = V.find(x => x.no == el.dataset.no), box = el.querySelector(".capbox");
  if (b.dataset.lang) { el.querySelectorAll(".tabs button").forEach(x => x.setAttribute("aria-pressed", x === b)); box.dataset.lang = b.dataset.lang; box.innerHTML = capbox(v, b.dataset.lang); return; }
  if (b.dataset.copy) {
    const c = v.caps[box.dataset.lang];
    copy({title: c.title, caption: c.caption, tags: c.tags, all: c.caption + (c.tags ? "\\n\\n" + c.tags : "")}[b.dataset.copy], b);
    return;
  }
  if (b.hasAttribute("data-play")) {
    if (v.home !== HERE) { say(el, ".st", "Video belum tersedia di halaman ini."); return; }
    const cov = el.querySelector(".cov"), vid = document.createElement("video");
    vid.controls = true; vid.playsInline = true; vid.autoplay = true;
    cov.replaceChildren(vid);
    vid.onerror = () => say(el, ".st", "Video gagal diputar. Coba muat ulang halaman.", true);
    if (v.parts.length === 1) { vid.src = v.parts[0]; vid.play?.().catch(() => {}); }
    else { say(el, ".st", "Memuat video…", true); (cache[v.no] ||= fetchParts(v, el)).then(bl => { vid.src = URL.createObjectURL(bl); say(el, ".st", ""); }).catch(() => say(el, ".st", "Video tidak bisa dimuat di sini.")); }
    return;
  }
  const kind = b.dataset.dl; if (!kind) return;
  if (kind === "caption") {
    const lang = box ? box.dataset.lang : Object.keys(v.caps)[0], c = v.caps[lang];
    const name = String(v.no).padStart(2, "0") + "_caption_" + lang + ".txt";
    if (DL) save(el, name, async () => capText(c));
    else copy(capText(c), b);
    return;
  }
  if (!DL) return;                       // biarkan tautan GitHub terbuka
  e.preventDefault();
  if (kind === "video") save(el, v.file, () => (cache[v.no] ||= fetchParts(v, el)));
  else { const c = v.covers[+b.dataset.i]; save(el, c.file, async () => { const r = await fetch(c.local); if (!r.ok) throw new Error("HTTP " + r.status); return r.blob(); }); }
});
chips.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; cur = b.dataset.s; try { localStorage.setItem("arsip-seri", cur); } catch (e) {} drawChips(); render(); });
q.addEventListener("input", render);
const jump = () => { const t = location.hash && document.getElementById(location.hash.slice(1)); if (t) { t.scrollIntoView({block: "start"}); t.style.outline = "3px solid #e3bd6d"; } };
addEventListener("hashchange", jump);
drawChips(); render(); jump();
}
</script>
</body>
</html>
"""
import datetime
URLS = {k: v["url"] for k, v in LOK["pages"].items() if v.get("url")}
TITLES = {k: v["title"] for k, v in LOK["pages"].items()}
def build(key):
    its = items if key == "utama" else [i for i in items if i["home"] == key]
    data = json.dumps(its, ensure_ascii=False).replace("</", "<\\/")
    pg = PAGE.replace("__DATA__", data).replace("__DATE__", datetime.date.today().strftime("%d-%m-%Y"))
    pg = pg.replace("__HERE__", json.dumps(key)).replace("__URLS__", json.dumps(URLS)).replace("__TITLES__", json.dumps(TITLES, ensure_ascii=False))
    if key != "utama":
        nos = [i["no"] for i in its]
        rng = f"{min(nos):02d}–{max(nos):02d}" if nos else ""
        pg = pg.replace("<title>Arsip video alurziyadahku</title>", f"<title>Arsip video alurziyadahku – {TITLES[key]}</title>")
        pg = pg.replace("<h1>Arsip video @alurziyadahku</h1>", f"<h1>Arsip video @alurziyadahku · {TITLES[key]}</h1><p class=\"back\">Penyimpanan video {', '.join(f'{n:02d}' for n in nos)}. " + (f"<a href=\"{URLS['utama']}\" target=\"_blank\" rel=\"noopener\">Kembali ke arsip utama</a>" if URLS.get("utama") else "") + "</p>")
    os.makedirs(os.path.join(SITE, key), exist_ok=True)
    open(os.path.join(SITE, key, "index.html"), "w", encoding="utf-8").write(pg)
    return pg
for key in LOK["pages"]:
    pg = build(key)
    if key == "utama": open(OUT, "w", encoding="utf-8").write(pg)
    size = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(os.path.join(SITE, key)) for f in fs)
    print(f"halaman {key:7s}: {size/2**20:6.1f} MiB {'(TERLALU BESAR!)' if size > 256*2**20 else ''} slug={LOK['pages'][key]['slug'] or '(belum dibuat)'}")
print(f"ARSIP.html: {len(items)} video, {total/60:.0f} menit, {os.path.getsize(OUT)/1e6:.2f} MB")
