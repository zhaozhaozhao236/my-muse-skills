# My Muse Skills

从日常实际工作里沉淀出来的 AI 助手技能，每个技能一个文件夹，`SKILL.md` 是本体。

## 自创技能（本仓库收录）

| 文件夹 | 中文标题 | 干什么 | 触发话术 |
|---|---|---|---|
| `intel-mac-app-picker` | Intel Mac 应用筛选 | 按真免费、Intel 通用包、系统版本、权限隐私逐项核实筛 Mac 应用，只报告不安装 | 「帮我筛 Mac 应用」「这个 Mac 软件我能装吗」 |
| `camera-moves` | 运镜100招 | AI 视频100招运镜选招 + 可复制提示词，先定景别、终点占比写死 | 「运镜」「这段镜头怎么动」 |
| `reference_video_replication` | 参考视频复刻 | 先逐秒拆原片，能力边界先说清，成片逐帧自检再交付 | 「照这个视频做」「一比一复刻」 |
| `verified_ai_course_creation` | AI 课程制作 | 先查最新教程，操作实跑验证，买家视角查缺口，交付包齐全 | 「做一门 AI 课」 |
| `delegated_account_registration` | 代注册账号 | 批准的平台逐个注册，邮箱验证码自己取，只在强制本人步骤时找用户 | 「帮我注册这个平台」 |
| `domestic_post_compliance_check` | 国内发帖合规检查 | 标题正文话题封面字全查，发布后复查限流，低流量诊断 | 「发之前检查一下」「这篇会不会限流」 |
| `external_tool_adoption` | 外部工具评估安装 | 先读完深比、说清前提限制、扫毒隔离验收、登记目录 | 「这个工具怎么样」「装这个技能」 |
| `interactive_space_delivery` | 交互空间交付 | 照参考和真实数据做，手机尺寸逐页逐流程自检 | 「做个空间」「照这个做小程序」 |
| `proxy_exit_node_delivery` | 代理节点交付 | 按纯净度速度目标筛选，间隔复测，配置校验后双端交付 | 「抽节点」「换出口」 |

## 外部技能（只登记，不转载）

以下技能来自外部作者，本地在用，但文件不在本仓库转载，请到原作者处获取：

- OpenAI 官方技能：game-studio、hatch-pet、chatgpt-apps、jupyter-notebook、openai-docs、security-best-practices、security-threat-model
- Google 官方：modern-web-guidance
- 社区技能：muse-video（视频前期分镜）、china-city-promo（城市宣传片）、de-ai-writing（去 AI 味）、defect_discovery（挖 BUG）、xhs-virtual-product（小红书虚拟产品）、auto-xhs / douyin-mcp / wechat-official-account-ops / matrix-media（平台运营）、autoclip（AI 切片）、fast-voiceover（快速配音）、motion-transfer（动作迁移）、domestic-publish（国内发布备料）

## 外部开源技能（拷贝改造后收录，附原许可证）

| 文件夹 | 中文标题 | 干什么 | 触发话术 | 来源 |
|---|---|---|---|---|
| `cash-article-2-video` | X长文转口播短视频 | 文章拆选题→口播稿→免费中文配音→玻璃动效卡片渲染，16:9横屏带字幕；改造：edge-tts配音、30帧分段并行、不买ReelCue | 「把这篇长文转成视频」「文章转口播视频」 | bmz404/Cash-Article-2-Video，MIT |
| `xubai-workbench` | 叙白工作台 | 零依赖纯前端个人工作台：看板/待办/打卡/笔记/记账OCR/快捷入口/番茄钟，数据存浏览器本地；改造：改名、快捷入口换魔搭/X/小红书/技能仓库 | 「打开叙白工作台」「我的工作台」 | yangyangyh-hub/workbuddy，MIT |
| `code2video-lean` | 代码生视频精简版 | 最少代码一次写对程序化渲染动画/讲解/产品片，先关键帧拼图验看再整片渲一次，ffprobe终检；改造：竖屏规格+本地Blender/Remotion+魔搭CPU免费算力 | 「代码做视频」「程序化渲染」 | NVlabs/nanolize nano-code2video，Apache-2.0（自写改造，未转载原文件） |
| `avatar-prompt-7section` | 数字人口型提示词七节 | 首帧+驱动音频+参考图保留等级，七节英文提示词可直接粘贴，口型由音频驱动不写台词 | 「数字人提示词」「让这张图开口说话」 | 魔搭 Vidu-S3-Avatar 创空间公开说明（自写改造） |
| `voiceover-qa` | 配音质检回译校验 | 本地语音识别把每段配音转回文字与原稿比相似度，数字念错必拦、多音字提醒试听，零费用 | 「配音质检」「检查配音」 | speechlab0210/video-production-skill，MIT（自写改造，未转载原文件） |
| `h3-param-guard` | H3参数守门 | H3生视频提交前查步数×Turbo LoRA匹配/AMD量化版/分辨率/时长/参考图，拦噪点废片 | 「H3参数检查」「跑H3前核参数」 | AtlasCloudAI/awesome-minimax-h3，CC BY 4.0（自写改造，未转载原文件） |
| `h3-face-motion` | H3表情迁移守门 | Face Motion 表情/口型迁移提交前查 LoRA 变体×网格颜色模式成对、MFM 版本、触发词、帧率画布、真人脸与授权，拦配反白跑 | 「表情迁移」「Face Motion检查」 | Alissonerdx/Minimax-H3-ComfyUI Face Motion 指南 + ComfyUI-MFM Apache-2.0（自写改造，未转载原文件） |

| `clip-finish` | 视频成片一键收尾 | 一条命令转1080x1920竖屏+响度-14 LUFS+回读校验，默认不覆盖、密钥类文件名拒绝 | 「成片收尾」「转竖屏加响度」 | kajisho5/ffmpeg-skill，MIT（自写改造，未转载原文件） |
| `layer-edit-guard` | 图层局部修图守门 | 只改一块先守门：模式/选区占比羽化/提示词必填/结果回新图层不覆盖原图/非商用权重商用拦截，退出码0/10/20 | 「局部修图」「只改这一块」 | phil-haderer/pxc，MIT or Apache-2.0（自写改造，未转载原文件） |
| `fractal-bg-music` | 音乐律动分形背景 | 预设配色模板+音频能量映射缩放/形态/配色，零权重本地生成竖版动态背景帧序列，守门+回读校验 | 「分形背景」「音乐律动背景」 | SKBv0/ComfyUI-Fractalbox，Apache-2.0（自写改造，未转载原文件） |

## License

MIT（仅适用于本仓库自创技能文件）
| `xhs-precheck` | 小红书发前质检守门 | 发前查标题/正文/封面字/字幕：拦导流组合与未报备商单，提醒竞品名/品牌+定价/免费钩子+强引导/其他平台名/AI声明缺失，单个模型名放行；发后播放粗判静默限流，退出码0/10/20 | 「发前检查」「小红书质检」 | oil-oil/xhs-check，MIT（自写精简版） |
