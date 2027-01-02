#!/usr/bin/env python3
"""Music-reactive fractal background frames. Stdlib + Pillow only, no network.
Mechanisms adapted (own implementation): preset worlds as parameter templates,
audio RMS -> zoom/palette mapping, single-command render with readback check.
"""
import argparse, json, math, os, struct, sys, wave

PRESETS = {
    "nebula":  {"c": (-0.8, 0.156), "palette": [(10,10,40),(60,20,120),(180,60,200),(255,200,255)], "zoom": 1.0},
    "copper":  {"c": (-0.4, 0.6),   "palette": [(20,8,4),(120,50,20),(220,130,60),(255,230,190)], "zoom": 1.1},
    "abyss":   {"c": (0.285, 0.01), "palette": [(2,12,24),(0,70,110),(0,180,200),(220,255,255)], "zoom": 0.9},
    "ember":   {"c": (-0.70176, -0.3842), "palette": [(16,4,4),(140,30,10),(240,120,30),(255,240,200)], "zoom": 1.0},
    "jade":    {"c": (-0.835, -0.2321), "palette": [(4,20,14),(10,110,80),(80,220,160),(240,255,240)], "zoom": 1.05},
    "violet":  {"c": (-0.7269, 0.1889), "palette": [(14,6,32),(70,40,160),(160,100,255),(255,240,255)], "zoom": 0.95},
}
SECRET_HINTS = ("secret", "token", "cookie", "password", ".env", "credential", "private_key")

def rms_per_frame(path, n_frames):
    if not path:
        # synthetic beat: smooth pulse, deterministic
        return [0.5 + 0.5 * math.sin(i / max(1, n_frames) * math.pi * 4) ** 2 for i in range(n_frames)]
    with wave.open(path, "rb") as w:
        n, ch, sw, rate = w.getnframes(), w.getnchannels(), w.getsampwidth(), w.getframerate()
        if sw != 2:
            raise SystemExit("only 16-bit WAV supported; convert first")
        raw = w.readframes(n)
    samples = struct.unpack("<%dh" % (len(raw) // 2), raw)
    if ch > 1:
        samples = samples[::ch]
    per = max(1, len(samples) // n_frames)
    out = []
    for i in range(n_frames):
        seg = samples[i * per:(i + 1) * per] or (0,)
        out.append(math.sqrt(sum(s * s for s in seg) / len(seg)) / 32768.0)
    peak = max(out) or 1.0
    return [v / peak for v in out]

def lerp_palette(pal, t):
    t = min(0.999, max(0.0, t)) * (len(pal) - 1)
    i, f = int(t), t - int(t)
    a, b = pal[i], pal[min(i + 1, len(pal) - 1)]
    return tuple(int(a[k] + (b[k] - a[k]) * f) for k in range(3))

def render(args):
    from PIL import Image
    if any(h in os.path.basename(args.out_dir).lower() for h in SECRET_HINTS):
        print("REFUSE secret-like output name"); return 20
    if os.path.exists(args.out_dir) and os.listdir(args.out_dir) and not args.force:
        print("REFUSE out_dir not empty (use --force)"); return 20
    if not (16 <= args.width <= 1080 and 16 <= args.height <= 1920 and 1 <= args.frames <= 240):
        print("REFUSE size/frames out of bounds"); return 20
    preset = PRESETS[args.preset]
    levels = rms_per_frame(args.wav, args.frames)
    os.makedirs(args.out_dir, exist_ok=True)
    for fi, level in enumerate(levels):
        zoom = preset["zoom"] * (1.0 + 0.35 * level) * (1.0 + 0.15 * fi / max(1, args.frames))
        cx, cy = preset["c"]
        # slight c drift with level = shape morph, palette shift = light reaction
        c = complex(cx + 0.02 * (level - 0.5), cy + 0.02 * math.sin(fi / 6.0))
        img = Image.new("RGB", (args.width, args.height))
        px = img.load()
        scale = 3.0 / zoom
        for y in range(args.height):
            zy0 = (y / args.height - 0.5) * scale * args.height / args.width
            for x in range(args.width):
                z = complex((x / args.width - 0.5) * scale, zy0)
                it = 0
                while it < args.max_iter and z.real * z.real + z.imag * z.imag < 4.0:
                    z = z * z + c; it += 1
                t = it / args.max_iter
                px[x, y] = lerp_palette(preset["palette"], (t + 0.25 * level) % 1.0) if it < args.max_iter else (0, 0, 0)
        img.save(os.path.join(args.out_dir, "frame_%04d.png" % fi))
    # readback verification
    files = sorted(f for f in os.listdir(args.out_dir) if f.endswith(".png"))
    ok = len(files) == args.frames
    if ok:
        with Image.open(os.path.join(args.out_dir, files[0])) as im:
            ok = im.size == (args.width, args.height)
    print(json.dumps({"preset": args.preset, "frames": len(files), "size": [args.width, args.height],
                      "levels_min": round(min(levels), 3), "levels_max": round(max(levels), 3), "readback_ok": ok}))
    return 0 if ok else 10

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--preset", choices=sorted(PRESETS), default="nebula")
    p.add_argument("--wav", default="", help="16-bit WAV for music reaction; empty = synthetic beat")
    p.add_argument("--frames", type=int, default=24)
    p.add_argument("--width", type=int, default=270)
    p.add_argument("--height", type=int, default=480)
    p.add_argument("--max-iter", type=int, default=64)
    p.add_argument("--out-dir", default="")
    p.add_argument("--force", action="store_true")
    p.add_argument("--list-presets", action="store_true")
    a = p.parse_args()
    if a.list_presets:
        print("\n".join(sorted(PRESETS))); return 0
    if not a.out_dir:
        p.error("--out-dir required unless --list-presets")
    return render(a)

if __name__ == "__main__":
    sys.exit(main())
