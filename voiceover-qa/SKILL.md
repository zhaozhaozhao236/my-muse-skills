---
name: voiceover-qa
description: 配音质检回译校验：每段配音用本地语音识别转回文字，与原稿逐段比相似度，揪出念错、漏念、数字念错。触发：配音质检、检查配音、回译校验、念错没。
---

# 配音质检（回译校验）

配音交付前最后一道关：不靠耳朵逐段听，用本地 faster-whisper 把每段配音转回文字，和原稿自动比对。零费用，不用任何付费 API。

## 用法

原稿 `narration.json`：JSON 字符串数组，一段一句（段数必须和音频段数、画面段数相等，不等就是音画错位）。

有现成识别文本时：
`python3 scripts/check.py --script narration.json --transcripts transcripts.json --report report.md`

只有音频时（本地转写，small 模型已缓存）：
`HF_HUB_DISABLE_XET=1 ~/workspace/tools/videolab/bin/python scripts/check.py --script narration.json --audio-dir audio/`
audio/ 里放 seg_01.wav、seg_02.wav……按文件名排序对应原稿段序。

## 判定标准

- 相似度 ≥0.85：通过（重要视频目标 ≥0.90）
- 0.75~0.85：警告，多半是同音字误报（视频/视屏），人工听一遍再定
- <0.75：不通过，改稿重配（换同义词、拆长句、数字写中文），不改意思不删信息
- 关键数字对不上（十九块九听成九十九块九）：无论相似度多高都不通过
- 稿里有多音字（还/重/长/行/得/乐/发/干/调/看）：单独标记，试听确认读音
- 同一处多次重配识别结果都是同一个错词 = 配音真念错，不是识别误听，换词重写

## 写稿预防（配音前先做）

- 英文缩写展开或逐字母念；数字写中文读法（十三万五千），版本号写四点五
- 长句拆到一口气 8~22 字；括号内容改成口语
- 字幕用原稿带标点版，不用识别文本（识别会听错）

## 实测（2026-12-27）

示例 4 段：正确段通过；一百次/100次警告；十九块九误听九十九块九被数字校验拦下（相似度 0.96 也判不通过），退出码 1。
真音频：Piper 本地配音 2 段 → faster-whisper 回译，相似度 0.950/0.919 全过，退出码 0。

## 来源

思路学自开源项目 speechlab0210/video-production-skill（MIT）的「TTS 后 ASR 回译校验」环节；本技能为自写精简版，未转载原代码，把付费 ElevenLabs+OpenAI Whisper 换成本地 Piper/faster-whisper，只保留质检这一环。
