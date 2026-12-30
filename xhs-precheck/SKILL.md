---
name: xhs_precheck
description: 小红书发前质检守门（叙白改造版）
---

# 小红书发前质检守门

触发话术：「发前检查」「小红书质检」「这篇能不能发」

## 干什么
发小红书前查标题/正文/封面字/字幕文本，拦导流组合、未报备商单，提醒竞品名、第三方品牌+定价、免费钩子+强引导、其他平台名、首行AI声明缺失。单个模型名（Claude/GPT/Qwen等）默认放行，不过度敏感。发后播放异常可做静默限流粗判。

## 用法
```bash
python3 scripts/check.py --title "标题" --cover "封面字" --file 正文.txt
python3 scripts/check.py --text "正文" --commercial-mode unreported
python3 scripts/check.py --views 40 --history-views 900,1000,1100 --elapsed-hours 8
```
退出码：0 PASS / 10 WARN需人复核 / 20 BLOCK改完再发。加 `--json` 出结构化结果。

## 边界
只查文本，不查画面。录屏画面露出（站外官网、桌面图标、文件列表）须另抽帧OCR复查全片，不能只改被点名一处。规则中竞品/品牌类为经验提醒，不是平台明文，置信度有限；不能预言平台分发。

## 来源与改造
思路学自 oil-oil/xhs-check（MIT，203星，2026-12-30核）：行动+对象+去向组合判定、反过度敏感、退出码分级、发后历史校准。本版自写未转载原代码：去掉OCR/个人数据空间/社区提案等重模块，只留零依赖文本守门；叠加用户自有规矩（首行AI声明、正文封面不带其他平台名）；商单模式保留 organic/unreported/pugongying 三档。零费用、本地运行、不联网。
