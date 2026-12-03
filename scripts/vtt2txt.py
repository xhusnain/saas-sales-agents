#!/usr/bin/env python3
"""Turn YouTube .vtt captions (+ info.json) into one clean text file per video."""
import json, re, sys, pathlib, html
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
for vtt in sorted(src.glob('*/*.vtt')):
    ch = vtt.parent.name; stem = vtt.name.split('.')[0]
    dst = out / ch / (stem + '.txt')
    if dst.exists(): continue
    lines = []
    for l in vtt.read_text(errors='ignore').splitlines():
        if '-->' in l or not l.strip() or l.startswith(('WEBVTT', 'Kind:', 'Language:')): continue
        l = html.unescape(re.sub(r'<[^>]+>', '', l)).strip()
        if l and (not lines or lines[-1] != l): lines.append(l)
    meta = {}
    ij = vtt.parent / (stem + '.info.json')
    if ij.exists():
        try: meta = json.loads(ij.read_text())
        except Exception: pass
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(f"# {meta.get('title', stem)}\nChannel: {meta.get('channel', ch)}\nURL: https://www.youtube.com/watch?v={meta.get('id', stem[9:])}\nDate: {stem[:8]}  Duration: {meta.get('duration')}s  Views: {meta.get('view_count')}\n\n" + ' '.join(lines) + '\n')
