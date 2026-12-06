#!/bin/bash
# Video 04 — ghép: tour set Noel (video chủ kênh gửi 06/12) + Video 03 LAST CALL. 42,5s, 9:16.
# Cần: work/04-.../tour.mov (video chủ kênh) và work/03-christmas-mini/final.mp4 (đã render).
# usage: bash projects/04-christmas-tour-last-call/render.sh
set -e
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
W=$ROOT/work/04-christmas-tour-last-call
V3=$ROOT/work/03-christmas-mini/final.mp4
SND="$ROOT/tai-nguyen/My Video Editing/assets/sounds/Sounds"
T=22.5          # độ dài phần tour (cắt đúng phách 120 bpm)
DUR=42.5

# 1) hình: tour (giữ màu & chữ gốc) + Video 03 (bỏ tiếng cũ)
ffmpeg -v error -y -i "$W/tour.mov" -i "$V3" -filter_complex \
  "[0:v]trim=0:$T,setpts=PTS-STARTPTS,fps=30,scale=1080:1920,setsar=1,format=yuv420p[a];\
[1:v]setpts=PTS-STARTPTS,fps=30,scale=1080:1920,setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v]" \
  -map "[v]" -c:v libx264 -preset slow -crf 20 -an "$W/video.mp4"

# 2) nhạc liền mạch cả video + SFX của phần Video 03 dời sau $T giây
python3 "$ROOT/pipeline/music.py" "$W/music.wav" $DUR 120 5 xmas
ms() { python3 -c "print(int(($T+$1)*1000))"; }
ffmpeg -v error -y -i "$W/music.wav" \
  -i "$SND/Pops/11-bubble-pop.wav" -i "$SND/Swishes/21-soft-slide.wav" -i "$SND/Chimes/31-gentle-success.wav" \
  -filter_complex "[0]volume=0.8[m];\
[1]adelay=$(ms 0.1)|$(ms 0.1),volume=0.6[a];[2]adelay=$(ms 6.75)|$(ms 6.75),volume=0.45[b];[3]adelay=$(ms 16.5)|$(ms 16.5),volume=0.5[c];\
[m][a][b][c]amix=inputs=4:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.5:level=false,volume=0.8dB,atrim=0:$DUR[out]" \
  -map "[out]" "$W/mix.wav"

# 3) xuất
ffmpeg -v error -y -i "$W/video.mp4" -i "$W/mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t $DUR -movflags +faststart "$W/final.mp4"
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact "$W/final.mp4"
