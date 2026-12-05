#!/bin/bash
# Fallback when YouTube captions are IP-blocked: download publisher audio and transcribe locally
# (mlx-whisper large-v3-turbo, Apple Silicon). Audio kept in /tmp only (bulk media not committed).
D="$(cd "$(dirname "$0")" && pwd)"; A=/tmp/ytaudio; mkdir -p $A /tmp/ffbin
[ -e /tmp/ffbin/ffmpeg ] || uv run --quiet --with imageio-ffmpeg python -c "import imageio_ffmpeg,os;os.symlink(imageio_ffmpeg.get_ffmpeg_exe(),'/tmp/ffbin/ffmpeg')"
while IFS='|' read -r id dur title; do
  [ "$id" = "FErNU1mQwEM" ] && break
  [ -f "$D/transcripts/$id.txt" ] && continue
  (cd $A && uv run --quiet --with yt-dlp yt-dlp -q -f "bestaudio[ext=m4a]/bestaudio" -o "%(id)s.%(ext)s" -- "$id") || { echo "DLFAIL $id"; continue; }
  PATH=/tmp/ffbin:$PATH uv run --quiet --with mlx-whisper python "$D/asr_transcribe.py" "$id" "$A/$id.m4a" "$D/transcripts/$id.txt" "$title" 2>&1 | grep -E "ASR done|Error"
done < "$D/video_list.txt"
echo ALLDONE
