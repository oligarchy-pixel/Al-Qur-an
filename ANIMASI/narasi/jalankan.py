"""Narasi AI bahasa Inggeris + subtitle Melayu mengetik untuk semua video DAFTAR-VIDEO.
Pakai:  python3 jalankan.py 1 5 6 8 9-33        (nombor atau julat)
        python3 jalankan.py semua
        python3 jalankan.py --audio semua   (audio sahaja: latar dibersihkan, gambar & subtitle tidak diubah)
02, 03, 04, 07 sudah ada voice-over Inggeris asal: hanya subtitle Melayu dibakar (audio tidak diubah).
Episode baru seri sahabat: isi kunci `narasi` dalam ANIMASI/seri/episodes.py (lihat NARASI.md); batch.py memanggil modul ini."""
import os, sys, glob, json, re, ast
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from inti import narasikan, burn_subtitle, latar_bersih, campur, tulis_wav, ganti_audio, read_audio, bersih_suara, SR, LATAR_DB
import ms_seri, en_seri, ms_lain, en_lain, ms_akhirat, ms_vo_asli

REPO = os.path.dirname(os.path.dirname(HERE))
VO_ASLI = {2: 130, 3: 330, 4: 330, 7: 330}          # video dengan voice-over asal -> jarak bawah subtitle
ASLI_SHA_COMMIT = "8a9346e"                          # commit terakhir sebelum video diubah (gambar & suara asal)

def mp4(n): return glob.glob(os.path.join(REPO, "DAFTAR-VIDEO", f"{n:02d}_*", f"{n:02d}_*.mp4"))[0]

def load_list(path, name):
    src = open(path, encoding="utf-8").read()
    m = re.search(rf"^{name} = \[", src, re.M); i = m.end() - 1; depth = 0
    for j in range(i, len(src)):
        depth += src[j] == "["; depth -= src[j] == "]"
        if depth == 0: break
    return ast.literal_eval(src[i:j + 1])

# ---------------------------------------------------------------- seri kisah sahabat (templat 63,2 s)
T_HOOK, T_TITLE, T_SC, T_Q, T_L, T_END = 3.2, 5.0, 7.2, 10.0, 4.0, 5.0
S0 = T_HOOK + T_TITLE; QS = S0 + 5 * T_SC; LS = QS + T_Q; ES = LS + T_L

def teks_seri(n):
    """(en, ms) untuk setiap slot: dari episodes.py (kunci `narasi`) bila ada, jika tidak dari en_seri/ms_seri."""
    sys.path.insert(0, os.path.join(REPO, "ANIMASI", "seri"))
    from episodes import EPISODES
    ep = next((e for e in EPISODES if e["no"] == n), None)
    if ep and "narasi" in ep:
        z = ep["narasi"]; return [z["h"], z["t"], *z["s"], z["q"], z["l"], z.get("e", (en_seri.END, ms_seri.END))]
    e, m = en_seri.N[n], ms_seri.N[n]
    return [(e["h"], m["h"]), (e["t"], m["t"]), *zip(e["s"], m["s"]), (e["q"], m["q"]), (e["l"], m["l"]), (en_seri.END, ms_seri.END)]

def lines_seri(n):
    slots = [(0.15, T_HOOK + 0.1), (T_HOOK + 0.25, S0 - 0.1)]
    slots += [(S0 + i * T_SC + 0.35, S0 + (i + 1) * T_SC - 0.1) for i in range(5)]
    slots += [(QS + 0.4, LS - 0.15), (LS + 0.2, ES - 0.1), (ES + 0.3, ES + T_END - 0.2)]
    return [(a, b, en, ms) for (a, b), (en, ms) in zip(slots, teks_seri(n))]

# ---------------------------------------------------------------- video lain
def lines08():
    assert len(ms_lain.V08) == len(en_lain.V08)
    return [(a, b, en, ms) for (a, b, ms), en in zip(ms_lain.V08, en_lain.V08)]

def lines05():
    ang = load_list(os.path.join(os.path.dirname(mp4(5)), "_skrip", "render.py"), "ANGELS")
    durs = [min(9.0, max(6.0, 3.2 + len(a[3]) / 40.0)) for a in ang]
    t = 6.0; L = [(0.3, 6.0, en_lain.V05_INTRO, ms_lain.V05_INTRO)]
    for (en_n, en_t), (ms_n, ms_t), d in zip(en_lain.ANGELS_EN, ms_lain.ANGELS_MS, durs):
        L.append((t + 0.3, t + d - 0.1, f"{en_n} {en_t}", f"{ms_n} {ms_t}")); t += d
    return L + [(t + 0.4, t + 8.6, en_lain.V05_OUTRO, ms_lain.V05_OUTRO)]

def lines06():
    items = load_list(os.path.join(os.path.dirname(mp4(6)), "_skrip", "render.py"), "ITEMS")
    def _dur(it):
        d = 2.4 + (0.5 if it[2] else 0)
        return max(d, 2.2 + len(it[3]) / 30.0) if it[3] else d
    durs = [_dur(it) for it in items]; durs[0] += 1.2
    t = 18.0; L = [(0.3, 6.9, en_lain.V06_HOOK, ms_lain.V06_HOOK), (7.3, 17.9, en_lain.V06_FAM, ms_lain.V06_FAM)]
    for en, ms, d in zip(en_lain.ITEMS_EN, ms_lain.ITEMS_MS, durs):
        L.append((t + 0.15, t + d - 0.05, en, ms)); t += d
    return L + [(t + 0.4, t + 8.6, en_lain.V06_OUTRO, ms_lain.V06_OUTRO)]

