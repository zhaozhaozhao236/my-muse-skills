#!/usr/bin/env python3
"""H3 参数守门: 提交生成前拦步数/LoRA不匹配等已知废片坑。零依赖, 只读JSON。
用法: check.py config.json | workflow.json [--amd]
config字段: steps, turbo_lora(bool或名字), width,height,duration,mode,has_reference,model_file,gpu
ComfyUI workflow: 自动扫节点 widgets_values 里的 steps 与 lora 文件名(尽力而为, 扫不到报WARN)。
退出码: 0通过 1有FAIL 2用法/解析错误"""
import json,sys,re
def main():
    args=[a for a in sys.argv[1:] if not a.startswith('--')]
    amd='--amd' in sys.argv
    if len(args)!=1: print(__doc__); return 2
    try: d=json.load(open(args[0],encoding='utf-8'))
    except Exception as e: print(f"FAIL 解析: {e}"); return 2
    fails=[]; warns=[]
    steps=d.get('steps'); turbo=d.get('turbo_lora')
    model=str(d.get('model_file',''))
    # ComfyUI workflow 兜底扫描
    if steps is None and isinstance(d.get('nodes'),list):
        for n in d['nodes']:
            t=str(n.get('type','')); w=n.get('widgets_values') or []
            if 'Lora' in t:
                for v in w:
                    if isinstance(v,str) and 'turbo' in v.lower(): turbo=v
            if steps is None and ('Sampler' in t or 'Guider' in t):
                for v in w:
                    if isinstance(v,int) and 1<=v<=60: steps=v; break
            for v in w:
                if isinstance(v,str) and ('int8_convrot' in v or 'fp8' in v): model=v
        if steps is None: warns.append('workflow里没扫到steps, 请人工核采样节点')
    turbo_on = bool(turbo) and str(turbo).lower() not in ('false','none','')
    # 规则1 步数×Turbo匹配 (2026-12-28团舞20步挂4步turbo出噪点废片教训; Turbo档4/6/8, 原生20)
    if steps is not None:
        if turbo_on and steps not in (4,6,8):
            fails.append(f"步数{steps}挂Turbo LoRA({turbo}): Turbo只配4/6/8步, 20步必须摘掉Turbo")
        if not turbo_on and steps in (4,6,8):
            warns.append(f"步数{steps}没挂Turbo: 原生H3建议20步, 少步数无Turbo易糊/噪点")
        if steps>30: warns.append(f"步数{steps}偏高, 耗时翻倍收益小, 确认不是误填")
    else:
        warns.append('没给steps, 无法核步数×LoRA匹配')
    # 规则2 AMD int8_convrot (ComfyUI 0.49+ AMD路径出噪点, 用fp8_scaled)
    gpu=str(d.get('gpu','')).lower()
    if (amd or 'amd' in gpu or 'radeon' in gpu) and 'int8_convrot' in model:
        fails.append(f"AMD上用int8_convrot({model}): 已知噪点坑, 换fp8_scaled版")
    if 'int8_convrot' in model and not (amd or gpu):
        warns.append('模型含int8_convrot且没声明GPU: 若在AMD云机跑须换fp8_scaled')
    # 规则3 分辨率32倍数
    for k in ('width','height'):
        v=d.get(k)
        if isinstance(v,int) and v%32: fails.append(f"{k}={v}不是32倍数, H3 latent对齐要求32倍数")
    # 规则4 时长4-15s
    dur=d.get('duration')
    if isinstance(dur,(int,float)) and not (4<=dur<=15):
        fails.append(f"duration={dur}s超出H3单段4-15秒, 长片分段生成再拼")
    # 规则5 Ref2VA必须带参考
    mode=str(d.get('mode','')).lower()
    if 'ref' in mode and not d.get('has_reference'):
        fails.append('Ref2VA没带参考图/视频(has_reference=false): 人物会被改脸, 必须带参考')
    for w in warns: print('WARN',w)
    for f in fails: print('FAIL',f)
    if fails: print(f"结果: 不通过({len(fails)}项FAIL) 先改参数再提交, 别拿长跑批试错"); return 1
    print('结果: 通过 可以提交'); return 0
if __name__=='__main__': sys.exit(main())
