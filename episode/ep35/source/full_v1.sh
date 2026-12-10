#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$ROOT/../../.." && pwd)"
cd "$ROOT"
D=597.211429
FADE_VIDEO=595.811429
MP3="$ROOT/ep35final_Alquran.mp3"
EVENTS="$ROOT/out/sfx_ep35_v1.json"
FX="$ROOT/out/fxonly_ep35_v1.wav"
AUDIO="$ROOT/out/a_ep35_v1.m4a"
VIDEO="$ROOT/out/full/v_ep35_v1.mp4"
FINAL="$REPO/hasil/Ep35_Dokumen/FINAL_Ep35_Kisah_Perang_Badar_HD_v1.mp4"
mkdir -p "$ROOT/out/full" "$(dirname "$FINAL")" "$REPO/episode/ep35/QC"
[[ -f "$MP3" ]] || { echo "MP3 tidak ditemukan: $MP3" >&2; exit 2; }
[[ ! -e "$FINAL" ]] || { echo "Versi final sudah ada; tidak menimpa: $FINAL" >&2; exit 2; }
for f in "$ROOT/episode"; do :; done
node --check ep35.js
node --check source_tab.js
node --check ref35.js
python3 - <<'PY' "$MP3" "$D"
import sys,subprocess
p,d=sys.argv[1],float(sys.argv[2])
a=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',p],text=True))
if abs(a-d)>.002: raise SystemExit(f'MP3 length mismatch: {a:.6f} vs {d:.6f}')
print(f'Audio source length OK: {a:.6f}s')
PY
# The event map is rebuilt from the current, time-driven visuals.
node render.js sfx "$EVENTS"
BK=0 FK=1 python3 sfx_split.py "$D" "$FX" "$EVENTS"
python3 - <<'PY' "$EVENTS" "$FX"
import json,sys,wave,numpy as np
j=json.load(open(sys.argv[1]));
if not j: raise SystemExit('SFX cue map is empty')
with wave.open(sys.argv[2],'rb') as w:
    raw=w.readframes(w.getnframes()); x=np.frombuffer(raw,dtype=np.int16).astype(np.float32)/32768
    peak=float(np.max(np.abs(x))); rms=float(np.sqrt(np.mean(x*x)))
if peak<=0 or rms<=0: raise SystemExit(f'SFX-only WAV silent: peak={peak}, rms={rms}')
print(f'SFX checks OK: {len(j)} cues, peak={peak:.6f}, RMS={rms:.6f}')
PY
rm -f "$ROOT/out/full"/c[0-9][0-9].mp4 "$ROOT/out/full"/c[0-9][0-9].log "$ROOT/out/full/list.txt" "$VIDEO" "$AUDIO"
mapfile -t RANGES < <(python3 - <<'PY'
D=597.211429
start=0.0
while start<D-1e-9:
    end=min(start+30.0,D)
    print(f'{start:.6f} {end:.6f}')
    start=end
PY
)
printf 'Render Ep35: %d segmen, durasi %.6f detik.\n' "${#RANGES[@]}" "$D"
PIDS=(); BATCH=0
for i in "${!RANGES[@]}"; do
    read -r A B <<< "${RANGES[$i]}"
    printf -v F 'out/full/c%02d.mp4' "$i"
    node render.js vid "$A" "$B" "$F" >"out/full/c$(printf '%02d' "$i").log" 2>&1 & PIDS+=("$!")
    if (( ${#PIDS[@]} == 4 )); then
        for PID in "${PIDS[@]}"; do wait "$PID"; done
        PIDS=(); BATCH=$((BATCH+1))
        printf 'Batch %d selesai (%d/%d segmen).\n' "$BATCH" "$((i+1))" "${#RANGES[@]}"
    fi
done
for PID in "${PIDS[@]}"; do wait "$PID"; done
printf '%s\n' "$ROOT"/out/full/c*.mp4 | sort > "$ROOT/out/full/list_abs.txt"
sed 's#^#file #; s#^file .*/out/full/#file #' "$ROOT/out/full/list_abs.txt" > "$ROOT/out/full/list.txt"
(cd "$ROOT/out/full" && ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy "$VIDEO")
ffmpeg -v error -y -i "$MP3" -i "$FX" -filter_complex "[0:a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo[v];[1:a]volume=1.6[f];[v][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.84:level=0:attack=5:release=50[a]" -map '[a]' -c:a aac -b:a 192k -t "$D" "$AUDIO"
ffmpeg -v error -y -i "$VIDEO" -i "$AUDIO" -map 0:v:0 -map 1:a:0 -vf "fade=t=out:st=${FADE_VIDEO}:d=1.4" -c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p -c:a copy -t "$D" -movflags +faststart "$FINAL"
printf 'SELESAI: %s\n' "$FINAL"
ls -lh "$FINAL" "$FX" "$EVENTS"
