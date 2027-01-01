# 图层局部修图守门 layer-edit-guard

干什么：封面/配图只改一块时提交前守门——模式（加新物/改已有/融光影/换背景/变体/超分）、选区占比与羽化、提示词必填、结果回新图层不覆盖原图、非商用权重商用拦截、seed 固定。退出码 0/10/20。

触发话术：「局部修图」「只改这一块」「换背景不换人」「图层修图检查」

用法：`python3 scripts/check.py examples/good.json`

来源与许可证：思路学自 phil-haderer/pxc 1.4.1（MIT or Apache-2.0，2027-01-01 核 README 与 LICENSE-APACHE）。本版自写未转载原代码。

改了什么：去掉 PhotoCraft 插件与模型下载，只留零依赖参数守门适配 ComfyUI+Qwen-Image；叠加选区占比红线与非商用拦截。

实测：good 退出0；bad（选区超画布占>80%+无提示词+覆盖原图+非商用模型商用）拦多项退出20。
