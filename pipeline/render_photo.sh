#!/bin/bash
# Ảnh thành phẩm -> đoạn video 1080x1920@30: ảnh in viền trắng, nghiêng nhẹ, đẩy vào chậm, nền là chính ảnh làm mờ.
# usage: render_photo.sh <work_dir> <n> <photo.jpg> <out_dur> <rot_deg>
W=$1; n=$2; img=$3; d=$4; r=$5; F=$(python3 -c "print(round($d*30))")
mkdir -p "$W/seg" "$W/tmp"
# ảnh in: vừa khung 940x1400, viền trắng 22px
ffmpeg -v error -y -i "$img" -vf "scale=940:1400:force_original_aspect_ratio=decrease,pad=iw+44:ih+44:22:22:white" "$W/tmp/p$n.png"
ffmpeg -v error -y -loop 1 -framerate 30 -i "$img" -loop 1 -framerate 30 -i "$W/tmp/p$n.png" -filter_complex "\
[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.06:saturation=0.9[bg];\
[1:v]format=rgba,rotate=$r*PI/180:c=none:ow=rotw($r*PI/180):oh=roth($r*PI/180),scale=w='trunc(iw*(1+0.05*t/$d)/2)*2':h=-2:eval=frame[fg];\
[bg][fg]overlay=x=(W-w)/2:y=(H-h)/2-40:eval=frame,format=yuv420p,setsar=1" \
 -frames:v $F -r 30 -c:v libx264 -preset fast -crf 17 "$W/seg/$n.mp4"
echo "photo $n done"
