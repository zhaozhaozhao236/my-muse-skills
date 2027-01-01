---
name: layer_edit_guard
description: 图层局部修图守门（叙白改造版）
---

# 图层局部修图守门

触发话术：「局部修图」「只改这一块」「换背景不换人」「图层修图检查」

## 干什么
封面/配图只改一块时，先守门再提交 ComfyUI（Qwen-Image 等免费模型）：查模式选对没（fill_add 加新物/空提示词生成填充、fill_edit 改已有、harmonize 抠图融光影、replace_bg 换背景保主体 mask、vary subtle/strong 变体、upscale 超分）、选区在画布内且占比 0.5%–80%（>80% 是整图重生脸字必漂、太小看不清）、羽化防硬接缝、该写提示词的模式不许空、结果必须回新图层永不覆盖原图、非商用权重（Fibo/Tessera 等）商用任务直接拦、seed 固定可复现。退出码 0 过 / 10 警告 / 20 拦下。

## 用法
```bash
python3 scripts/check.py examples/good.json
```
job.json 字段见 examples/good.json 与 bad.json。过门后再去 ComfyUI 云机按选区跑局部编辑，结果作为新图层贴回、原图保留对比；本件不生成图、不联网、零费用。

## 边界
只查提交参数，不保证生成质量；模型许可以权重页原文为准，本件只拦已知非商用名单，未知模型商用前仍须人工核许可。选区坐标须与实际画布一致，本件不读图片像素。

## 来源与改造
思路学自 phil-haderer/pxc 1.4.1（MIT or Apache-2.0 双许可，2027-01-01 核 README 徽标与仓库 LICENSE-APACHE 文件存在；383 星）：PhotoCraft 图层内 Fill Selection 两模式、空提示词生成填充、Harmonize 融光影、Replace Background 主体/背景双层+可编辑 mask、Vary subtle/strong、结果回新图层。本版自写未转载原代码：去掉 PhotoCraft 桌面插件与模型下载，只留零依赖参数守门，适配用户 ComfyUI+Qwen-Image 云机链；叠加非商用权重拦截与选区占比红线（整图重生教训）。
