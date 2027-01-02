# 音乐律动分形背景 · fractal-bg-music

干什么：预设配色模板 + 音频能量映射缩放/形态/配色，零权重零费用本地生成竖版动态背景帧序列，作课程片头、转场、直播背景。

触发话术：「分形背景」「音乐律动背景」「动态背景素材」

用法见 SKILL.md。脚本 `scripts/fractal_bg.py` 仅依赖 Pillow，不联网，带覆盖/密钥名/尺寸守门与回读校验。

来源与许可证：机制学自 SKBv0/ComfyUI-Fractalbox（Apache License 2.0，2027-01-02 核仓 8 星）；本目录为自写精简改造，未转载原代码。改了什么：去掉 ComfyUI/Triton/3D，换 2D Julia+Pillow，竖版默认，加守门与回读校验，预设 6 个自定配色。
