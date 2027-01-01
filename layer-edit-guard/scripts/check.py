#!/usr/bin/env python3
"""图层局部修图守门: 提交ComfyUI/Qwen-Image局部编辑前查选区/模式/提示词/许可/不覆盖原图. 零依赖不联网."""
import json, sys
MODES={"fill_add","fill_edit","harmonize","replace_bg","vary","upscale"}
# 明确非商用权重(页面明示): 商用任务直接拦
NONCOMMERCIAL={"fibo-2.0","tessera","qwen-audio-3.1-jev","bria-rmbg-3.0"}
def main(p):
    try: j=json.load(open(p,encoding="utf-8"))
    except Exception as e: print(json.dumps({"verdict":"BLOCK","issues":[f"JSON读不了:{e}"]},ensure_ascii=False)); return 20
    block=[]; warn=[]
    mode=j.get("mode")
    if mode not in MODES: block.append(f"mode须为{sorted(MODES)}之一,现为{mode!r}")
    W,H=j.get("canvas_w"),j.get("canvas_h")
    if not (isinstance(W,int) and isinstance(H,int) and W>0 and H>0): block.append("canvas_w/canvas_h须为正整数")
    sel=j.get("selection")
    if mode in {"fill_add","fill_edit","harmonize"}:
        if not isinstance(sel,dict): block.append(f"{mode}必须给selection选区(x/y/w/h)")
        elif isinstance(W,int) and isinstance(H,int):
            x,y,w,h=[sel.get(k) for k in ("x","y","w","h")]
            if not all(isinstance(v,(int,float)) for v in (x,y,w,h)) or w<=0 or h<=0: block.append("选区x/y/w/h须为正数")
            else:
                if x<0 or y<0 or x+w>W or y+h>H: block.append("选区超出画布")
                ratio=(w*h)/(W*H)
                if ratio>0.8: block.append(f"选区占{ratio:.0%}>80%: 这是整图重生成不是局部修图,脸/字必漂")
                elif ratio<0.005: warn.append(f"选区仅占{ratio:.2%}: 太小模型看不清,建议放大选区留上下文")
                if min(w,h)<64: warn.append("选区短边<64px: 生成细节不足,先裁切放大再修")
            feather=sel.get("feather_px",0)
            if not feather: warn.append("未设羽化feather_px: 接缝易硬,建议8-32px")
    prompt=(j.get("prompt") or "").strip()
    if mode in {"fill_edit","replace_bg"} and not prompt: block.append(f"{mode}必须写提示词(改什么/新背景是什么)")
    if mode=="fill_add" and not prompt: warn.append("fill_add空提示词=生成式填充补全 surroundings,确认这正是你要的")
    if mode=="vary" and j.get("strength") not in {"subtle","strong"}: block.append("vary必须选strength: subtle或strong")
    if mode=="harmonize" and not j.get("has_cutout_layer"): block.append("harmonize须先贴好抠图层(has_cutout_layer=true)再融光影")
    if mode=="replace_bg" and not j.get("keep_subject_mask"): warn.append("replace_bg建议keep_subject_mask=true: 主体与背景分两层、mask可编辑")
    if not j.get("output_as_new_layer"): block.append("output_as_new_layer必须为true: 结果回新图层,永不覆盖原图")
    if j.get("overwrite_original"): block.append("overwrite_original=true禁止: 原图必须保留可回退")
    model=str(j.get("model","")).lower()
    if not model: block.append("必须写model(用哪个免费模型跑)")
    if j.get("commercial_use") and any(k in model for k in NONCOMMERCIAL):
        block.append(f"模型{model}为非商用许可,商用任务禁止(换Qwen-Image等可商用链并先核许可)")
    if j.get("reference_image") and mode=="fill_add": pass
    seed=j.get("seed")
    if seed is None: warn.append("未固定seed: 无法复现/微调,建议写死seed")
    verdict="BLOCK" if block else ("WARN" if warn else "PASS")
    print(json.dumps({"verdict":verdict,"block":block,"warn":warn},ensure_ascii=False,indent=1))
    return 20 if block else (10 if warn else 0)
if __name__=="__main__":
    if len(sys.argv)!=2: print("用法: check.py job.json"); sys.exit(20)
    sys.exit(main(sys.argv[1]))
