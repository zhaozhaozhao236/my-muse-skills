#!/usr/bin/env python3
"""One-call short-video finishing: vertical 9:16 + loudness + verify. Local ffmpeg only, no network."""
import argparse, json, os, re, subprocess, sys

SECRET = re.compile(r"(^\.env|secret|credential|cookie|token|\.pem$|\.key$)", re.I)

def probe(path):
    r = subprocess.run(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",path],
                       capture_output=True, text=True)
    if r.returncode: raise SystemExit(f"ffprobe failed: {r.stderr.strip()}")
    return json.loads(r.stdout)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input"); ap.add_argument("output")
    ap.add_argument("--width", type=int, default=1080); ap.add_argument("--height", type=int, default=1920)
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--overwrite", action="store_true")
    a = ap.parse_args()
    if SECRET.search(os.path.basename(a.input)):
        print("BLOCK: refusing secret-like input name"); return 20
    if not os.path.isfile(a.input):
        print("BLOCK: input not found"); return 20
    if os.path.exists(a.output) and not a.overwrite:
        print("BLOCK: output exists (use --overwrite)"); return 20
    src = probe(a.input)
    has_audio = any(s.get("codec_type")=="audio" for s in src.get("streams",[]))
    vf = (f"scale={a.width}:{a.height}:force_original_aspect_ratio=decrease,"
          f"pad={a.width}:{a.height}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30")
    cmd = ["ffmpeg","-y","-i",a.input,"-vf",vf,"-c:v","libx264","-pix_fmt","yuv420p","-r","30"]
    if has_audio:
        cmd += ["-af", f"loudnorm=I={a.lufs}:TP=-1.5:LRA=11", "-c:a","aac","-b:a","160k"]
    else:
        cmd += ["-an"]
    cmd += ["-movflags","+faststart", a.output]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print("FAIL ffmpeg:", r.stderr[-800:]); return 1
    out = probe(a.output)
    v = next((s for s in out["streams"] if s.get("codec_type")=="video"), {})
    dur = float(out["format"].get("duration",0))
    checks = {
        "resolution": [v.get("width"), v.get("height")] == [a.width, a.height],
        "duration_gt_0": dur > 0,
        "audio_present": any(s.get("codec_type")=="audio" for s in out["streams"]) == has_audio,
        "file_nonempty": os.path.getsize(a.output) > 0,
    }
    print(json.dumps({"output":a.output,"width":v.get("width"),"height":v.get("height"),
                      "duration_s":round(dur,3),"bytes":os.path.getsize(a.output),
                      "checks":checks,"passed":all(checks.values())}, ensure_ascii=False))
    return 0 if all(checks.values()) else 1

if __name__ == "__main__":
    sys.exit(main())
