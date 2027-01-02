"""Inti narasi @alurziyadahku: suara AI bahasa Inggeris + subtitle bahasa Melayu beranimasi mengetik.

narasikan(mp4, lines, margin_v, kotak)   lines = [(t_mula, t_akhir_maks, teks_en, teks_ms), ...]
- suara latar asli disimpan sekali di <folder>/_skrip/suara_latar.m4a dan selalu dipakai sebagai dasar
  (jadi narasi boleh diulang tanpa menumpuk suara);
- suara: edge-tts en-US-ChristopherNeural (pria, berat, tenang; paling mirip voice-over Inggeris asal 02-07),
  dipercepat otomatis bila tidak muat dalam slotnya;
- subtitle Melayu muncul huruf demi huruf mengikut waktu suara sebenar, dibakar ke video dalam satu kali encode;
- latar dikecilkan (ducking) ketika narasi berbunyi, hasil akhir -14 LUFS.
burn_subtitle(mp4, cues, margin_v, kotak)  untuk video yang sudah bersuara (hanya subtitle, audio disalin).
"""
import os, ssl, math, asyncio, hashlib, subprocess, wave, shutil
import numpy as np

VOICE = os.environ.get("NARASI_VOICE", "en-US-ChristopherNeural")
BASE_RATE = int(os.environ.get("NARASI_RATE", "-6"))    # % ; voice-over asal agak perlahan
PITCH = os.environ.get("NARASI_PITCH", "-4Hz")
SR = 48000
CACHE = os.environ.get("NARASI_CACHE", "/tmp/claude-0/s/168649344305/scratchpad/tts/cache_en")
os.makedirs(CACHE, exist_ok=True)

# ---------------------------------------------------------------- suara
def _tts(text, out, rate):
    import edge_tts, edge_tts.network as net, edge_tts.communicate as com
    ca = "/root/.ccr/ca-bundle.crt"
    if os.path.exists(ca):
        ctx = ssl.create_default_context(cafile=ca); net.SSL_CTX = ctx; com.SSL_CTX = ctx
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    async def go():
        await edge_tts.Communicate(text, VOICE, rate=f"{rate:+d}%", pitch=PITCH, proxy=proxy).save(out)
    err = None
    for k in range(5):
        try:
            asyncio.run(go())
            if os.path.getsize(out) > 1000: return
        except Exception as e:
            err = e
        import time; time.sleep(2 * (k + 1))
    raise RuntimeError(f"TTS gagal: {text[:40]}… ({err})")

def read_audio(path):
    tmp = path + ".f32"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", tmp], check=True)
    a = np.fromfile(tmp, np.float32); os.remove(tmp); return a.astype(np.float64)

def speech(text, max_dur, max_rate=35):
    """Klip narasi, dipercepat bila perlu agar <= max_dur (laju maks BASE_RATE+max_rate)."""
    rate = BASE_RATE
    while True:
        key = hashlib.sha1(f"{VOICE}|{rate}|{PITCH}|{text}".encode()).hexdigest()[:16]
        mp3 = os.path.join(CACHE, key + ".mp3")
        if not os.path.exists(mp3): _tts(text, mp3, rate)
        a = read_audio(mp3)
        nz = np.where(np.abs(a) > 0.01)[0]
        a = a[max(0, nz[0] - 480): nz[-1] + 2400] if len(nz) else a
        d = len(a) / SR
        if d <= max_dur or rate >= BASE_RATE + max_rate: return a, rate
        rate = min(BASE_RATE + max_rate, rate + max(4, int(math.ceil((d / max_dur - 1) * 100)) + 2))

def smooth(x, win):
    c = np.concatenate([[0.0], np.cumsum(x)])
    h = win // 2; i = np.arange(len(x))
    lo = np.clip(i - h, 0, len(x)); hi = np.clip(i - h + win, 0, len(x))
    return (c[hi] - c[lo]) / win

# ---------------------------------------------------------------- subtitle mengetik
def _ts(t):
    t = max(0.0, t); return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

def _esc(s): return s.replace("\\", "\\\\").replace("{", "(").replace("}", ")")

