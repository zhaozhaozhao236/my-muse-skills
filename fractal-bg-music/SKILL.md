---
name: fractal-bg-music
description: 音乐律动分形背景：预设世界模板+音频能量映射缩放/配色，零权重本地生成竖版动态背景帧序列，作课程片头/转场/直播背景。触发「分形背景」「音乐律动背景」「动态背景素材」。
---

# 音乐律动分形背景

## 干什么
不用扩散模型、不用权重、不用付费 API：Julia 分形 + 预设配色模板，音频 RMS 能量驱动缩放（推镜）、形态漂移与配色位移（灯光反应），输出 PNG 帧序列，再用 ffmpeg 合成 mp4 并可叠原音频。

## 用法
```bash
python3 scripts/fractal_bg.py --list-presets
python3 scripts/fractal_bg.py --preset nebula --frames 24 --width 270 --height 480 --out-dir out/nebula
python3 scripts/fractal_bg.py --preset copper --wav bgm.wav --frames 72 --width 540 --height 960 --out-dir out/copper
ffmpeg -framerate 24 -i out/copper/frame_%04d.png -i bgm.wav -shortest -c:v libx264 -pix_fmt yuv420p out.mp4
```
预设：nebula/copper/abyss/ember/jade/violet。无音频时用确定性合成节拍。只支持 16-bit WAV（先用 ffmpeg 转）。

## 守门
- 输出目录非空默认拒绝（--force 才覆盖）；密钥类目录名拒绝；尺寸/帧数有上限（≤1080×1920、≤240 帧）防误跑爆盘。
- 渲染后回读校验帧数与尺寸，JSON 报告含能量 min/max；退出码 0 成功 / 10 回读失败 / 20 拒绝。
- 纯本地计算不联网；CPU 小分辨率先试片，满意再放大（放大成本随像素线性涨）。

## 来源与改造
学 SKBv0/ComfyUI-Fractalbox（Apache-2.0，8 星，2027-01-02 X 帖核仓）的机制：预设世界作参数模板、音频特征映射相机/形态/灯光、单入口封装。自写精简版：去掉 ComfyUI 节点/Triton/3D 分形与浏览器导出，换 2D Julia + Pillow 零依赖（除 Pillow），加竖版默认、守门与回读校验；未转载原代码。原仓 20 世界/30 秒成片/深度法线导出更强，须 NVIDIA+ComfyUI 环境时再考虑原仓。
