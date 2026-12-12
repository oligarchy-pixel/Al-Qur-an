#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$ROOT/../../.." && pwd)"
D=489.221224
FX_GAIN=1.3
MP3="$ROOT/ep36_Alquran.mp3"
FX="$ROOT/out/fxonly_ep36_v1.wav"
AUDIO="$ROOT/out/a_ep36_v2.m4a"
VIDEO_V1="$REPO/hasil/Ep36_Dokumen/FINAL_Ep36_Surah_At-Taubah_HD_v1.mp4"
FINAL="$REPO/hasil/Ep36_Dokumen/FINAL_Ep36_Surah_At-Taubah_HD_v2.mp4"
QC="$REPO/episode/ep36/QC"

[[ -f "$MP3" ]] || { echo "MP3 tidak ditemukan: $MP3" >&2; exit 2; }
[[ -f "$FX" ]] || { echo "FX-only WAV tidak ditemukan: $FX" >&2; exit 2; }
[[ -s "$VIDEO_V1" ]] || { echo "Video v1 tidak ditemukan: $VIDEO_V1" >&2; exit 2; }
[[ ! -e "$FINAL" ]] || { echo "Versi v2 sudah ada; tidak menimpa: $FINAL" >&2; exit 2; }
mkdir -p "$QC" "$(dirname "$AUDIO")"

ffmpeg -hide_banner -v error -y -i "$MP3" -i "$FX" \
  -filter_complex "[0:a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo[v];[1:a]volume=${FX_GAIN}[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84:level=0:attack=5:release=50[a]" \
  -map '[a]' -c:a aac -b:a 192k -t "$D" "$AUDIO"

# Reuse the already-approved v1 picture stream; only replace the audio track.
ffmpeg -hide_banner -v error -y -i "$VIDEO_V1" -i "$AUDIO" \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a copy -map_metadata 0 \
  -movflags +faststart "$FINAL"

printf 'SFX gain: %s (about %.2f dB relative to v1 at 1.6)\n' "$FX_GAIN" "$(python3 -c 'import math; print(20*math.log10(1.3/1.6))')"
printf 'SELESAI: %s\n' "$FINAL"
ls -lh "$FINAL" "$AUDIO"