def make_ass(cues, path, margin_v=130, kotak=False):
    """cues = [(mula, akhir_ucapan, teks_ms)]. Huruf muncul satu demi satu sepanjang ucapan; baris tidak bergeser
    kerana sisa teks sudah diletakkan tetapi disembunyikan. kotak=True: kotak gelap lut sinar di belakang teks
    (untuk latar terang) yang tumbuh bersama teks."""
    if kotak:
        style = f"Style: Sub,Inter SemiBold,48,&H00FFFFFF,&H00FFFFFF,&H64000000,&H64000000,0,0,0,0,100,100,0,0,3,10,0,2,110,110,{margin_v},1"
    else:
        style = f"Style: Sub,Inter SemiBold,50,&H00FFFFFF,&H00FFFFFF,&H50000000,&H78000000,0,0,0,0,100,100,0,0,1,3.2,2,2,100,100,{margin_v},1"
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n"
            "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
            "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
            f"{style}\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    ev = []
    for i, (a, b, txt) in enumerate(cues):
        if not txt: continue
        nxt = cues[i + 1][0] if i + 1 < len(cues) else b + 2.0
        show_end = min(nxt - 0.04, b + 1.4)
        a = max(0.0, a - 0.05); N = len(txt)
        step = max(0.4, min((b - a) * 0.85, N * 0.05)) / N
        k = 0
        while k < N:
            k2 = k + 1
            while k2 < N and txt[k2 - 1] == " ": k2 += 1
            t0 = a + k * step; t1 = a + k2 * step if k2 < N else show_end
            body = _esc(txt[:k2]) + ("{\\alpha&HFF&}" + _esc(txt[k2:]) if k2 < N else "")
            if k2 == N: body = "{\\fad(0,180)}" + body
            if t1 - t0 > 0.004: ev.append(f"Dialogue: 0,{_ts(t0)},{_ts(t1)},Sub,,0,0,0,,{body}")
            k = k2
    open(path, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")

ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "5500k", "-bufsize", "11000k", "-pix_fmt", "yuv420p"]

def burn_subtitle(mp4, cues, margin_v=130, kotak=False):
    """Untuk video yang sudah bersuara: hanya bakar subtitle, audio disalin apa adanya."""
    ass = os.path.join(os.path.dirname(mp4), "_skrip", "subtitle_melayu.ass")
    os.makedirs(os.path.dirname(ass), exist_ok=True); make_ass(cues, ass, margin_v, kotak)
    tmp = mp4 + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", f"subtitles=filename='{ass}'", *ENC,
                    "-c:a", "copy", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, mp4)

# ---------------------------------------------------------------- narasi penuh
def _video_asli(mp4, asli=None):
    """Video tanpa narasi & subtitle (gambar asal), supaya subtitle tidak bertindih bila narasi diulang.
    Tidak disimpan dalam repo (terlalu besar): hanya hash blob git-nya dicatat di _skrip/video_asli.sha,
    dan fail dipulihkan daripada sejarah git ke dalam cache bila perlu."""
    folder = os.path.dirname(mp4); repo = subprocess.run(["git", "-C", folder, "rev-parse", "--show-toplevel"],
                                                           capture_output=True, text=True).stdout.strip()
    shaf = os.path.join(folder, "_skrip", "video_asli.sha")
    if asli:   # render mentah diberi terus (episode baru)
        sha = subprocess.run(["git", "hash-object", asli], capture_output=True, text=True).stdout.strip()
        open(shaf, "w").write(sha + "\n"); return asli
    if not os.path.exists(shaf):   # kali pertama: video sekarang ialah yang asli
        sha = subprocess.run(["git", "hash-object", mp4], capture_output=True, text=True).stdout.strip()
        open(shaf, "w").write(sha + "\n")
    sha = open(shaf).read().strip()
    src = os.path.join(CACHE, f"asli_{sha}.mp4")
    if not os.path.exists(src):
        cur = subprocess.run(["git", "hash-object", mp4], capture_output=True, text=True).stdout.strip()
        if cur == sha: shutil.copy(mp4, src)
        else:
            with open(src + ".part", "wb") as f:
                r = subprocess.run(["git", "-C", repo, "cat-file", "blob", sha], stdout=f)
            if r.returncode != 0:
                os.remove(src + ".part")
                raise RuntimeError(f"Video asli {sha} tidak ditemui dalam git; render semula episodenya dan beri asli=<render>.")
            os.replace(src + ".part", src)
    return src

# Tanpa musik latar & efek bunyi: hanya suara narasi. Tetapkan NARASI_LATAR_DB=-40 (misalnya) untuk menghidupkannya semula.
_l = os.environ.get("NARASI_LATAR_DB", "mati")
LATAR_DB = None if _l == "mati" else float(_l)
PUNCAK_DB = -30.0   # batas atas kuat latar dalam jendela 50 ms
# Pembersih suara latar: buang dengung/bunyi rendah (<200 Hz) dan desis tinggi, ratakan lonjakan efek bunyi yang keras.
FILTER_LATAR = ("highpass=f=200:poles=2,highpass=f=200:poles=2,lowpass=f=7000,"
                "acompressor=threshold=-32dB:ratio=10:attack=3:release=250:makeup=1,alimiter=limit=0.5:attack=2:release=80")

def latar_bersih(path, n, rms_db=LATAR_DB):
    """Suara latar yang sudah dibersihkan dan dikecilkan, panjang n sampel. rms_db=None: senyap (tanpa latar)."""
    if rms_db is None: return np.zeros(n)
    tmp = os.path.join(CACHE, "latar_%d.f32" % os.getpid())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-af", FILTER_LATAR, "-ac", "1", "-ar", str(SR), "-f", "f32le", tmp], check=True)
    bed = np.fromfile(tmp, np.float32).astype(np.float64); os.remove(tmp)
    bed = np.pad(bed, (0, max(0, n - len(bed))))[:n]
    r = np.sqrt(np.mean(bed ** 2))
    if r <= 1e-6: return bed
    bed = bed * (10 ** (rms_db / 20) / r)
    # pembatas: tiada bahagian 50 ms yang melebihi PUNCAK_DB (efek bunyi mendadak tidak menenggelamkan suara)
    env = np.sqrt(smooth(bed ** 2, int(0.05 * SR)) + 1e-12)
    gain = np.minimum(1.0, 10 ** (PUNCAK_DB / 20) / env)
    return bed * smooth(gain, int(0.03 * SR))

