---
name: clip_finish
description: 视频成片一键收尾（叙白改造版）
---

# 视频成片一键收尾

触发话术：「成片收尾」「转竖屏加响度」「一键收尾」

## 干什么
一条命令把横屏/任意尺寸视频收尾成竖屏短视频规格并自检：缩放补边到 1080x1920（不裁主体）、30fps、响度归一到 -14 LUFS/真峰值 -1.5、faststart；写完重新 ffprobe 验分辨率/时长/音轨/文件非空，JSON 报实测值。源文件永不覆盖，输出已存在默认拒绝（须 `--overwrite`）；密钥类文件名（.env/secret/token/cookie/.pem/.key）拒绝处理。

## 用法
```bash
python3 scripts/finish.py 输入.mp4 输出.mp4
python3 scripts/finish.py 输入.mp4 输出.mp4 --width 720 --height 1280 --lufs -14
```
退出码：0 全部检查过 / 1 ffmpeg或检查失败 / 20 拒绝（输入不存在、输出已存在、密钥类文件名）。

## 边界
只做确定性收尾，不做字幕识别、去停顿、人脸跟随裁切（需 Whisper/检测模型，未装不假装）；补边为黑边，要模糊背景或裁切另行处理。响度为单遍 loudnorm，精确母带仍走 audio-loudness-cleanup 的实测归一。只调本机 ffmpeg/ffprobe，不联网、零费用。

## 来源与改造
思路学自 kajisho5/ffmpeg-skill（MIT，19,452星，2026-12-31核 LICENSE 原文）：一句话一调用、一次编码、写完必回读测量、默认不覆盖源文件。本版自写未转载原代码：去掉其 Rust 程序/MCP/Whisper 下载，只留零依赖 Python+ffmpeg 竖屏+响度+回读校验；叠加 agentwhy 的密钥文件拒绝思路。与 audio-loudness-cleanup 分工：本件管画面规格+粗响度一键收尾，它管口播精细响度。
