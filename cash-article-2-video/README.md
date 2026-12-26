# X长文转口播短视频（cash-article-2-video）

把一篇文章变成带中文旁白、字幕和玻璃动效卡片的口播短视频：拆选题 → 写口播稿 → 配音 → 选配色 → 逐帧渲染动态图形 → 合成成片。16:9 横屏 1920×1080，适合 X / B站。

触发话术：「把这篇长文转成视频」「文章转口播视频」「用卡师那个skill做视频」

## 来源与许可证

- 来源：[bmz404/Cash-Article-2-Video](https://github.com/bmz404/Cash-Article-2-Video)，作者 CASH 卡师 @cashinmyhouse
- 许可证：MIT（见本目录 LICENSE，Copyright (c) 2026 bmz404）
- 原版说明保留为 README.upstream.md / README.upstream.zh-CN.md

## 我们的改造

- 配音走免费 edge-tts 中文旁白，不用付费 ElevenLabs（原版可选接口保留但默认不用）
- 渲染降到 30 帧 + 分段并行，速度约快一倍，画质基本不掉（原版 60 帧单进程，24 秒片渲 6 分半）
- 不买不用付费配乐工具 ReelCue（sfx=false）
- 扫毒结论：无远程管道执行、无编码执行、不读 Cookie/密钥、无遥测；唯一外发是可选 ElevenLabs 配音接口，默认不用

## 说明

- 入口文件 SKILL.md；脚本在 scripts/，模板资源在 assets/，制作参考在 references/
- assets 下 3 张图片（palettes.jpg 九宫格色卡、studio.png、reelcue.png）为二进制文件，未随本次文本快照推送，需要时从上游仓库取同名文件放回 assets/ 即可；缺 palettes.jpg 时可用 assets/coolors.json 的色板名选色