def campur(bed, vo, duck=0.2):
    """Latar diredam lagi (ducking) ketika suara berbunyi."""
    env = smooth((np.abs(vo) > 0.004).astype(float), int(0.25 * SR))
    env = np.clip(smooth(env, int(0.15 * SR)) * 1.6, 0, 1)
    return bed * (1 - (1 - duck) * env) + vo

def bersih_suara(x, kuat=False):
    """Saring suara narasi: buang bunyi rendah < 70 Hz (dengung) dan desis latar.
    kuat=True untuk rekaman voice-over asli: sisa bunyi ruangan/napas di antara kalimat ditutup rapat."""
    gate = ("agate=threshold=0.012:ratio=20:range=0.0005:attack=3:release=180" if kuat
            else "agate=threshold=0.004:ratio=4:attack=5:release=120")
    tmp_i = os.path.join(CACHE, "vo_i_%d.f32" % os.getpid()); tmp_o = tmp_i.replace("vo_i", "vo_o")
    x.astype(np.float32).tofile(tmp_i)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp_i,
                    "-af", "highpass=f=70:poles=2,afftdn=nr=12:nf=-50," + gate,
                    "-f", "f32le", "-ar", str(SR), "-ac", "1", tmp_o], check=True)
    y = np.fromfile(tmp_o, np.float32).astype(np.float64); os.remove(tmp_i); os.remove(tmp_o)
    return np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]

def tulis_wav(mix):
    wav = os.path.join(CACHE, "mix_%d.wav" % os.getpid())
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix / max(1.0, np.abs(mix).max() / 0.98), -1, 1) * 32767).astype(np.int16).tobytes())
    return wav

AUD = ["-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "160k"]

def ganti_audio(mp4, wav):
    """Ganti audio saja; gambar (termasuk subtitle yang sudah dibakar) disalin apa adanya."""
    tmp = mp4 + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", *AUD,
                    "-movflags", "+faststart", "-shortest", tmp], check=True)
    os.replace(tmp, mp4); os.remove(wav)

def narasikan(mp4, lines, margin_v=130, kotak=False, duck=0.35, voice_rms=0.11, bed_rms_db=LATAR_DB, report=True, asli=None, hanya_audio=False, sfx=None):
    """hanya_audio=True: gambar & subtitle video sekarang dikekalkan, hanya audio dibuat semula.
    sfx: fungsi sfx(durasi) -> larik efek suara lembut (lihat sfx.py); dicampur di bawah narasi dan diredam saat narasi berbunyi."""
    folder = os.path.dirname(mp4); sk = os.path.join(folder, "_skrip"); os.makedirs(sk, exist_ok=True)
    src = mp4 if hanya_audio else _video_asli(mp4, asli)
    bed_path = os.path.join(sk, "suara_latar.m4a")
    if not os.path.exists(bed_path):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-c:a", "copy", bed_path], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                               capture_output=True, text=True).stdout)
    n = int(dur * SR); bed = latar_bersih(bed_path, n, bed_rms_db)
    if sfx is not None: fx = sfx(dur); bed = bed + np.pad(fx, (0, max(0, n - len(fx))))[:n]
    vo = np.zeros(n); prev_end = 0.0; cues = []; lewat = 0
    for t0, t1, en, ms in lines:
        if not en: continue
        start = max(t0, prev_end + 0.12)
        clip, rate = speech(en, max(0.6, t1 - start))
        clip = clip / (np.sqrt(np.mean(clip[np.abs(clip) > 0.01] ** 2)) + 1e-9) * voice_rms
        i = int(start * SR); j = min(n, i + len(clip)); vo[i:j] += clip[: j - i]
        end = start + len(clip) / SR; prev_end = end
        cues.append((start, end, ms))
        flag = ""
        if end > t1 + 0.05: flag = " LEWAT"; lewat += 1
        if report: print(f"  {start:6.2f}-{end:6.2f} (slot s/d {t1:6.2f}) laju {rate:+3d}%{flag}  {en[:60]}")
    wav = tulis_wav(campur(bed, bersih_suara(vo), duck))
    if hanya_audio:
        ganti_audio(mp4, wav); return cues, lewat
    ass = os.path.join(sk, "subtitle_melayu.ass"); make_ass(cues, ass, margin_v, kotak)
    tmp = mp4 + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", wav, "-map", "0:v", "-map", "1:a",
                    "-vf", f"subtitles=filename='{ass}'", *ENC, *AUD, "-movflags", "+faststart", "-shortest", tmp], check=True)
    os.replace(tmp, mp4); os.remove(wav)
    return cues, lewat
