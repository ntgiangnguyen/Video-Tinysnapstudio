#!/bin/bash
# Video 02 — "Guess the final shot" (định dạng viral A: set trống → dựng set → bé → ảnh thành phẩm), 14s.
# usage: bash projects/02-guess-the-final-shot/render.sh
set -e
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
P=$ROOT/projects/02-guess-the-final-shot
W=$ROOT/work/02-guess-the-final-shot
SND="$ROOT/tai-nguyen/My Video Editing/assets/sounds/Sounds"
mkdir -p "$W/seg" "$W/frames"

# 1) cảnh quay — tốc độ thật, không tua
sed "s/#.*//" "$P/edl.txt" | while read n src ss dur _; do
  [ -z "$n" ] && continue
  bash "$ROOT/pipeline/render_clip.sh" "$W" "$n" "$src" "$ss" "$dur" "$dur" normal < /dev/null
done

# 1b) cảnh bé (08): phóng 1,4× quanh bé để bé không bị nhỏ trong khung rộng
Z=1.4; CX=0.40; CY=0.70
ffmpeg -v error -y -ss 18.5 -t 2.5 -i "$W/src/IMG_0692.MOV" -an \
  -vf "fps=30,scale=1080*$Z:1920*$Z:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*$CX/(1-1/$Z)*(1-1/$Z):(ih-1920)*$CY,setsar=1" \
  -frames:v 75 -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p "$W/seg/08.mp4" < /dev/null
echo "seg 08 phóng ${Z}×"

# 2) ảnh thành phẩm full màn hình, đẩy vào chậm; ảnh đầu mở bằng chớp flash trắng
sed "s/#.*//" "$P/photos_edl.txt" | while read n ph dur z fl; do
  [ -z "$n" ] && continue
  F=$(python3 -c "print(round($dur*30))")
  vf="scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1+($z-1)*on/$F':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$F:s=1080x1920:fps=30,setsar=1"
  [ "$fl" = 1 ] && vf="$vf,fade=t=in:st=0:d=0.4:color=white"
  ffmpeg -v error -y -loop 1 -i "$W/photos/$ph.jpg" -vf "$vf" -frames:v $F -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p "$W/seg/$n.mp4" < /dev/null
  echo "seg $n ảnh $ph"
done

# 3) ghép
ls "$W"/seg/*.mp4 | sort | sed "s|^|file '|;s|$|'|" > "$W/concat.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$W/concat.txt" -c copy "$W/base.mp4"

# 4) đồ hoạ
python3 "$P/graphics.py" "$W"
rm -f "$W"/frames/f_*.png
node "$ROOT/pipeline/gfx/render.js" "$W/overlay.html" "$W/frames" 30 0 420

# 5) nhạc + hiệu ứng âm thanh
python3 "$ROOT/pipeline/music.py" "$W/music.wav" 14 120 3
ffmpeg -v error -y -i "$W/music.wav" \
  -i "$SND/Pops/11-bubble-pop.wav" -i "$SND/Swishes/21-soft-slide.wav" \
  -i "$SND/Accents/41-soft-impact.wav" -i "$SND/Clicks/01-soft-ui-click.wav" -i "$SND/Chimes/31-gentle-success.wav" \
  -filter_complex "[0]volume=0.8[m];\
[1]adelay=100|100,volume=0.6[a];[2]adelay=7450|7450,volume=0.5[b];\
[3]adelay=9980|9980,volume=0.7[c];[4]adelay=9960|9960,volume=0.9[d];[5]adelay=10050|10050,volume=0.45[e];\
[m][a][b][c][d][e]amix=inputs=6:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.7:level=false,volume=-0.8dB,atrim=0:14[out]" \
  -map "[out]" "$W/mix.wav"

# 6) xuất
ffmpeg -v error -y -i "$W/base.mp4" -framerate 30 -i "$W/frames/f_%05d.png" -i "$W/mix.wav" \
  -filter_complex "[0:v]eq=brightness=0.015:saturation=1.06:contrast=1.03[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]" \
  -map "[o]" -map 2:a -c:v libx264 -preset slow -crf 20 -r 30 -c:a aac -b:a 192k -t 14 -movflags +faststart "$W/final.mp4"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$W/final.mp4"
