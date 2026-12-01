#!/usr/bin/env bash
# Join scenes/scNN.mp4 in order, then add music. Writes out/<NAME>_launch_silent.mp4 and out/<NAME>_launch.mp4
# Usage: assemble.sh NAME [music-file]
set -euo pipefail
NAME="$1"; MUSIC="${2:-}"; mkdir -p out
ls scenes/sc[0-9][0-9].mp4 | sort | sed "s/.*/file '&'/" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy out/silent.tmp.mp4 && mv out/silent.tmp.mp4 "out/${NAME}_launch_silent.mp4"
if [ -n "$MUSIC" ]; then
  ffmpeg -v error -y -i "out/${NAME}_launch_silent.mp4" -i "$MUSIC" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k \
    -shortest -movflags +faststart out/m.tmp.mp4 && mv out/m.tmp.mp4 "out/${NAME}_launch.mp4"
fi
for f in out/${NAME}_launch*.mp4; do echo "$f"; ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of compact "$f"; done
F=$(ls out/${NAME}_launch*.mp4 | head -1)
ffmpeg -v error -y -i "$F" -vf "fps=1/3,scale=480:-1,tile=4x6" -frames:v 1 final_sheet.jpg && echo "QA sheet: final_sheet.jpg"
