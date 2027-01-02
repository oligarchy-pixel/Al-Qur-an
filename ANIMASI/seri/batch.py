"""Produksi berurutan seluruh episode seri, lalu arsipkan ke DAFTAR-VIDEO dan commit + push per episode.
Setiap episode otomatis mendapat: narasi AI bahasa Inggris + subtitle Melayu mengetik, cover 9:16, caption + hashtag EN,
poster daftar, dan ARSIP.html. Unggah ke halaman arsip claude.ai: lihat ANIMASI/narasi/NARASI.md."""
Pakai: python3 batch.py [nomor_awal] [nomor_akhir]"""
import os, re, sys, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from episodes import EPISODES

REPO = "/home/user/Al-Qur-an"
SCR = "/tmp/claude-0/s/168649344305/scratchpad/seri"
a = int(sys.argv[1]) if len(sys.argv) > 1 else 9
b = int(sys.argv[2]) if len(sys.argv) > 2 else 33

def slug(s): return re.sub(r"[^A-Za-z0-9]+", "-", s.replace("'", "")).strip("-")

for ep in EPISODES:
    n = ep["no"]
    if not (a <= n <= b): continue
    folder = os.path.join(REPO, "DAFTAR-VIDEO", f"{n:02d}_{slug(ep['title'])}")
    vid = os.path.join(folder, f"{n:02d}_{slug(ep['title']).replace('-', '_')}.mp4")
    if os.path.exists(vid): print("lewati", n, flush=True); continue
    print("mulai", n, ep["title"], ep["style"], flush=True)
    env = dict(os.environ, EP=str(n))
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "make.py"), "full"], env=env, check=True)
    out = os.path.join(SCR, f"ep{n:02d}")
    os.makedirs(folder, exist_ok=True)
    shutil.copy(os.path.join(out, "video.mp4"), vid)
    # narasi AI bahasa Inggeris + subtitle Melayu mengetik (wajib untuk setiap episode; lihat ANIMASI/narasi/NARASI.md)
    sys.path.insert(0, os.path.join(REPO, "ANIMASI", "narasi"))
    from jalankan import lines_seri, sfx_untuk
    from inti import narasikan
    _, lewat = narasikan(vid, lines_seri(n), margin_v=120, kotak=True, asli=os.path.join(out, "video.mp4"), sfx=sfx_untuk(n))
    if lewat: print(f"  perhatian: {lewat} baris narasi melebihi slot, pendekkan teksnya", flush=True)
    shutil.copy(os.path.join(out, "cover.png"), os.path.join(folder, f"{n:02d}_cover_9x16.png"))
    shutil.copy(os.path.join(out, "caption.txt"), os.path.join(folder, f"{n:02d}_caption_EN.txt"))
    os.makedirs(os.path.join(folder, "_skrip"), exist_ok=True)
    open(os.path.join(folder, "_skrip", "LIHAT_ANIMASI.txt"), "w").write(
        f"Dibuat dengan ANIMASI/seri/make.py (EP={n}), gaya visual: {ep['style']}. Data kisah di ANIMASI/seri/episodes.py.\n")
    # perbarui poster daftar & arsip satu file, lalu ikutkan dalam commit yang sama
    subprocess.run([sys.executable, os.path.join(REPO, "ANIMASI", "seri", "poster.py")], check=True)
    subprocess.run([sys.executable, os.path.join(REPO, "ANIMASI", "arsip.py")], check=True)
    subprocess.run(["git", "-C", REPO, "add", folder, os.path.join(REPO, "ARSIP.html"), os.path.join(REPO, "DAFTAR_VIDEO.png")], check=True)
    subprocess.run(["git", "-C", REPO, "commit", "-qm", f"Seri kisah sahabat: tambah {n:02d} {ep['title']} (gaya {ep['style']})\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_019tAwoDgDeCJuxDbbQtGirF"], check=True)
    for k in range(4):
        r = subprocess.run(["git", "-C", REPO, "push", "-q", "-u", "origin", "ccr-f3ae93c1-tp8z2u"])
        if r.returncode == 0: break
        subprocess.run(["sleep", str(2 ** (k + 1))])
    shutil.rmtree(out, ignore_errors=True)
    print("selesai", n, flush=True)
print("SEMUA SELESAI", flush=True)
