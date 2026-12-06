#!/bin/bash
# Video 03 — Christmas mini session, 20s, 9:16. usage: bash projects/03-christmas-mini/render.sh
set -e
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
P=$ROOT/projects/03-christmas-mini
W=$ROOT/work/03-christmas-mini
SND="$ROOT/tai-nguyen/My Video Editing/assets/sounds/Sounds"
DUR=20
mkdir -p "$W/seg" "$W/frames"

# 1) cảnh quay — tốc độ thật, theo thứ tự quay
rm -f "$W"/seg/*.mp4
sed "s/#.*//" "$P/edl.txt" | while read n src ss dur _; do
  [ -z "$n" ] && continue
  bash "$ROOT/pipeline/render_clip.sh" "$W" "$n" "$src" "$ss" "$dur" "$dur" normal < /dev/null
done

# 1b) cảnh 03 (toàn set): phóng 1,6× để bé + chó không quá nhỏ, bỏ bớt sàn gỗ trống
Z=1.6; CX=0.5; CY=0.32
ffmpeg -v error -y -ss 0.5 -t 2.5 -i "$W/src/IMG_1217.MOV" -an \
  -vf "fps=30,scale=1080*$Z:1920*$Z:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*$CX:(ih-1920)*$CY,setsar=1" \
  -frames:v 75 -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p "$W/seg/03.mp4" < /dev/null

# 2) ghép
ls "$W"/seg/*.mp4 | sort | sed "s|^|file '|;s|$|'|" > "$W/concat.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$W/concat.txt" -c copy "$W/base.mp4"

# 3) đồ hoạ
python3 "$P/graphics.py" "$W"
rm -f "$W"/frames/f_*.png
node "$ROOT/pipeline/gfx/render.js" "$W/overlay.html" "$W/frames" 30 0 $((DUR*30))

# 4) nhạc (có chuông xe tuần lộc) + hiệu ứng âm thanh
python3 "$ROOT/pipeline/music.py" "$W/music.wav" $DUR 120 5 xmas
ffmpeg -v error -y -i "$W/music.wav" \
  -i "$SND/Pops/11-bubble-pop.wav" -i "$SND/Swishes/21-soft-slide.wav" -i "$SND/Chimes/31-gentle-success.wav" \
  -filter_complex "[0]volume=0.8[m];\
[1]adelay=100|100,volume=0.6[a];[2]adelay=6750|6750,volume=0.45[b];[3]adelay=16500|16500,volume=0.5[c];\
[m][a][b][c]amix=inputs=4:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.7:level=false,volume=-0.8dB,atrim=0:$DUR[out]" \
  -map "[out]" "$W/mix.wav"

# 5) xuất — tông ấm nhẹ cho không khí Noel (chủ kênh chọn, 06/12)
ffmpeg -v error -y -i "$W/base.mp4" -framerate 30 -i "$W/frames/f_%05d.png" -i "$W/mix.wav" \
  -filter_complex "[0:v]eq=brightness=0.01:saturation=1.08:contrast=1.03,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]" \
  -map "[o]" -map 2:a -c:v libx264 -preset slow -crf 20 -r 30 -c:a aac -b:a 192k -t $DUR -movflags +faststart "$W/final.mp4"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$W/final.mp4"
