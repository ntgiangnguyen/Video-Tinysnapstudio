#!/bin/bash
# Video 08 — hậu trường Christmas newborn, 45s, CHỈ set đỏ, từ clip dài IMG_1453.MOV. 9:16.
# Nhạc: pipeline/music_lullaby.py (hộp nhạc + piano, 90 bpm) — chủ kênh yêu cầu đổi nhạc khác 12/12.
# usage: bash projects/08-christmas-newborn-bts/render.sh
set -e
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
P=$ROOT/projects/08-christmas-newborn-bts
W=$ROOT/work/08-christmas-newborn-bts
SRC=$ROOT/work/05-christmas-newborn          # src/IMG_1453.MOV + photos/
SND="$ROOT/tai-nguyen/My Video Editing/assets/sounds/Sounds"
DUR=45.333; TF=36.0                          # TF = lúc bắt đầu phần ảnh final
mkdir -p "$W/seg" "$W/frames"; rm -f "$W"/seg/*.mp4
ln -sfn "$SRC/src" "$W/src"; ln -sfn "$SRC/photos" "$W/photos"

sed "s/#.*//" "$P/edl.txt" | while read a b c d e f g; do
  [ -z "$a" ] && continue
  if [ "$a" = P ]; then
    bash "$ROOT/pipeline/render_photo.sh" "$W" "$b" "$W/photos/$c.jpg" "$d" "$e" < /dev/null
  else
    z=${e:-1}; cx=${f:-0.5}; cy=${g:-0.5}; F=$(python3 -c "print(round($d*30))")
    ffmpeg -v error -y -ss "$c" -t "$d" -i "$W/src/$b" -an \
      -vf "fps=30,scale=1080*$z:1920*$z:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*$cx:(ih-1920)*$cy,setsar=1" \
      -frames:v $F -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p "$W/seg/$a.mp4" < /dev/null
    echo "seg $a"
  fi
done

ls "$W"/seg/*.mp4 | sort | sed "s|^|file '|;s|$|'|" > "$W/concat.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$W/concat.txt" -c copy "$W/base.mp4"

python3 "$P/graphics.py" "$W" $TF $DUR
rm -f "$W"/frames/f_*.png
NF=$(python3 -c "print(round($DUR*30))")
node "$ROOT/pipeline/gfx/render.js" "$W/overlay.html" "$W/frames" 30 0 $NF

python3 "$ROOT/pipeline/music_lullaby.py" "$W/music.wav" $DUR 90 2 xmas
ffmpeg -v error -y -i "$W/music.wav" -i "$SND/Chimes/31-gentle-success.wav" \
  -filter_complex "[0]volume=0.85[m];[1]adelay=36000|36000,volume=0.4[c];[m][c]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.5:level=false,volume=0.8dB,atrim=0:$DUR[out]" \
  -map "[out]" "$W/mix.wav"

ffmpeg -v error -y -i "$W/base.mp4" -framerate 30 -i "$W/frames/f_%05d.png" -i "$W/mix.wav" \
  -filter_complex "[0:v]eq=brightness=0.01:saturation=1.05:contrast=1.03,colorbalance=rs=0.02:bs=-0.02[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]" \
  -map "[o]" -map 2:a -c:v libx264 -preset slow -crf 20 -r 30 -c:a aac -b:a 192k -t $DUR -movflags +faststart "$W/final.mp4"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$W/final.mp4"
