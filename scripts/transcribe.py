import sys, os, glob, json, mlx_whisper
root = sys.argv[1]
M = "mlx-community/whisper-large-v3-turbo"
for d in ("instagram", "youtube", "youtube-saadsell", "youtube-podcasts", "experts"):
    src = os.path.join(root, d); out = os.path.join(root, "transcripts", d); os.makedirs(out, exist_ok=True)
    for a in sorted(glob.glob(os.path.join(src, "*.m4a"))):
        base = os.path.basename(a)[:-4]; t = os.path.join(out, base + ".txt")
        if os.path.exists(t): continue
        r = mlx_whisper.transcribe(a, path_or_hf_repo=M, task="transcribe", condition_on_previous_text=False)
        info = {}
        j = os.path.join(src, base + ".info.json")
        if os.path.exists(j):
            k = json.load(open(j)); info = {x: k.get(x) for x in ("title","description","upload_date","duration","webpage_url","view_count")}
        with open(t, "w") as f:
            f.write(f"# {info.get('title') or base}\nURL: {info.get('webpage_url')}\nDate: {info.get('upload_date')}  Duration: {info.get('duration')}s  Views: {info.get('view_count')}  Lang: {r.get('language')}\n")
            if info.get("description"): f.write("Caption: " + info["description"].replace("\n"," ") + "\n")
            f.write("\n" + r["text"].strip() + "\n")
        print("done", d, base, flush=True)
