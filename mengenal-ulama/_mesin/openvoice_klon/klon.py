# Penukar warna suara OpenVoice V2 (tone color converter) tanpa modul teks.
# Pemasangan: git clone https://github.com/myshell-ai/OpenVoice ; muat turun
#   myshell-ai/OpenVoiceV2 converter/{config.json,checkpoint.pth} dari Hugging Face.
# Pemboleh ubah: OPENVOICE_SRC (folder repo), OPENVOICE_CK (folder converter).
import os, sys, types, glob, subprocess, tempfile
import torch
if not hasattr(torch.jit, "script"):
    torch.jit.script = lambda f: f  # torch baharu tiada jit.script
SRC = os.environ.get('OPENVOICE_SRC', '/tmp/claude-0/s/803990859642/scratchpad/ov/src')
CK = os.environ.get('OPENVOICE_CK', '/tmp/claude-0/s/803990859642/scratchpad/ov/ck')
sys.path.insert(0, SRC)
_t = types.ModuleType('openvoice.text'); _t.text_to_sequence = lambda *a, **k: []
sys.modules['openvoice.text'] = _t
from openvoice.api import ToneColorConverter, OpenVoiceBaseClass  # noqa: E402

torch.set_num_threads(os.cpu_count() or 4)
_C = None
HERE = os.path.dirname(os.path.abspath(__file__))


def conv():
    global _C
    if _C is None:
        _C = ToneColorConverter.__new__(ToneColorConverter)
        OpenVoiceBaseClass.__init__(_C, os.path.join(CK, 'config.json'), device='cpu')
        _C.watermark_model = None
        _C.version = getattr(_C.hps, '_version_', 'v1')
        _C.load_ckpt(os.path.join(CK, 'checkpoint.pth'))
    return _C


def potong(path, panjang=8.0):
    """Potong audio kepada cebisan ±8 s (16 kHz mono) untuk ekstrak embedding."""
    d = tempfile.mkdtemp(prefix='se_')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-ac', '1', '-ar', '22050',
                    '-af', 'silenceremove=stop_periods=-1:stop_duration=0.4:stop_threshold=-45dB',
                    '-f', 'segment', '-segment_time', str(panjang), os.path.join(d, 'c%03d.wav')], check=True)
    fs = sorted(glob.glob(os.path.join(d, 'c*.wav')))
    return fs[:-1] if len(fs) > 2 else fs


def se_dari(paths, simpan=None):
    if simpan and os.path.exists(simpan):
        return torch.load(simpan)
    fs = []
    for p in paths:
        fs += potong(p)
    g = conv().extract_se(fs)
    if simpan:
        torch.save(g, simpan)
    return g


def tukar(src_wav, out_wav, src_se, tgt_se, tau=0.3):
    conv().convert(src_wav, src_se, tgt_se, output_path=out_wav, tau=tau)
