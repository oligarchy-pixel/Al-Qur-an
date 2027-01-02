"""Alat umum dubbing suara AI bahasa Melayu (Malaysia) ke video yang sudah jadi, tanpa render ulang gambar.

dub(mp4, lines, out)  lines = [(t_mula, t_akhir_maks, teks), ...]
- suara latar asli disimpan sekali di <folder>/_skrip/suara_latar.m4a lalu selalu dipakai sebagai dasar
  (jadi dubbing bisa diulang tanpa menumpuk suara);
- setiap baris dibuat dengan edge-tts (ms-MY-OsmanNeural), dipercepat otomatis bila tidak muat di slotnya;
- suara latar dikecilkan (ducking) saat narasi berbunyi; hasil akhir dinormalisasi -14 LUFS.
"""
import os, ssl, sys, json, math, asyncio, hashlib, subprocess, wave, shutil
import numpy as np

VOICE = os.environ.get("DUB_VOICE", "ms-MY-OsmanNeural")
SR = 48000
CACHE = os.environ.get("DUB_CACHE", "/tmp/claude-0/s/168649344305/scratchpad/tts/cache")
os.makedirs(CACHE, exist_ok=True)

def _tts(text, out, rate):
    import edge_tts, edge_tts.network as net, edge_tts.communicate as com
    ctx = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt") if os.path.exists("/root/.ccr/ca-bundle.crt") else None
    if ctx: net.SSL_CTX = ctx; com.SSL_CTX = ctx
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    async def go():
        await edge_tts.Communicate(text, VOICE, rate=f"{rate:+d}%", proxy=proxy).save(out)
    for k in range(5):
        try:
            asyncio.run(go())
            if os.path.getsize(out) > 1000: return
        except Exception as e:
            err = e
        import time; time.sleep(2 * (k + 1))
    raise RuntimeError(f"TTS gagal: {text[:40]}… ({err if 'err' in dir() else ''})")

def read_audio(path):
    tmp = path + ".f32"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", tmp], check=True)
    a = np.fromfile(tmp, np.float32); os.remove(tmp); return a.astype(np.float64)

def speech(text, max_dur):
    """Klip narasi (array), dipercepat bila perlu agar <= max_dur (maks +40%)."""
    rate = 0
    while True:
        key = hashlib.sha1(f"{VOICE}|{rate}|{text}".encode()).hexdigest()[:16]
        mp3 = os.path.join(CACHE, key + ".mp3")
        if not os.path.exists(mp3): _tts(text, mp3, rate)
        a = read_audio(mp3)
        nz = np.where(np.abs(a) > 0.01)[0]
        a = a[max(0, nz[0] - 480): nz[-1] + 2400] if len(nz) else a   # buang senyap di awal/akhir
        d = len(a) / SR
        if d <= max_dur or rate >= 40: return a, rate
        rate = min(40, rate + max(4, int(math.ceil((d / max_dur - 1) * 100)) + 2))

def smooth(x, win):
    """Rata-rata bergerak O(N) dengan jumlah kumulatif (hasil sama dengan konvolusi 'same')."""
    c = np.concatenate([[0.0], np.cumsum(x)])
    h = win // 2; i = np.arange(len(x))
    lo = np.clip(i - h, 0, len(x)); hi = np.clip(i - h + win, 0, len(x))
    return (c[hi] - c[lo]) / win

def dub(mp4, lines, out=None, bed_gain=1.0, duck=0.3, voice_rms=0.11, report=True, bed_rms_db=None):
    out = out or mp4
    folder = os.path.dirname(mp4)
    bed_path = os.path.join(folder, "_skrip", "suara_latar.m4a")
    os.makedirs(os.path.dirname(bed_path), exist_ok=True)
    if not os.path.exists(bed_path):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vn", "-c:a", "copy", bed_path], check=True)
    bed = read_audio(bed_path) * bed_gain
    if bed_rms_db is not None:   # setel volume latar ke tingkat RMS tertentu (dBFS)
        bed *= 10 ** (bed_rms_db / 20) / (np.sqrt(np.mean(bed ** 2)) + 1e-9)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4],
                               capture_output=True, text=True).stdout)
    n = int(dur * SR)
    bed = np.pad(bed, (0, max(0, n - len(bed))))[:n]
    vo = np.zeros(n); prev_end = 0.0; log = []
    for t0, t1, text in lines:
        if not text: continue
        start = max(t0, prev_end + 0.12)
        clip, rate = speech(text, max(0.6, t1 - start))
        clip = clip / (np.sqrt(np.mean(clip[np.abs(clip) > 0.01] ** 2)) + 1e-9) * voice_rms
        i = int(start * SR); j = min(n, i + len(clip))
        vo[i:j] += clip[: j - i]
        end = start + len(clip) / SR; prev_end = end
        log.append((t0, start, end, t1, rate, text))
        if report:
            flag = " LEWAT" if end > t1 + 0.05 else ""
            print(f"  {start:6.2f}-{end:6.2f} (slot s/d {t1:6.2f}) laju {rate:+3d}%{flag}  {text[:60]}")
    env = smooth((np.abs(vo) > 0.004).astype(float), int(0.25 * SR))
    env = np.clip(smooth(env, int(0.15 * SR)) * 1.6, 0, 1)
    mix = bed * (1 - (1 - duck) * env) + vo
    wav = os.path.join(CACHE, "mix_%d.wav" % os.getpid())
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix / max(1.0, np.abs(mix).max() / 0.98), -1, 1) * 32767).astype(np.int16).tobytes())
    tmp = out + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", "-shortest", tmp], check=True)
    os.replace(tmp, out); os.remove(wav)
    return log
