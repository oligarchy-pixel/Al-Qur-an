#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"
D=599.902041
FADE_VIDEO=598.502041
MP3="$ROOT/ep34final_Alquran.mp3"
OUT_DIR="$ROOT/out/Ep34_Dokumen"
FINAL="$OUT_DIR/FINAL_Ep34_Timbangan_Amal_HD_v2.mp4"
mkdir -p out/full "$OUT_DIR"
[[ -f "$MP3" ]] || { echo "MP3 tidak ditemukan: $MP3" >&2; exit 2; }
node --check ep34.js
node --check source_tab.js
node --check ref34.js
rm -f out/full/c*.mp4 out/full/c*.log out/full/list.txt out/full/v.mp4 out/sfx_ep34.json out/fxonly_ep34.wav out/a_ep34.m4a
node render.js sfx out/sfx_ep34.json
BK=0 FK=1 python3 sfx_split.py "$D" out/fxonly_ep34.wav out/sfx_ep34.json
mapfile -t RANGES < <(python3 - <<'PY'
D=599.902041
start=0.0
while start < D-1e-9:
    end=min(start+30.0,D)
    print(f'{start:.6f} {end:.6f}')
    start=end
PY
)
printf 'Mulai render Ep34: %d segmen, durasi audio %.6f detik.\n' "${#RANGES[@]}" "$D"
PIDS=()
BATCH=0
for i in "${!RANGES[@]}"; do
    read -r A B <<< "${RANGES[$i]}"
    printf -v F 'out/full/c%02d.mp4' "$i"
    node render.js vid "$A" "$B" "$F" >"out/full/c$(printf '%02d' "$i").log" 2>&1 & PIDS+=("$!")
    if (( ${#PIDS[@]} == 4 )); then
        for PID in "${PIDS[@]}"; do wait "$PID"; done
        PIDS=()
        BATCH=$((BATCH+1))
        printf 'Render batch %d selesai (%d/%d segmen)\n' "$BATCH" "$((i+1))" "${#RANGES[@]}"
    fi
done
for PID in "${PIDS[@]}"; do wait "$PID"; done
printf '%s\n' out/full/c*.mp4 | sort | sed 's#^#file #; s#^file out/full/#file #' > out/full/list.txt
(cd out/full && ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy v.mp4)
ffmpeg -v error -y -i "$MP3" -i out/fxonly_ep34.wav -filter_complex "[0:a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo[v];[1:a]volume=1.6[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84:level=0:attack=5:release=50[a]" -map "[a]" -c:a aac -b:a 192k -t "$D" out/a_ep34.m4a
ffmpeg -v error -y -i out/full/v.mp4 -i out/a_ep34.m4a -map 0:v -map 1:a -vf "fade=t=out:st=${FADE_VIDEO}:d=1.4" -c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p -c:a copy -t "$D" -movflags +faststart "$FINAL"
printf 'SELESAI: %s\n' "$FINAL"
ls -lh "$FINAL"
