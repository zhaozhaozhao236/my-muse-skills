# 视频成片一键收尾 clip-finish

干什么：一条命令把视频收尾成 1080x1920 竖屏、30fps、响度 -14 LUFS，写完 ffprobe 回读校验并 JSON 报实测；默认不覆盖输出，密钥类文件名拒绝。

触发话术：「成片收尾」「转竖屏加响度」「一键收尾」

用法：`python3 scripts/finish.py 输入.mp4 输出.mp4`

来源与许可证：思路学自 kajisho5/ffmpeg-skill（MIT，2026-12-31 核 LICENSE 原文）。本版自写未转载原代码。

改了什么：去掉 Rust 程序/MCP/Whisper 下载，只留零依赖 Python+本机 ffmpeg；叠加密钥文件拒绝；与 audio-loudness-cleanup 分工（本件画面规格+粗响度，它管口播精细响度）。

实测：1280x720 合成片 3s → 1080x1920/3.0s 四项检查全过退出0；输出已存在拒绝退出20；密钥类文件名拒绝。
