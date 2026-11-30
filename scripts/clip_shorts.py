#!/usr/bin/env python3
"""Cut a long video into vertical Shorts (1080x1920, under 60s) with ffmpeg.

Usage:
  python3 clip_shorts.py INPUT.mp4 --out out_dir --clips clips.json --mode crop
  python3 clip_shorts.py INPUT.mp4 --out out_dir --auto --max-clips 3 --clip-seconds 30

clips.json format:
  [{"start": 12, "end": 42, "title": "Why hooks matter"},
   {"start": 90, "end": 135, "title": "Three editing mistakes"}]

Modes:
  crop - centre-crop to 9:16 (best for talking head)
  blur - blurred 9:16 background with the full frame fitted inside
"""
import argparse, json, os, subprocess, sys

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"Command failed: {' '.join(cmd)}\n{r.stderr[-2000:]}")
    return r

def probe(path):
    r = run(["ffprobe", "-v", "quiet", "-print_format", "json",
             "-show_format", "-show_streams", path])
    d = json.loads(r.stdout)
    video = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    if not video:
        raise SystemExit("No video track found in source")
    return {
        "duration": float(d["format"].get("duration", 0)),
        "width": int(video["width"]),
        "height": int(video["height"]),
        "has_audio": audio is not None,
    }

def slug(text):
    s = "".join(c if c.isalnum() else "-" for c in text.lower()).strip("-")
    while "--" in s:
        s = s.replace("--", "-")
    return s[:40] or "clip"

def auto_clips(duration, max_clips, clip_seconds):
    clips = []
    start = 0.0
    n = 0
    while start + 5 < duration and n < max_clips:
        end = min(start + clip_seconds, duration)
        if end - start < 15:
            break
        clips.append({"start": start, "end": end,
                      "title": f"Short {n + 1}"})
        start = end
        n += 1
    return clips

def build_filter(mode, has_audio):
    if mode == "blur":
        vf = ("split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,"
              "crop=1080:1920,gblur=sigma=25[bg];[b]scale=1080:1080:force_original_aspect_ratio=decrease[fg];"
              "[bg][fg]overlay=(W-w)/2:(H-h)/2,scale=1080:1920,fps=30,"
              "fade=t=in:st=0:d=0.3,fade=t=out:st=0:d=0.3")
        # fade-out start is fixed after trim in the filter chain below; keep simple fade in only for blur path
        vf = ("split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,"
              "crop=1080:1920,gblur=sigma=25[bg];[b]scale=1080:1080:force_original_aspect_ratio=decrease[fg];"
              "[bg][fg]overlay=(W-w)/2:(H-h)/2,scale=1080:1920,fps=30,fade=t=in:st=0:d=0.3")
    else:
        vf = ("crop=ih*9/16:ih,scale=1080:1920,fps=30,fade=t=in:st=0:d=0.3")
    return vf

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--out", required=True)
    ap.add_argument("--clips", help="JSON file with start/end/title per clip")
    ap.add_argument("--auto", action="store_true")
    ap.add_argument("--max-clips", type=int, default=3)
    ap.add_argument("--clip-seconds", type=int, default=30)
    ap.add_argument("--mode", choices=["crop", "blur"], default="crop")
    args = ap.parse_args()

    info = probe(args.input)
    print(f"Source: {info['duration']:.1f}s {info['width']}x{info['height']} audio={info['has_audio']}")

    if args.clips:
        with open(args.clips) as f:
            clips = json.load(f)
    elif args.auto:
        clips = auto_clips(info["duration"], args.max_clips, args.clip_seconds)
    else:
        raise SystemExit("Provide --clips file or --auto")

    os.makedirs(args.out, exist_ok=True)
    manifest = []
    for i, c in enumerate(clips, 1):
        start = float(c["start"]); end = float(c["end"])
        dur = end - start
        if dur < 5 or dur > 59:
            print(f"Skip clip {i}: duration {dur:.1f}s is outside 5 to 59s")
            continue
        if start < 0 or end > info["duration"] + 0.5:
            print(f"Skip clip {i}: out of range")
            continue
        title = c.get("title", f"Short {i}")
        out = os.path.join(args.out, f"{i:02d}-{slug(title)}.mp4")
        vf = build_filter(args.mode, info["has_audio"])
        cmd = ["ffmpeg", "-y", "-ss", str(start), "-i", args.input,
               "-t", str(dur), "-vf", vf,
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
               "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
        if info["has_audio"]:
            cmd += ["-af", "afade=t=in:st=0:d=0.3", "-c:a", "aac", "-b:a", "128k"]
        else:
            cmd += ["-an"]
        cmd += [out]
        print(f"Cutting clip {i}: {start}s to {end}s -> {out}")
        run(cmd)
        # verify
        v = probe(out)
        assert v["width"] == 1080 and v["height"] == 1920, f"Bad size {v['width']}x{v['height']}"
        assert v["duration"] <= 60.5, f"Too long {v['duration']}"
        manifest.append({
            "file": os.path.basename(out),
            "title": title,
            "start": start, "end": end,
            "duration_seconds": round(v["duration"], 2),
            "size": "1080x1920",
            "description": c.get("description", ""),
            "hashtags": c.get("hashtags", ["#Shorts"]),
        })
        print(f"OK clip {i}: {v['duration']:.1f}s 1080x1920")

    with open(os.path.join(args.out, "manifest.json"), "w") as f:
        json.dump({"source": os.path.basename(args.input), "mode": args.mode,
                   "clips": manifest}, f, indent=2, ensure_ascii=False)
    print(f"Done: {len(manifest)} Shorts in {args.out}")

if __name__ == "__main__":
    main()
