"""Buat ulang suara latar (musik + efek) video 02/03/04/07 tanpa voice-over bahasa Inggris.
Menjalankan make_audio() dari render.py asli dengan voice-over diganti senyap, lalu menyambung bagian
end card (setelah TOTAL) dari audio video yang sekarang. Hasil: <folder>/_skrip/suara_latar.m4a (dipakai untuk mencampur semula voice-over asal dengan latar yang dibersihkan)
Pakai: python3 latar_tanpa_vo.py 02 03 04 07"""
import os, sys, glob, wave, subprocess, importlib.util
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

SHIM = "/tmp/claude-0/s/168649344305/scratchpad/tts/shim"
def shim():
    """render.py lama saling mengimpor dengan nama lama (render_barzakh, render_ep2, ...): siapkan salinannya."""
    os.makedirs(SHIM, exist_ok=True)
    for name, no in (("render_barzakh", 1), ("render_ep2", 2), ("render_ep3", 3), ("render_ep4", 4)):
        src = glob.glob(os.path.join(REPO, "DAFTAR-VIDEO", f"{no:02d}_*", "_skrip", "render.py"))[0]
        open(os.path.join(SHIM, name + ".py"), "w").write(open(src).read())
    fonts = os.environ.get("ANIM_FONTS", "/tmp/claude-0/s/168649344305/scratchpad/fonts")
    if not os.path.exists(os.path.join(SHIM, "fonts")): os.symlink(fonts, os.path.join(SHIM, "fonts"))
    if SHIM not in sys.path: sys.path.insert(0, SHIM)

def build(n):
    shim()
    folder = glob.glob(os.path.join(REPO, "DAFTAR-VIDEO", f"{n:02d}_*"))[0]
    mp4 = glob.glob(os.path.join(folder, f"{n:02d}_*.mp4"))[0]
    src = os.path.join(folder, "_skrip", "render.py")
    src = os.path.join(SHIM, f"_r{n:02d}.py"); open(src, "w").write(open(os.path.join(folder, "_skrip", "render.py")).read())
    if not os.path.exists(os.path.join(os.path.dirname(src), "fonts")): pass
    spec = importlib.util.spec_from_file_location(f"render{n:02d}", src)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    os.makedirs(os.path.join(m.S, "out"), exist_ok=True)
    silent = os.path.join(m.S, "out", "senyap.wav")
    sr = 44100; total = float(m.TOTAL) + 1.0
    with wave.open(silent, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.zeros(int(total * sr), np.int16).tobytes())
    m.VO = silent
    bed = os.path.join(m.S, "out", "latar.wav"); m.make_audio(bed)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout)
    out = os.path.join(folder, "_skrip", "suara_latar.m4a")
    T = float(m.TOTAL)
    if dur > T + 0.3:   # sambung end card dari audio video sekarang
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", bed, "-ss", f"{T:.3f}", "-i", mp4,
                        "-filter_complex", f"[0:a]aformat=sample_rates=48000:channel_layouts=mono,atrim=0:{T:.3f}[a];[1:a]aformat=sample_rates=48000:channel_layouts=mono[b];[a][b]concat=n=2:v=0:a=1",
                        "-c:a", "aac", "-b:a", "192k", out], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", bed, "-c:a", "aac", "-b:a", "192k", out], check=True)
    for p in (silent, bed, os.path.join(m.S, "out", "vo44.wav")):
        if os.path.exists(p): os.remove(p)
    try: os.rmdir(os.path.join(m.S, "out"))
    except OSError: pass
    print(f"{n:02d}: suara latar tanpa voice-over -> {out} (TOTAL {T}, video {dur:.2f})")

if __name__ == "__main__":
    for a in sys.argv[1:]: build(int(a))
