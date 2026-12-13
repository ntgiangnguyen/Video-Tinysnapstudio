#!/bin/bash
# Dựng video dọc 9:16 từ edl.txt của một project (không voice): cắt cảnh + zoom + tua nhanh, chuyển cảnh, ảnh final,
# chữ (graphics.py), nhạc hộp nhạc (music_lullaby.py) + chime kết.
# usage: bash pipeline/render_edl.sh <project_dir> <work_dir>
#   <project_dir>/cfg.sh : SRC="dir1 dir2" (tìm clip), PH=<thư mục ảnh>, BPM=90, SEED=1, XMAS="" | "xmas"
#   <project_dir>/edl.txt: dòng clip  : n file start dur [zoom cx cy] [speed]   (dur = độ dài trên video; speed>1 = tua nhanh)
#                          dòng ảnh   : P n photo dur rot
#                          chuyển cảnh: dòng "X n wiperight 0.6" = vào cảnh n bằng xfade (mặc định cắt thẳng)
#   <project_dir>/graphics.py <work_dir> <t_end> <dur>  (t_end = lúc bắt đầu cảnh cuối)
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
P=$(cd "$1" && pwd); W=$2; mkdir -p "$W/seg" "$W/frames"; rm -f "$W"/seg/*.mp4
SRC=""; PH=""; BPM=90; SEED=1; XMAS=""
. "$P/cfg.sh"
SND="$ROOT/tai-nguyen/My Video Editing/assets/sounds/Sounds"
find_src() { for d in $SRC; do [ -f "$ROOT/$d/$1" ] && { echo "$ROOT/$d/$1"; return; }; done; echo "missing $1" >&2; exit 1; }

sed "s/#.*//" "$P/edl.txt" | while read a b c d e f g h; do
  [ -z "$a" ] && continue
  [ "$a" = X ] && continue
  if [ "$a" = P ]; then
    bash "$ROOT/pipeline/render_photo.sh" "$W" "$b" "$ROOT/$PH/$c.jpg" "$d" "$e" < /dev/null
  else
    z=${e:-1}; cx=${f:-0.5}; cy=${g:-0.5}; sp=${h:-1}; F=$(python3 -c "print(round($d*30))"); T=$(python3 -c "print($d*$sp+0.2)")
    ffmpeg -v error -y -ss "$c" -t "$T" -i "$(find_src "$b")" -an \
      -vf "setpts=PTS/$sp,fps=30,scale=1080*$z:1920*$z:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*$cx:(ih-1920)*$cy,setsar=1" \
      -frames:v $F -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p "$W/seg/$a.mp4" < /dev/null
    echo "seg $a"
  fi
done

# ghép: cắt thẳng hoặc xfade theo dòng X
python3 - "$P/edl.txt" "$W" <<'EOF'
import sys, subprocess, glob, os, json
edl, W = sys.argv[1], sys.argv[2]
X = {}
for ln in open(edl):
    t = ln.split("#")[0].split()
    if t and t[0] == "X": X[t[1]] = (t[2], float(t[3]))
segs = sorted(glob.glob(f"{W}/seg/*.mp4"))
dur = lambda f: float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
ins, fc, cur, total = [], [], "[s0]", 0.0
for i, s in enumerate(segs):
    ins += ["-i", s]; d = dur(s); n = os.path.basename(s)[:-4]
    fc.append(f"[{i}:v]fps=30,settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[s{i}]")
    if i == 0: total = d; continue
    out = f"[v{i}]"
    if n in X:
        tr, td = X[n]; fc.append(f"{cur}[s{i}]xfade=transition={tr}:duration={td}:offset={total-td:.3f}{out}"); total += d - td
    else:
        fc.append(f"{cur}[s{i}]concat=n=2:v=1:a=0{out}"); total += d
    cur = out
    last_start = total - d
fc.append(f"{cur}format=yuv420p[o]")
subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",";".join(fc),"-map","[o]","-r","30","-c:v","libx264","-preset","fast","-crf","16",f"{W}/base.mp4"], check=True)
json.dump({"dur": round(total, 3), "t_end": round(last_start, 3)}, open(f"{W}/timing.json","w"))
print("base", total, "last scene at", last_start)
EOF
DUR=$(python3 -c "import json;print(json.load(open('$W/timing.json'))['dur'])")
TE=$(python3 -c "import json;print(json.load(open('$W/timing.json'))['t_end'])")

python3 "$P/graphics.py" "$W" $TE $DUR
rm -f "$W"/frames/f_*.png
NF=$(python3 -c "print(round($DUR*30))")
node "$ROOT/pipeline/gfx/render.js" "$W/overlay.html" "$W/frames" 30 0 $NF

python3 "$ROOT/pipeline/music_lullaby.py" "$W/music.wav" $DUR $BPM $SEED $XMAS
CH=$(python3 -c "print(int($TE*1000))")
ffmpeg -v error -y -i "$W/music.wav" -i "$SND/Chimes/31-gentle-success.wav" \
  -filter_complex "[0]volume=0.85[m];[1]adelay=$CH|$CH,volume=0.4[c];[m][c]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.5:level=false,volume=0.8dB,atrim=0:$DUR[out]" \
  -map "[out]" "$W/mix.wav"

ffmpeg -v error -y -i "$W/base.mp4" -framerate 30 -i "$W/frames/f_%05d.png" -i "$W/mix.wav" \
  -filter_complex "[0:v]eq=brightness=0.01:saturation=1.05:contrast=1.03,colorbalance=rs=0.02:bs=-0.02[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]" \
  -map "[o]" -map 2:a -c:v libx264 -preset slow -crf 20 -r 30 -c:a aac -b:a 192k -t $DUR -movflags +faststart "$W/final.mp4"
ffprobe -v error -show_entries format=duration -of compact "$W/final.mp4"
