# 代码生视频精简版 · code2video-lean

用最少的代码、一次写对，程序化渲染可编辑的动画/讲解/产品短片：
先写死规格与镜头表，先渲关键帧拼图验看，再整片只渲一次，最后 ffprobe + 联系表终检。

- 干什么：Python2D / Three.js / Blender / Remotion 程序化视频的精简写法与低回合验活流程，
  适配本地工具链（Blender、Remotion/GSAP/Three.js、ffmpeg）与免费算力（魔搭 CPU、Colab T4）。
- 触发话术：「代码做视频」「程序化渲染」「不用生视频模型做动画」「code2video」
- 来源与许可证：思路源自 NVIDIA NVlabs/nanolize 的 nano-code2video 技能
  （https://github.com/NVlabs/nanolize ，Apache-2.0，2026-12-24 公开）；
  本目录为中文自写改造版，未转载原文件。原项目 23 组对照自报：代码量 -51.4%、
  会话 token -68.7%、成本 -53.2%（其 README 口径，未独立复现该数字）。
- 改了什么：换中文与竖屏短视频规格（1080x1920、大标题下限）、换用户现有免费资源路由
  （魔搭 CPU 长片/Colab T4/本地 Blender 与 studio 工具链、TokenHub 免费模型写代码、禁用百炼）、
  并入完整故事一次到位、静图不冒充真运动、关键帧拼图与 ffprobe 验活门；去掉集群 harness
  （Slurm/多智能体，成本高且需付费模型会话，不适合零费用）。
- 扫毒结论：原技能目录仅 Markdown + 一个 capture 辅助脚本，静态检查未见远程管道执行、
  编码执行、密钥/Cookie 路径或数据外发；改造版不执行、不转载原代码。

## 示例实测
`examples/demo.py`：3 秒 540x960@30fps 竖屏卡片动画（PIL 逐帧绘制、ffmpeg 管道编码、固定种子）。
运行：`python3 examples/demo.py`，输出 `examples/demo.mp4` 与关键帧联系表 `examples/contact.jpg`。
实测结果见仓库提交说明与技能目录登记（ffprobe 帧数/时长/分辨率核对）。
