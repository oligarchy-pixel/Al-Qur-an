"""Dubbing suara AI bahasa Melayu untuk seri Kisah Para Sahabat (09-33).
Pakai:  python3 dub_seri.py 9 33   (atau satu nomor)"""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dub import dub
from naskah_seri import N, END

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T_HOOK, T_TITLE, T_SC, T_Q, T_L, T_END = 3.2, 5.0, 7.2, 10.0, 4.0, 5.0
S0 = T_HOOK + T_TITLE; QS = S0 + 5 * T_SC; LS = QS + T_Q; ES = LS + T_L

def lines_for(n):
    e = N[n]
    L = [(0.15, T_HOOK + 0.1, e["h"]), (T_HOOK + 0.25, S0 - 0.1, e["t"])]
    for i, s in enumerate(e["s"]):
        L.append((S0 + i * T_SC + 0.35, S0 + (i + 1) * T_SC - 0.1, s))
    L += [(QS + 0.4, LS - 0.15, e["q"]), (LS + 0.2, ES - 0.1, e["l"]), (ES + 0.3, ES + T_END - 0.2, END)]
    return L

if __name__ == "__main__":
    a = int(sys.argv[1]); b = int(sys.argv[2]) if len(sys.argv) > 2 else a
    for n in range(a, b + 1):
        mp4 = glob.glob(os.path.join(REPO, "DAFTAR-VIDEO", f"{n:02d}_*", f"{n:02d}_*.mp4"))[0]
        print(f"== {n:02d} {os.path.basename(mp4)}")
        dub(mp4, lines_for(n))
