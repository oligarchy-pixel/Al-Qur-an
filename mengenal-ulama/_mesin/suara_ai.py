# python3 suara_ai.py <nombor episod> [suara]
# Menjana narasi suara AI (edge-tts, neural) daripada NASKAH.md, meletakkan setiap
# babak tepat pada lajur masanya, lalu dicampur dengan sfx.wav dan digabung ke video.
# Keluaran dalam folder episod: <slug>-suara-ai.mp4 dan suara-ai.mp3 (suara sahaja).
import sys, os, re, glob, json, subprocess, tempfile, math

N = int(sys.argv[1])
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = glob.glob(os.path.join(ROOT, f'ep{N:02d}-*'))[0]
SLUG = os.path.basename(EP)
VOICE = sys.argv[2] if len(sys.argv) > 2 else ('id-ID-ArdiNeural' if N == 1 else 'ms-MY-OsmanNeural')
PROXY = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
SR = 48000
JEDA = 0.55
# KLON=1 : warna suara ditukar kepada suara acuan (rakaman Ep2) dengan OpenVoice V2
KLON = os.environ.get('KLON', '1') == '1'
ACUAN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'openvoice_klon', 'acuan-ep02.mp3')  # saat, untuk setiap tanda / /

# Sebutan: hanya untuk suara (teks naskah tidak berubah)
SEBUT = [
    (r'\bKH\b', 'Kiai Haji'), (r'\bSAW\b', 'sallallahu alaihi wasallam'),
    (r'\bSWT\b', 'subhanahu wa taala'), (r'\bH\b', 'Hijrah'), (r'\bM\b', 'Masihi'),
    (r"'", ''), ('’', ''), ('‘', ''), (r'\bQS\.', 'Surah'),
]


def jam(s):
    m, x = s.split(':')
    return int(m) * 60 + float(x)


def babak():
    t = open(os.path.join(EP, 'NASKAH.md'), encoding='utf8').read()
    t = t.split('## Naskah narasi', 1)[1]
    t = re.split(r'\n## ', t, maxsplit=1)[0]
    out = []
    for blk in re.split(r'\n### ', '\n' + t)[1:]:
        head, *rest = blk.split('\n')
        m = re.search(r'(\d+:\d+)\s*[–-]\s*(\d+:\d+)', head)
        if not m:
            continue
        lines = [l[1:].strip() for l in rest if l.startswith('>')]
        txt = ' '.join(lines)
        txt = re.sub(r'[*_`]', '', txt).replace('"', '').replace('“', '').replace('”', '')
        bits = [b.strip() for b in re.split(r'/\s*/', txt) if b.strip()]
        out.append((jam(m.group(1)), jam(m.group(2)), bits))
    return out


def sebut(s):
    for a, b in SEBUT:
        s = re.sub(a, b, s)
    return s


def tts(text, path, rate=0):
    cmd = ['edge-tts', '--voice', VOICE, '--rate', f'{rate:+d}%', '--text', sebut(text), '--write-media', path]
    if PROXY:
        cmd[1:1] = ['--proxy', PROXY]
    for i in range(4):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0 and os.path.getsize(path) > 1000:
            return
    raise SystemExit(r.stderr[-800:])


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))


def bina_babak(bits, d, rate):
    """Satu babak: setiap bahagian di-TTS, dipisahkan jeda; pulang (wav, durasi)."""
    parts = []
    for i, b in enumerate(bits):
        p = os.path.join(d, f'p{i}_{rate}.mp3')
        tts(b, p, rate)
        parts.append(p)
    w = os.path.join(d, f'b_{rate}.wav')
    inp, flt = [], []
    for i, p in enumerate(parts):
        inp += ['-i', p]
        flt.append(f'[{i}:a]aresample={SR},aformat=channel_layouts=mono,silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,apad=pad_dur={JEDA if i < len(parts) - 1 else 0}[a{i}]')
    flt.append(''.join(f'[a{i}]' for i in range(len(parts))) + f'concat=n={len(parts)}:v=0:a=1[o]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(flt), '-map', '[o]', w], check=True)
    return w, dur(w)


def main():
    vid = glob.glob(os.path.join(EP, '*-tanpa-suara.mp4'))[0]
    T = dur(vid)
    sc = babak()
    tmp = tempfile.mkdtemp(prefix=f'suara{N:02d}_')
    seg = []
    for k, (a, b, bits) in enumerate(sc):
        d = os.path.join(tmp, f's{k}')
        os.makedirs(d)
        ruang = (min(b, T) - a) - 0.35
        rate = 0
        w, L = bina_babak(bits, d, rate)
        while L > ruang and rate < 40:  # percepatkan bacaan neural, bukan regangan audio
            rate = min(40, rate + max(4, math.ceil((L / ruang - 1) * 100) + 2))
            w, L = bina_babak(bits, d, rate)
        if L > ruang:  # jalan terakhir: atempo ringan
            w2 = os.path.join(d, 'fit.wav')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w, '-af', f'atempo={L / ruang:.4f}', w2], check=True)
            w, L = w2, dur(w2)
        mula = a + 0.15
        seg.append((mula, w))
        print(f'  babak {k + 1:2d} {a:6.1f}-{b:6.1f}s  suara {L:5.2f}s  rate {rate:+d}%', flush=True)

    if KLON:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'openvoice_klon'))
        import klon
        tgt = klon.se_dari([ACUAN], os.path.join(os.path.dirname(ACUAN), 'se-acuan-ep02.pth'))
        src = klon.conv().extract_se([w for _, w in seg])
        baru = []
        for i, (s0, w) in enumerate(seg):
            o = os.path.join(tmp, f'klon{i}.wav')
            klon.tukar(w, o, src, tgt)
            baru.append((s0, o))
        seg = baru
        print('  warna suara ditukar kepada suara acuan Ep2 (OpenVoice)', flush=True)

    inp, flt = [], []
    for i, (s, w) in enumerate(seg):
        inp += ['-i', w]
        flt.append(f'[{i}:a]adelay={int(s * 1000)}|{int(s * 1000)}[d{i}]')
    flt.append(''.join(f'[d{i}]' for i in range(len(seg))) + f'amix=inputs={len(seg)}:normalize=0,apad,atrim=0:{T},'
               'highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-1.5:LRA=7[v]')
    voice = os.path.join(tmp, 'voice.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(flt), '-map', '[v]', '-ar', str(SR), voice], check=True)

    mp3 = os.path.join(EP, 'suara-ai.mp3')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', voice, '-c:a', 'libmp3lame', '-b:a', '128k', mp3], check=True)

    sfx = os.path.join(EP, 'sfx.wav')
    out = os.path.join(EP, f'{SLUG}-suara-ai.mp4')
    if os.path.exists(sfx):
        f = ('[1:a]aformat=channel_layouts=stereo,asplit=2[vm][vs];'
             '[2:a]volume=1.6,atrim=0:%.3f[sx];[sx][vs]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck];'
             '[vm][duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=9[a]' % T)
        ins = ['-i', vid, '-i', voice, '-i', sfx]
    else:
        f = '[1:a]aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.2:LRA=9[a]'
        ins = ['-i', vid, '-i', voice]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', f, '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-t', f'{T:.3f}', '-movflags', '+faststart', out], check=True)
    print(f'SIAP {out}  ({dur(out):.1f}s, suara {VOICE}{" + klon Ep2" if KLON else ""})')


if __name__ == '__main__':
    main()
