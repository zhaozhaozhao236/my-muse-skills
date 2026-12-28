# h3-param-guard · H3参数守门
干什么: MiniMax H3/ComfyUI生视频提交前机器检查步数×Turbo LoRA匹配、AMD量化版、分辨率、时长、Ref2VA参考图, 拦噪点废片。
触发话术: 「H3参数检查」「跑H3前核参数」
来源与许可证: 思路学自公开资料——AtlasCloudAI/awesome-minimax-h3(CC BY 4.0, Turbo LoRA 20步降4-8步条目, 2026-12-28核)与魔搭/X当日H3案例; 本仓代码自写, 未转载原文件, MIT。
改了什么: 把散在清单里的参数坑+2026-12-28本机团舞废片教训(20步挂4步turbo、AMD int8_convrot噪点)固化成零依赖检查脚本, 适配魔搭A10/AMD192G免费云机, 零费用本地跑。
实测: examples/good.json退出0; examples/bad-20step-turbo.json拦下4项FAIL退出1。
