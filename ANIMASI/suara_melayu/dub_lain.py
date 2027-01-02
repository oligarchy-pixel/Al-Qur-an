"""Dubbing suara AI bahasa Melayu untuk video 05, 06 dan 08.  Pakai: python3 dub_lain.py 05 06 08"""
import os, sys, glob, re, ast
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dub import dub
import naskah_lain as K

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def mp4(n): return glob.glob(os.path.join(REPO, "DAFTAR-VIDEO", f"{n:02d}_*", f"{n:02d}_*.mp4"))[0]

def load_list(path, name):
    """Ambil list data (ANGELS / ITEMS) dari render.py tanpa menjalankan skripnya."""
    src = open(path, encoding="utf-8").read()
    m = re.search(rf"^{name} = \[", src, re.M); i = m.end() - 1; depth = 0
    for j in range(i, len(src)):
        depth += src[j] == "["; depth -= src[j] == "]"
        if depth == 0: break
    return ast.literal_eval(src[i:j + 1])

def lines05():
    ang = load_list(os.path.join(os.path.dirname(mp4(5)), "_skrip", "render.py"), "ANGELS")
    durs = [min(9.0, max(6.0, 3.2 + len(a[3]) / 40.0)) for a in ang]
    t = 6.0; L = [(0.3, 6.0, K.V05_INTRO)]
    for (nm, task), d in zip(K.ANGELS_MS, durs):
        L.append((t + 0.3, t + d - 0.1, nm + " " + task)); t += d
    L.append((t + 0.4, t + 8.6, K.V05_OUTRO))
    return L

def lines06():
    items = load_list(os.path.join(os.path.dirname(mp4(6)), "_skrip", "render.py"), "ITEMS")
    def _dur(it):
        d = 2.4
        if it[2]: d += 0.5
        if it[3]: d = max(d, 2.2 + len(it[3]) / 30.0)
        return d
    durs = [_dur(it) for it in items]; durs[0] += 1.2
    t = 18.0; L = [(0.3, 6.9, K.V06_HOOK), (7.3, 17.9, K.V06_FAM)]
    for txt, d in zip(K.ITEMS_MS, durs):
        L.append((t + 0.15, t + d - 0.05, txt)); t += d
    L.append((t + 0.4, t + 8.6, K.V06_OUTRO))
    return L

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n = int(a); print(f"== {n:02d}")
        dub(mp4(n), {5: lines05, 6: lines06, 8: lambda: K.V08}[n](), bed_rms_db={5: None, 6: None, 8: -27}[n])
