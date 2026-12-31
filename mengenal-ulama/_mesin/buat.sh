#!/bin/bash
# ./buat.sh <nombor episod>  — render video 2 minit, efek bunyi, sampul HD dan NASKAH.md, lalu commit & push
set -e
N=$1;NN=$(printf %02d $N);M="$(cd "$(dirname "$0")" && pwd)";cd "$M"
KERJA=${KERJA:-/tmp/mesin-ulama};mkdir -p "$KERJA"
SLUG=$(python3 -c "import json;print(json.load(open('eps/ep$NN.json'))['slug'])")
O="$M/../$SLUG";mkdir -p "$O"
python3 bina.py >/dev/null
(pgrep -f "http.server 8765" >/dev/null || (python3 -m http.server 8765 --directory "$M" >/dev/null 2>&1 &)); sleep 1
F="$KERJA/fr$NN";rm -rf "$F"
for k in 0 1 2 3; do EP=$N PAGE=engine.html node render.js frames $((k*900)) $(((k+1)*900)) "$F" & done
python3 mksfx.py $N "$KERJA/sfx$NN.wav"; mkdir -p "$KERJA/nk$NN"; node mkcover.js $N "$KERJA/nk$NN/cover-cerah-hd.png"; python3 mknaskah.py $N "$KERJA/nk$NN"
wait
[ $(ls "$F" | wc -l) -eq 3600 ] || { echo "frames missing"; exit 1; }
ffmpeg -v error -y -framerate 30 -i "$F/f%05d.jpg" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -movflags +faststart "$O/$SLUG-tanpa-suara.mp4"
ffmpeg -v error -y -i "$O/$SLUG-tanpa-suara.mp4" -i "$KERJA/sfx$NN.wav" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$O/$SLUG.mp4"
cp "$KERJA/sfx$NN.wav" "$O/sfx.wav"; cp -r "$KERJA/nk$NN/." "$O/"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$O/$SLUG.mp4"
cd "$M/.." && git add "$SLUG" "_mesin/eps/ep$NN.json" && git commit -qm "Tambah Mengenal Ulama Dunia Eps $NN ($SLUG): video 2 minit, naskah Melayu, sampul HD

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_019tAwoDVQWprbX8Q5jzzUHP"
for i in 1 2 3 4; do git push -q origin ccr-09725a23-2ssiq1 && break || sleep $((i*2)); done
git log --oneline -1; rm -rf "$F" "$KERJA/sfx$NN.wav" "$KERJA/nk$NN"; echo DONE $SLUG
