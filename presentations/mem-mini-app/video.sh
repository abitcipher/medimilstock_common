#!/usr/bin/env bash
# A short video from the slide PNGs (render.js): each slide with a slow zoom, its stage named
# in the lower-left corner ("Етап N · …", from scenes.json) and a counter; fades between slides.
#
#   presentations/mem-mini-app/video.sh <png dir> [output.mp4]
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
IN=${1:?directory with slide-NN.png}
OUT=${2:-$HERE/MediMilStock-MEM-mini-app-uk.mp4}
BOLD=${BOLD:-/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf}
FONT=${FONT:-/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf}
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
enc=(-c:v libx264 -preset medium -crf 23 -pix_fmt yuv420p -r 30 -an)

count=$(jq length "$HERE/scenes.json")
: > "$WORK/list.txt"
for i in $(seq 0 $((count - 1))); do
  n=$(jq -r ".[$i].n" "$HERE/scenes.json")
  label=$(jq -r ".[$i].label" "$HERE/scenes.json")
  secs=$(jq -r ".[$i].secs" "$HERE/scenes.json")
  frames=$((secs * 30))
  printf '%s' "$label" > "$WORK/l$n.txt"
  printf '%02d / %02d' "$n" "$count" > "$WORK/c$n.txt"
  png=$(printf '%s/slide-%02d.png' "$IN" "$n")
  ffmpeg -v error -y -loop 1 -i "$png" -vf "\
scale=3840:2160,zoompan=z='1+0.035*on/$frames':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$frames:s=1920x1080:fps=30,\
drawbox=x=60:y=ih-98:w=10:h=70:color=0xFF7A1A@1:t=fill,\
drawtext=fontfile=$BOLD:textfile=$WORK/l$n.txt:fontsize=34:fontcolor=white:box=1:boxcolor=0x0B1020@0.92:boxborderw=16:x=90:y=h-82,\
drawtext=fontfile=$FONT:textfile=$WORK/c$n.txt:fontsize=26:fontcolor=0x22E3C4:box=1:boxcolor=0x0B1020@0.88:boxborderw=14:x=w-tw-70:y=h-76,\
fade=t=in:st=0:d=0.5,fade=t=out:st=$((secs - 1)).5:d=0.5" -t "$secs" "${enc[@]}" "$WORK/$n.mp4"
  echo "file '$WORK/$n.mp4'" >> "$WORK/list.txt"
  echo "slide $n: $label"
done
ffmpeg -v error -y -f concat -safe 0 -i "$WORK/list.txt" -c copy -movflags +faststart "$OUT"
echo "$OUT ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT") s)"
