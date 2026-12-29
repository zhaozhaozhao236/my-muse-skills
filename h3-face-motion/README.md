# h3-face-motion · H3表情迁移守门

干什么：MiniMax H3 Face Motion（驱动视频表情/口型/视线迁移到参考人物图）提交云机生成前的配置守门，拦 LoRA 变体与网格颜色模式配反、MFM 版本过旧、缺触发词、帧率/画布不对、非真人脸、未确认授权等白跑项。

触发话术：「表情迁移」「Face Motion检查」「让参考图跟视频做表情」

用法：`python3 scripts/check.py config.json`，退出码 0 才提交；示例见 examples/good.json 与 examples/bad.json。先跑 h3-param-guard 查 H3 通用参数，再跑本件。

## 来源与许可证
思路学自公开资料（2026-12-29 每日学习深看）：Alissonerdx/Minimax-H3-ComfyUI 的 Face Motion v1.0 指南（Hugging Face，docs/face-motion.md：384p 配 per_person、512p 配 gnm_studio、触发词 face_motion:、MFM ≥0.9.0、24fps/0.5MP/32 倍数画布、只适用真人脸）；ComfyUI-MFM（alisson-anjos，Apache-2.0）与 Google GNM（Apache-2.0）。Face Motion LoRA 文件许可在原仓未单独列明（mixed-asset），商用前须核原仓 LICENSES.md；MiniMax H3 本体走其社区许可（不含欧盟/英国/韩国/美国）。

## 改了什么
自写精简守门脚本，未转载原仓任何文件、未下载权重；把指南的成对关系与版本/帧率/画布要求变成机器检查，新增授权确认项与强度起步警告，适配魔搭 A10/AMD 192G 云机先小样后全长的排队习惯。零费用、零依赖（Python 3 标准库）。
