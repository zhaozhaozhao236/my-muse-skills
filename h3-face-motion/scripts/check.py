#!/usr/bin/env python3
"""H3 Face Motion preflight: LoRA variant <-> mesh color mode pairing etc."""
import json, sys

PAIR = {"384p": "per_person", "512p": "gnm_studio"}

def ver_tuple(v):
    parts = []
    for p in str(v).strip().lstrip("v").split("."):
        digits = "".join(c for c in p if c.isdigit())
        parts.append(int(digits) if digits else 0)
    return tuple(parts + [0] * (3 - len(parts)))

def main(path):
    cfg = json.load(open(path, encoding="utf-8"))
    fails, warns = [], []
    variant = str(cfg.get("lora_variant", "")).lower()
    mode = cfg.get("color_mode", "")
    if variant not in PAIR:
        fails.append(f"lora_variant 须为 384p 或 512p，当前 {variant!r}")
    elif PAIR[variant] != mode:
        fails.append(f"{variant} LoRA 须配 color_mode={PAIR[variant]}，当前 {mode!r}（配反=网格分布不一致）")
    if ver_tuple(cfg.get("mfm_version", "0")) < (0, 9, 0):
        fails.append(f"ComfyUI-MFM 须 >=0.9.0，当前 {cfg.get('mfm_version')!r}")
    if "face_motion:" not in str(cfg.get("prompt", "")):
        fails.append("提示词缺触发词 face_motion:")
    if cfg.get("source_fps") != 24:
        fails.append(f"驱动视频须转 24fps，当前 {cfg.get('source_fps')!r}")
    w, h = cfg.get("width", 0), cfg.get("height", 0)
    if not (isinstance(w, int) and isinstance(h, int) and w % 32 == 0 and h % 32 == 0 and w > 0 and h > 0):
        fails.append(f"画布宽高须为 32 倍数，当前 {w}x{h}")
    elif w * h > 900_000:
        warns.append(f"画布 {w}x{h} 约 {w*h/1e6:.2f}MP，高于指南约 0.5MP 量级，先小样")
    pics = cfg.get("reference_pictures", 0)
    if pics not in (1, 2):
        fails.append(f"参考图须 1-2 张且与 Picture 编号对应，当前 {pics!r}")
    strength = cfg.get("lora_strength", 1.0)
    if strength != 1.0:
        warns.append(f"LoRA 强度 {strength} 非起步值 1.0（指南 1.0 / 作者工作流注 2.0），须先小样对比")
    if cfg.get("face_type") != "real_human":
        fails.append("Face Motion 只适用于真人脸，动漫/强风格化大概率失效")
    if not cfg.get("consent_confirmed"):
        fails.append("未确认人物照片与驱动视频已获本人同意")
    for msg in warns:
        print("WARN:", msg)
    for msg in fails:
        print("FAIL:", msg)
    if fails:
        print(f"RESULT: FAIL ({len(fails)} 项)，改完重跑，不许提交")
        return 1
    print("RESULT: PASS，可以提交小样")
    return 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: check.py config.json"); sys.exit(2)
    sys.exit(main(sys.argv[1]))