def lines01():
    blocks = load_list(os.path.join(os.path.dirname(mp4(1)), "_skrip", "render.py"), "BLOCKS")
    return [(b[0] / 1.3, b[1] / 1.3 + 0.3, en, ms) for b, en, ms in zip(blocks, en_lain.V01_BLOCKS, ms_akhirat.V01_BLOCKS)]

# (fungsi baris, jarak bawah subtitle, kotak gelap di belakang teks untuk latar terang)
PLAN = {1: (lines01, 130, False), 5: (lines05, 130, False), 6: (lines06, 130, False), 8: (lines08, 120, True)}

def vo_asli(n):
    """Subtitle sahaja untuk voice-over asal; waktu daripada transkripsi voice-over (waktu_vo_asli.json)."""
    k = f"{n:02d}"; W = json.load(open(os.path.join(HERE, "waktu_vo_asli.json")))[k]
    subs = ms_vo_asli.SUB[k]; assert len(W) == len(subs)
    path = mp4(n); sk = os.path.join(os.path.dirname(path), "_skrip"); shaf = os.path.join(sk, "video_asli.sha")
    if not os.path.exists(shaf):   # rujuk video asal dalam sejarah git
        rel = os.path.relpath(path, REPO)
        sha = os.popen(f"git -C {REPO} rev-parse {ASLI_SHA_COMMIT}:{rel}").read().strip()
        open(shaf, "w").write(sha + "\n")
    from inti import _video_asli
    import shutil
    shutil.copy(_video_asli(path), path)              # mula daripada video asal supaya subtitle tidak bertindih
    burn_subtitle(path, [(a, b, t) for (a, b, _), t in zip(W, subs)], VO_ASLI[n], False)

VO_FILE = {2: "8f432c42", 3: "0ba3d274", 4: "693f7f68", 7: "1b66721d"}   # voice-over Inggeris asal (muat naik pengguna)
UPLOADS = "/root/.claude/uploads/06fbf1ed-987f-5f23-8ee6-ea05fd4d4a70"

def vo_asli_audio(n, voice_rms=0.11):
    from sfx import sfx_lain
    """Campur semula voice-over asal dengan latar yang dibersihkan (tanpa dengung, efek bunyi direndahkan)."""
    import subprocess, numpy as np
    path = mp4(n); sk = os.path.join(os.path.dirname(path), "_skrip")
    if LATAR_DB is not None and not os.path.exists(os.path.join(sk, "suara_latar.m4a")):
        subprocess.run([sys.executable, os.path.join(HERE, "latar_tanpa_vo.py"), f"{n:02d}"], check=True)
    vo_path = os.path.join(UPLOADS, [f for f in os.listdir(UPLOADS) if f.startswith(VO_FILE[n])][0])
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                               capture_output=True, text=True).stdout)
    N = int(dur * SR); vo = read_audio(vo_path); vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]
    vo = vo / (np.sqrt(np.mean(vo[np.abs(vo) > 0.01] ** 2)) + 1e-9) * voice_rms
    fx = sfx_lain(n, dur); fx = np.pad(fx, (0, max(0, N - len(fx))))[:N]
    ganti_audio(path, tulis_wav(campur(latar_bersih(os.path.join(sk, "suara_latar.m4a"), N, LATAR_DB) + fx, bersih_suara(vo, kuat=True), duck=0.35)))

def jalankan_audio(n):
    """Perbaiki audio sahaja (gambar & subtitle dikekalkan)."""
    print(f"== audio {n:02d} {os.path.basename(mp4(n))}", flush=True)
    if n in VO_ASLI: vo_asli_audio(n); return 0
    return narasikan(mp4(n), *rencana(n)[:1], hanya_audio=True, report=False, sfx=sfx_untuk(n))[1]

def rencana(n):
    fn, mv, kotak = PLAN.get(n, (lambda: lines_seri(n), 120, True))
    return fn(), mv, kotak

def sfx_untuk(n):
    """Efek suara lembut yang sesuai episode (sfx.py)."""
    from sfx import sfx_seri, sfx_lain
    if n in PLAN: ls = PLAN[n][0](); return lambda dur: sfx_lain(n, dur, ls)
    return lambda dur: sfx_seri(n, dur)

def jalankan(n):
    print(f"== {n:02d} {os.path.basename(mp4(n))}", flush=True)
    if n in VO_ASLI: vo_asli(n); return 0
    fn, mv, kotak = PLAN.get(n, (lambda: lines_seri(n), 120, True))
    cues, lewat = narasikan(mp4(n), fn(), margin_v=mv, kotak=kotak, sfx=sfx_untuk(n))
    return lewat

def nombor(args):
    if args == ["semua"]: return [int(os.path.basename(p)[:2]) for p in sorted(glob.glob(os.path.join(REPO, "DAFTAR-VIDEO", "[0-9][0-9]_*")))]
    out = []
    for a in args:
        if "-" in a: x, y = map(int, a.split("-")); out += list(range(x, y + 1))
        else: out.append(int(a))
    return out

if __name__ == "__main__":
    tot = 0; a = sys.argv[1:]
    f = jalankan_audio if a and a[0] == "--audio" else jalankan
    for n in nombor([x for x in a if x != "--audio"]): tot += f(n)
    print(f"SELESAI, baris melebihi slot: {tot}", flush=True)
