#!/bin/bash
# Cắt 1 cảnh cho video không voice (vlog nhạc nền). Ra đúng out_dur giây, 1080x1920@30.
# usage: render_clip.sh <work_dir> <n> <src> <start> <src_dur> <out_dur> <timelapse|normal>
W=$1; n=$2; src=$3; ss=$4; sd=$5; od=$6; mode=$7
F=$(python3 -c "print(round($od*30))")
sp=$(python3 -c "print($sd/$od)")
base="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
mkdir -p "$W/seg"
if [ "$mode" = timelapse ]; then
  ffmpeg -v error -y -skip_frame nokey -ss "$ss" -t "$sd" -i "$W/src/$src" -an \
    -vf "setpts=(PTS-STARTPTS)/$sp,fps=30,$base,setsar=1" -frames:v $F -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p "$W/seg/$n.mp4"
else
  ffmpeg -v error -y -ss "$ss" -t "$sd" -i "$W/src/$src" -an \
    -vf "setpts=(PTS-STARTPTS)/$sp,fps=30,$base,setsar=1" -frames:v $F -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p "$W/seg/$n.mp4"
fi
echo "seg $n $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$W/seg/$n.mp4") khung (cần $F)"
