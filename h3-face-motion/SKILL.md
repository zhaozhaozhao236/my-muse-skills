---
name: h3-face-motion
description: MiniMax H3 Face Motion 表情迁移提交前守门。Use when 用驱动视频把表情/口型/视线迁到参考人物图、跑 ComfyUI-MFM+Face Motion LoRA 前核配置。触发「表情迁移」「Face Motion检查」「让参考图跟视频做表情」。
---
# H3表情迁移守门
Face Motion 不是把原视频直接喂 H3：先用 ComfyUI-MFM 把驱动视频渲染成 GNM 头模网格视频，再由 Face Motion LoRA 让参考图人物跟随表情、口型、眨眼、视线与头动。两款 LoRA 训练时看的网格样子不同，配错颜色模式等于白跑一小时——提交前先跑守门脚本。

## 用法
把本次配置写成 JSON（字段见 examples/good.json），跑：
`python3 scripts/check.py config.json`
退出码 0 才许提交云机；FAIL 逐项改完重跑。先跑 h3-param-guard 查步数/Turbo/量化版，再跑本件查表情迁移专属项。

## 硬规则（来源见 README）
1. LoRA 与网格颜色模式必须成对：384p 版配 MFM `per_person`（一人一色：蓝=Picture 1、红=Picture 2）；512p 版配 `gnm_studio`（全员同蓝）。配反直接 FAIL。
2. ComfyUI-MFM 版本 ≥0.9.0（旧版 per_person 颜色过饱和，与训练分布不一致）。
3. 提示词必须带触发词 `face_motion:`。
4. 驱动视频转 24fps、画布宽高 32 倍数、约 0.5MP 量级；参考图 1-2 张，人数与 Picture 编号一一对应。
5. LoRA 强度从 1.0 起步试小样；直接上 2.0 只警告不拦截（作者工作流注 2.0、指南注 1.0，先小样对比再定）。
6. 只适用于真人脸；动漫/强风格化角色大概率失效，先说清再跑。
7. 许可三件套分开看：ComfyUI-MFM 与 GNM 为 Apache-2.0；Face Motion LoRA 文件许可在原仓未单独列明（mixed-asset），商用前先核原仓 LICENSES.md；MiniMax H3 本体走其社区许可（不含欧盟/英国/韩国/美国）。只用已获本人同意的人物照片与驱动视频。

## 流程
驱动视频（真人正脸、光线稳）→ MFM 选脸编号 → 渲染网格视频（黑底）→ H3 Ref2VA：参考图 + 网格视频作 guide + face_motion: 提示词 → 先 4-5 秒小样抽帧看口型/眨眼/视线 → 过了再跑全长。云机排队前先金丝雀一镜，不整批盲跑。
