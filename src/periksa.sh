#!/bin/bash
# periksa.sh <folder> <dari> <hingga> <gambar.jpg>: semak durasi, suara, dan ambil 3 bingkai setiap part
cd "$1"; T=$(mktemp -d); for i in $(seq -f %02g $2 $3); do V=$(ls ${i}_*/video.mp4); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V); A=$(ffmpeg -hide_banner -i $V -vn -af volumedetect -f null - 2>&1 | grep -oE '(mean|max)_volume: [-0-9.]+' | tr '\n' ' '); echo "$i $D $(stat -c %s $V | awk '{print int($1/1048576)"MB"}') $A $(ls ${i}_*/ | tr '\n' ' ')"; for k in 25 55 85; do ffmpeg -v error -y -ss $(echo "$D*$k/100"|bc -l) -i $V -frames:v 1 -vf scale=216:-1 $T/${i}_$k.png; done; done
N=$(ls $T/*.png | wc -l); ffmpeg -v error -y -pattern_type glob -i "$T/*.png" -vf "tile=12x$(((N+11)/12))" -frames:v 1 "$4"; rm -r $T
