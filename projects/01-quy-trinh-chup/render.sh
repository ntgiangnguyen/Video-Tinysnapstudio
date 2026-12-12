#!/bin/bash
# Video 01 bản 5 — A–Z một buổi chụp (chỉ bé + hậu trường, không mặt ba mẹ, cận mặt bé). 33s, 9:16 (bản 6: thêm ảnh set xanh).
# usage: bash projects/01-quy-trinh-chup/render.sh
set -e
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
P=$ROOT/projects/01-quy-trinh-chup
W=$ROOT/work/01-quy-trinh-chup
SND="$ROOT/tai-nguyen/My Video Editing/assets/sounds/Sounds"
DUR=33
mkdir -p "$W/seg" "$W/frames"; rm -f "$W"/seg/*.mp4

# 1) cảnh quay — tốc độ thật; có zoom thì phóng quanh (cx, cy)
sed "s/#.*//" "$P/edl.txt" | while read n src ss dur z cx cy; do
  [ -z "$n" ] && continue
  if [ -z "$z" ]; then
    bash "$ROOT/pipeline/render_clip.sh" "$W" "$n" "$src" "$ss" "$dur" "$dur" normal < /dev/null
  else
    F=$(python3 -c "print(round($dur*30))")
    ffmpeg -v error -y -ss "$ss" -t "$dur" -i "$W/src/$src" -an \
      -vf "fps=30,scale=1080*$z:1920*$z:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*$cx:(ih-1920)*$cy,setsar=1" \
      -frames:v $F -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p "$W/seg/$n.mp4" < /dev/null
    echo "seg $n phóng ${z}×"
  fi
done

# 2) ảnh thành phẩm
sed "s/#.*//" "$P/photos_edl.txt" | while read n ph d r; do
  [ -z "$n" ] && continue
  bash "$ROOT/pipeline/render_photo.sh" "$W" "$n" "$W/photos/$ph.jpg" "$d" "$r" < /dev/null
done

# 3) ghép
ls "$W"/seg/*.mp4 | sort | sed "s|^|file '|;s|$|'|" > "$W/concat.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$W/concat.txt" -c copy "$W/base.mp4"

# 4) đồ hoạ
python3 "$P/graphics.py" "$W"
rm -f "$W"/frames/f_*.png
node "$ROOT/pipeline/gfx/render.js" "$W/overlay.html" "$W/frames" 30 0 $((DUR*30))

# 5) nhạc + SFX: pop mỗi bước, click lúc đo sáng, tách ở mỗi ảnh, chime cuối
python3 "$ROOT/pipeline/music.py" "$W/music.wav" $DUR 120 1
d() { echo "adelay=$1|$1"; }
ffmpeg -v error -y -i "$W/music.wav" -i "$SND/Pops/11-bubble-pop.wav" -i "$SND/Clicks/01-soft-ui-click.wav" -i "$SND/Chimes/31-gentle-success.wav" \
  -filter_complex "[0]volume=0.8[m];[1]asplit=5[p2][p3][p4][p5][p6];[2]asplit=9[c1][c2][c3][c4][c5][c6][c7][c8][c9];\
[p2]$(d 3050),volume=0.5[a2];[p3]$(d 6050),volume=0.5[a3];[p4]$(d 9050),volume=0.5[a4];[p5]$(d 12050),volume=0.5[a5];[p6]$(d 18050),volume=0.5[a6];\
[c1]$(d 10000),volume=0.8[b1];[c2]$(d 24000),volume=0.8[b2];[c3]$(d 25000),volume=0.8[b3];[c4]$(d 26000),volume=0.8[b4];[c5]$(d 27000),volume=0.8[b5];[c6]$(d 28000),volume=0.8[b6];[c7]$(d 29000),volume=0.8[b7];[c8]$(d 30000),volume=0.8[b8];[c9]$(d 31000),volume=0.8[b9];[3]$(d 31050),volume=0.5[e];\
[m][a2][a3][a4][a5][a6][b1][b2][b3][b4][b5][b6][b7][b8][b9][e]amix=inputs=16:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.7:level=false,volume=-0.8dB,atrim=0:$DUR[out]" \
  -map "[out]" "$W/mix.wav"

# 6) xuất
ffmpeg -v error -y -i "$W/base.mp4" -framerate 30 -i "$W/frames/f_%05d.png" -i "$W/mix.wav" \
  -filter_complex "[0:v]eq=brightness=0.015:saturation=1.06:contrast=1.03[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]" \
  -map "[o]" -map 2:a -c:v libx264 -preset slow -crf 20 -r 30 -c:a aac -b:a 192k -t $DUR -movflags +faststart "$W/final.mp4"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$W/final.mp4"
