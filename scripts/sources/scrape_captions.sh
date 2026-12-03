#!/bin/sh
# Pull English captions (no audio) for every long video (>= 4 min) on each channel in channels.tsv.
# One channel at a time (YouTube rate-limits captions). Resumable: the per-channel archive skips videos already fetched.
R=$(cd "$(dirname "$0")/.." && pwd); export R
tr '\t' ' ' < "$R/scripts/sources/channels.tsv" | xargs -P 1 -L 1 sh -c 'slug=$0; url=$1; D="$R/data/captions/$slug"; mkdir -p "$D"; yt-dlp -i --skip-download --write-subs --write-auto-subs --sub-langs en --sub-format vtt --write-info-json --match-filter "duration >= 240" --download-archive "$D/archive.txt" --sleep-requests 2 --sleep-subtitles 8 --sleep-interval 2 --max-sleep-interval 5 -o "$D/%(upload_date)s_%(id)s.%(ext)s" "$url/videos" >> "$D/scrape.log" 2>&1; echo "$(date) done $slug $(ls "$D"/*.vtt 2>/dev/null | wc -l)" >> "$R/data/captions/progress.log"'
echo ALLDONE >> "$R/data/captions/progress.log"
