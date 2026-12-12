#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$ROOT/../../.." && pwd)"
D=489.221224
SPEECH_I=-13.5
FX_GAIN=1.15
MP3="$ROOT/ep36_Alquran.mp3"
FX="$ROOT/out/fxonly_ep36_v1.wav"
AUDIO="$ROOT/out/a_ep36_v3.m4a"
VIDEO_V2="$REPO/hasil/Ep36_Dokumen/FINAL_Ep36_Surah_At-Taubah_HD_v2.mp4"
FINAL="$REPO/hasil/Ep36_Dokumen/FINAL_Ep36_Surah_At-Taubah_HD_v3.mp4"

[[ -f "$MP3" ]] || { echo "MP3 tidak ditemukan: $MP3" >&2; exit 2; }
[[ -f "$FX" ]] || { echo "FX-only WAV tidak ditemukan: $FX" >&2; exit 2; }
[[ -s "$VIDEO_V2" ]] || { echo "Video v2 tidak ditemukan: $VIDEO_V2" >&2; exit 2; }
[[ ! -e "$FINAL" ]] || { echo "Versi v3 sudah ada; tidak menimpa: $FINAL" >&2; exit 2; }
mkdir -p "$(dirname "$AUDIO")"

# Raise the speech target by 1.5 dB relative to v2; reduce SFX from 1.30x to 1.15x.
# Keep the same limiter ceiling and reuse the approved video stream unchanged.
ffmpeg -hide_banner -v error -y -i "$MP3" -i "$FX" \
  -filter_complex "[0:a]loudnorm=I=${SPEECH_I}:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo[v];[1:a]volume=${FX_GAIN}[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84:level=0:attack=5:release=50[a]" \
  -map '[a]' -c:a aac -b:a 192k -t "$D" "$AUDIO"

ffmpeg -hide_banner -v error -y -i "$VIDEO_V2" -i "$AUDIO" \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a copy -map_metadata 0 \
  -movflags +faststart "$FINAL"

python3 - <<'PY'
import math
print(f"SFX v3 vs v2: {20*math.log10(1.15/1.3):.2f} dB")
PY
printf 'Speech normalization target: %s LUFS (v2 target was -15 LUFS)\n' "$SPEECH_I"
printf 'SELESAI: %s\n' "$FINAL"
ls -lh "$FINAL" "$AUDIO"
