#!/bin/bash
# Video 05 — Christmas newborn: hậu trường → ảnh final. 20s, 9:16 (chỉ set đỏ Noel). usage: bash projects/05-christmas-newborn/render.sh
set -e
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
P=$ROOT/projects/05-christmas-newborn
W=$ROOT/work/05-christmas-newborn
SND="$ROOT/tai-nguyen/My Video Editing/assets/sounds/Sounds"
DUR=20
mkdir -p "$W/seg" "$W/frames"; rm -f "$W"/seg/*.mp4

# 1) cảnh quay + ảnh theo thứ tự trong edl
sed "s/#.*//" "$P/edl.txt" | while read a b c d e f g; do
  [ -z "$a" ] && continue
  if [ "$a" = P ]; then
    bash "$ROOT/pipeline/render_photo.sh" "$W" "$b" "$W/photos/$c.jpg" "$d" "$e" < /dev/null
  elif [ -z "$e" ]; then
    bash "$ROOT/pipeline/render_clip.sh" "$W" "$a" "$b" "$c" "$d" "$d" normal < /dev/null
  else
    F=$(python3 -c "print(round($d*30))")
    ffmpeg -v error -y -ss "$c" -t "$d" -i "$W/src/$b" -an \
      -vf "fps=30,scale=1080*$e:1920*$e:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*$f:(ih-1920)*$g,setsar=1" \
      -frames:v $F -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p "$W/seg/$a.mp4" < /dev/null
  fi
done

# 2) ghép
ls "$W"/seg/*.mp4 | sort | sed "s|^|file '|;s|$|'|" > "$W/concat.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$W/concat.txt" -c copy "$W/base.mp4"

# 3) đồ hoạ
python3 "$P/graphics.py" "$W"
rm -f "$W"/frames/f_*.png
node "$ROOT/pipeline/gfx/render.js" "$W/overlay.html" "$W/frames" 30 0 $((DUR*30))

# 4) nhạc Noel + click máy ảnh ở mỗi ảnh final, chime cuối
python3 "$ROOT/pipeline/music.py" "$W/music.wav" $DUR 120 7 xmas
d() { echo "adelay=$1|$1"; }
ffmpeg -v error -y -i "$W/music.wav" -i "$SND/Clicks/01-soft-ui-click.wav" -i "$SND/Chimes/31-gentle-success.wav" \
  -filter_complex "[0]volume=0.8[m];[1]asplit=6[c1][c2][c3][c4][c5][c6];\
[c1]$(d 10500),volume=0.8[b1];[c2]$(d 12000),volume=0.8[b2];[c3]$(d 13000),volume=0.8[b3];[c4]$(d 14000),volume=0.8[b4];[c5]$(d 15000),volume=0.8[b5];[c6]$(d 17000),volume=0.8[b6];[2]$(d 17050),volume=0.5[e];\
[m][b1][b2][b3][b4][b5][b6][e]amix=inputs=8:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.5:level=false,volume=0.8dB,atrim=0:$DUR[out]" \
  -map "[out]" "$W/mix.wav"

# 5) xuất — tông ấm nhẹ (chủ kênh chốt 06/12)
ffmpeg -v error -y -i "$W/base.mp4" -framerate 30 -i "$W/frames/f_%05d.png" -i "$W/mix.wav" \
  -filter_complex "[0:v]eq=brightness=0.01:saturation=1.08:contrast=1.03,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]" \
  -map "[o]" -map 2:a -c:v libx264 -preset slow -crf 20 -r 30 -c:a aac -b:a 192k -t $DUR -movflags +faststart "$W/final.mp4"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$W/final.mp4"
