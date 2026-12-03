#!/bin/sh
# Re-fetch captions for videos whose info.json exists but no .vtt (e.g. refused with HTTP 429).
R=$(cd "$(dirname "$0")/.." && pwd)
for D in "$R"/data/captions/*/; do
  for j in "$D"*.info.json; do
    [ -e "$j" ] || continue; b=${j%.info.json}; ls "$b".*vtt >/dev/null 2>&1 && continue
    id=${b##*_}; [ ${#id} -eq 11 ] || continue
    sed -i '' "/ $id\$/d" "$D/archive.txt" 2>/dev/null
    yt-dlp -i --skip-download --write-subs --write-auto-subs --sub-langs en --sub-format vtt --sleep-subtitles 5 \
      -o "${b}.%(ext)s" "https://www.youtube.com/watch?v=$id" >> "$D/repair.log" 2>&1
    echo "youtube $id" >> "$D/archive.txt"; sleep 3
  done
done
