#!/usr/bin/env bash
# Joins the clips made by record.js into one MP4: a title card, then every scenario with its
# Ukrainian title (and the role) in the bottom-left corner.
#
#   video/warehouse-scenarios/build.sh <dir with scenes.json and scene-NN.webm> <output.mp4>
set -euo pipefail
IN=${1:?clips directory}
OUT=${2:?output file}
FONT=${FONT:-/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf}
BOLD=${BOLD:-/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf}
W=1280 H=800
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT

enc=(-c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -r 30 -an)

# Title card.
printf '%s' "MediStore" > "$WORK/t1.txt"
printf '%s' "Складські сценарії для різних ролей" > "$WORK/t2.txt"
printf '%s' "Приймання · карантин · видача · блокування · списання · журнал · звіти" > "$WORK/t3.txt"
ffmpeg -v error -y -f lavfi -i "color=c=0xF8F8F8:s=${W}x${H}:d=4:r=30" -vf "\
drawbox=x=0:y=0:w=iw:h=8:color=0xFF6A00:t=fill,\
drawtext=fontfile=$BOLD:textfile=$WORK/t1.txt:fontsize=64:fontcolor=0xFF6A00:x=(w-tw)/2:y=h/2-110,\
drawtext=fontfile=$BOLD:textfile=$WORK/t2.txt:fontsize=36:fontcolor=0x1F2937:x=(w-tw)/2:y=h/2-10,\
drawtext=fontfile=$FONT:textfile=$WORK/t3.txt:fontsize=22:fontcolor=0x4B5563:x=(w-tw)/2:y=h/2+50,\
fade=t=in:st=0:d=0.5,fade=t=out:st=3.5:d=0.5" "${enc[@]}" "$WORK/00.mp4"
echo "file '$WORK/00.mp4'" > "$WORK/list.txt"

# Scenarios: "N. Title" (medium size) and the role under it, on a dark translucent box.
count=$(jq length "$IN/scenes.json")
for i in $(seq 0 $((count - 1))); do
  n=$(jq -r ".[$i].n" "$IN/scenes.json")
  title=$(jq -r ".[$i].title" "$IN/scenes.json")
  role=$(jq -r ".[$i].role" "$IN/scenes.json")
  trim=$(jq -r ".[$i].trim" "$IN/scenes.json")
  printf '%s' "$n. $title" > "$WORK/title$n.txt"
  printf '%s' "Роль: $role" > "$WORK/role$n.txt"
  ffmpeg -v error -y -ss "$trim" -i "$IN/$(printf 'scene-%02d.webm' "$n")" -vf "\
scale=${W}:${H},\
drawtext=fontfile=$BOLD:textfile=$WORK/title$n.txt:fontsize=26:fontcolor=white:\
box=1:boxcolor=0x1F2937@0.82:boxborderw=12:x=24:y=h-104,\
drawtext=fontfile=$FONT:textfile=$WORK/role$n.txt:fontsize=19:fontcolor=0xFFD7B8:\
box=1:boxcolor=0x1F2937@0.82:boxborderw=10:x=24:y=h-52,\
fade=t=in:st=0:d=0.3" "${enc[@]}" "$WORK/$n.mp4"
  echo "file '$WORK/$n.mp4'" >> "$WORK/list.txt"
  echo "scene $n: $title"
done

ffmpeg -v error -y -f concat -safe 0 -i "$WORK/list.txt" -c copy -movflags +faststart "$OUT"
echo "$OUT ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT") s)"
