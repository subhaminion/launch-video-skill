#!/usr/bin/env bash
# Study a reference launch video: format, contact sheet, hard cuts, soundtrack.
# Usage: analyze_reference.sh path/to/reference.mp4 [outdir=ref]
set -euo pipefail
V="$1"; OUT="${2:-ref}"; mkdir -p "$OUT"
echo "== format"; ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of compact "$V"
ffmpeg -v error -y -i "$V" -vf "fps=1/3,scale=480:-1,tile=4x6" -frames:v 1 "$OUT/contact.jpg"
echo "== contact sheet: $OUT/contact.jpg (one frame every 3 s)"
echo "== hard cuts (s):"
ffmpeg -hide_banner -i "$V" -vf "scale=320:-1,select='gt(scene,0.2)',showinfo" -an -f null - 2>&1 \
  | grep -o 'pts_time:[0-9.]*' | cut -d: -f2 | tr '\n' ' '; echo
if ffprobe -v error -select_streams a -show_entries stream=codec_name -of csv=p=0 "$V" | grep -q .; then
  ffmpeg -v error -y -i "$V" -vn -c:a copy "$OUT/music.m4a" 2>/dev/null || ffmpeg -v error -y -i "$V" -vn "$OUT/music.m4a"
  echo "== soundtrack: $OUT/music.m4a (someone else's music: use as a temp track only)"
fi
