#!/bin/bash
# Salinan galeri: video 1080x1920 maks. ~28 MB (had artifak: 32 MiB sefail, 1 GiB semua) + gambar kecil cover
cd "$(dirname "$0")/.."; export W=build/web; mkdir -p $W
satu(){ d=$1; n=$(basename $d); n=${n%%_*}; o=$W/v$n.mp4
 [ -s $W/t$n.jpg ] || ffmpeg -v error -y -i $d/cover.jpg -vf scale=540:-1 -q:v 4 $W/t$n.jpg
 [ -s $o ] && return
 s=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $d/video.mp4); k=$(awk "BEGIN{print int(27000*8/$s-200)}")
 ffmpeg -v error -y -i $d/video.mp4 -c:v libx264 -preset fast -tune animation -crf 25 -maxrate ${k}k -bufsize $((k*4))k -threads 1 -pix_fmt yuv420p -c:a copy -movflags +faststart $o.tmp.mp4 && mv $o.tmp.mp4 $o && echo "$n $(stat -c %s $o)"; }
export -f satu
ls -d output/002_Al-Baqarah/*/ | xargs -P4 -I{} bash -c 'satu {}'
du -cb $W/v*.mp4 | tail -1
