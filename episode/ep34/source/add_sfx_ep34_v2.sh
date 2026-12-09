#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"
DUR=599.902041
MP3="$ROOT/ep34final_Alquran.mp3"
SRC_VIDEO="$ROOT/out/Ep34_Dokumen/FINAL_Ep34_Timbangan_Amal_HD.mp4"
FINAL="$ROOT/out/Ep34_Dokumen/FINAL_Ep34_Timbangan_Amal_HD_v2.mp4"
TMP="$ROOT/out/Ep34_Dokumen/.FINAL_Ep34_Timbangan_Amal_HD_v2.tmp.mp4"
EVENTS="$ROOT/out/sfx_ep34_v2.json"
FX="$ROOT/out/fxonly_ep34_v2.wav"
AUDIO="$ROOT/out/a_ep34_v2.m4a"
mkdir -p "$ROOT/out" "$ROOT/out/Ep34_Dokumen"
[[ -f "$MP3" ]] || { echo "MP3 tidak ditemukan: $MP3" >&2; exit 2; }
[[ -f "$SRC_VIDEO" ]] || { echo "Video v1 tidak ditemukan: $SRC_VIDEO" >&2; exit 2; }
[[ ! -e "$FINAL" ]] || { echo "Versi v2 sudah ada; tidak menimpa: $FINAL" >&2; exit 2; }
node --check ep34.js
node render.js sfx "$EVENTS"
BK=0 FK=1 python3 sfx_split.py "$DUR" "$FX" "$EVENTS"
ffmpeg -v error -y -i "$MP3" -i "$FX" -filter_complex "[0:a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo[v];[1:a]volume=1.6[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84:level=0:attack=5:release=50[a]" -map "[a]" -c:a aac -b:a 192k -t "$DUR" "$AUDIO"
rm -f "$TMP"
ffmpeg -v error -y -i "$SRC_VIDEO" -i "$AUDIO" -map 0:v:0 -map 1:a:0 -c:v copy -c:a copy -t "$DUR" -movflags +faststart "$TMP"
mv "$TMP" "$FINAL"
printf 'SELESAI: %s\n' "$FINAL"
ls -lh "$FINAL" "$FX" "$EVENTS"
