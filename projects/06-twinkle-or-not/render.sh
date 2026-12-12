#!/bin/bash
# Video 06 — twinkle or no twinkle? 12s, 9:16. usage: bash projects/06-twinkle-or-not/render.sh
# Ảnh lấy từ work/05-christmas-newborn/photos (xem projects/05-christmas-newborn/sources.txt)
set -e
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
P=$ROOT/projects/06-twinkle-or-not
W=$ROOT/work/06-twinkle-or-not
PH=$ROOT/work/05-christmas-newborn/photos
SND="$ROOT/tai-nguyen/My Video Editing/assets/sounds/Sounds"
DUR=16
mkdir -p "$W/seg" "$W/frames"

# 1) mỗi ảnh -> clip tĩnh: nền là chính ảnh làm mờ, ảnh 900x1350 ở (90,480)
still() {  # name photo dur
  ffmpeg -v error -y -loop 1 -framerate 30 -i "$PH/$2.jpg" -filter_complex "\
[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.08[bg];\
[0:v]scale=900:1350:force_original_aspect_ratio=increase,crop=900:1350[fg];\
[bg][fg]overlay=90:480,format=yuv420p,setsar=1" -t $3 -r 30 -c:v libx264 -preset fast -crf 16 "$W/seg/$1.mp4" < /dev/null
}
# Bản 4 (12/12): cặp classic → twinkle (3392, 3389), rồi 4 ảnh final đeo headband cầm quà (không twinkle)
still a 3392 3.0; still b 3392tw2 3.4; still c 3389 2.8; still d 3389tw 2.5
still e 3410 1.5; still f 3412 1.5; still g 3413 1.5; still h 3418b 2.6

# 2) quét lộ lấp lánh (wiperight 0.6s) + chuyển mờ giữa 2 ảnh
ffmpeg -v error -y $(for x in a b c d e f g h; do echo -i $W/seg/$x.mp4; done) -filter_complex "\
[0][1]xfade=transition=wiperight:duration=0.6:offset=2.4[x1];[x1][2]xfade=transition=fade:duration=0.4:offset=5.4[x2];\
[x2][3]xfade=transition=wiperight:duration=0.6:offset=7.6[x3];[x3][4]xfade=transition=fade:duration=0.3:offset=9.8[x4];\
[x4][5]xfade=transition=fade:duration=0.3:offset=11.0[x5];[x5][6]xfade=transition=fade:duration=0.3:offset=12.2[x6];\
[x6][7]xfade=transition=fade:duration=0.3:offset=13.4,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -preset fast -crf 16 -r 30 "$W/base.mp4"

# 3) đồ hoạ
python3 "$P/graphics.py" "$W"
rm -f "$W"/frames/f_*.png
node "$ROOT/pipeline/gfx/render.js" "$W/overlay.html" "$W/frames" 30 0 $((DUR*30))

# 4) nhạc Noel + tiếng lướt lúc quét + chime lấp lánh
python3 "$ROOT/pipeline/music.py" "$W/music.wav" $DUR 120 3 xmas
d() { echo "adelay=$1|$1"; }
ffmpeg -v error -y -i "$W/music.wav" -i "$SND/Swishes/21-soft-slide.wav" -i "$SND/Chimes/31-gentle-success.wav" \
  -filter_complex "[0]volume=0.8[m];[1]asplit=2[s1][s2];[2]asplit=3[k1][k2][k3];\
[s1]$(d 2400),volume=0.5[a1];[s2]$(d 7600),volume=0.5[a2];[k1]$(d 2700),volume=0.4[b1];[k2]$(d 7900),volume=0.4[b2];[k3]$(d 13600),volume=0.4[b3];\
[m][a1][a2][b1][b2][b3]amix=inputs=6:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.5:level=false,volume=0.8dB,atrim=0:$DUR[out]" \
  -map "[out]" "$W/mix.wav"

# 5) xuất (ảnh final đã chỉnh màu sẵn -> không grade thêm)
ffmpeg -v error -y -i "$W/base.mp4" -framerate 30 -i "$W/frames/f_%05d.png" -i "$W/mix.wav" \
  -filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[o]" \
  -map "[o]" -map 2:a -c:v libx264 -preset slow -crf 18 -r 30 -c:a aac -b:a 192k -t $DUR -movflags +faststart "$W/final.mp4"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$W/final.mp4"
