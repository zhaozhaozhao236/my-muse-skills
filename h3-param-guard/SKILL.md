---
name: h3-param-guard
description: MiniMax H3 提交生成前参数守门。Use when 跑H3/ComfyUI生视频前核参数、排查噪点废片、改步数或换LoRA/量化版时。触发「H3参数检查」「跑H3前核参数」。
---
# H3参数守门
长跑批提交前必跑, 别拿一小时试错(2026-12-28团舞20步挂4步turbo LoRA跑56分钟全片噪点)。
## 用法
把本次参数写成JSON(steps/turbo_lora/width/height/duration/mode/has_reference/model_file/gpu), 或直接给ComfyUI workflow JSON:
`python3 scripts/check.py config.json` (AMD云机加 --amd)
退出码0才许提交; FAIL逐项改完重跑。
## 规则(来源见README)
1. Turbo LoRA只配4/6/8步; 20步原生必须摘Turbo; 少步数无Turbo警告。
2. AMD上int8_convrot已知噪点, 换fp8_scaled。
3. 宽高32倍数。4. 单段时长4-15秒, 长片分段。5. Ref2VA必须带参考, 否则改脸。
改步数时同时grep工作流里LoraLoader与guider接线, 不只改数字。
