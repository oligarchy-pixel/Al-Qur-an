"""Dubbing suara AI bahasa Melayu untuk seri Perjalanan Akhirat: 01, 02, 03, 04, 07.
02/03/04/07 memerlukan suara latar tanpa voice-over dahulu:  python3 latar_tanpa_vo.py 02 03 04 07
Pakai: python3 dub_akhirat.py 01 02 03 04 07"""
import os, sys, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dub import dub
from dub_lain import load_list, mp4
import naskah_akhirat as K

def dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

def lines01():
    blocks = load_list(os.path.join(os.path.dirname(mp4(1)), "_skrip", "render.py"), "BLOCKS")
    assert len(blocks) == len(K.V01_BLOCKS)
    return [(b[0] / 1.3, b[1] / 1.3 + 0.3, txt) for b, txt in zip(blocks, K.V01_BLOCKS)]

def seg(lines, n, total):
    L = [(a + 0.15, b - 0.05, t) for a, b, t in lines]
    d = dur(mp4(n))
    if d > total + 2: L.append((total + 0.4, d - 0.3, K.ENDCARD))   # end card
    return L

PLAN = {1: (lines01, -27), 2: (lambda: seg(K.V02, 2, 110.6), -27), 3: (lambda: seg(K.V03, 3, 50.76), -27),
        4: (lambda: seg(K.V04, 4, 97.56), -27), 7: (lambda: seg(K.V07, 7, 106.8), -27)}

if __name__ == "__main__":
    for a in sys.argv[1:]:
        n = int(a); fn, lvl = PLAN[n]
        if n != 1 and not os.path.exists(os.path.join(os.path.dirname(mp4(n)), "_skrip", "suara_latar.m4a")):
            sys.exit(f"{n:02d}: jalankan latar_tanpa_vo.py dahulu")
        print(f"== {n:02d}"); dub(mp4(n), fn(), bed_rms_db=lvl)
