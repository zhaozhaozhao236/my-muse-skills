# Intel Mac 免费应用筛选清单

筛选对象：2020款13寸 Intel i7 / 16GB，macOS Sequoia 15.8.4。
来源清单：https://github.com/open-saas-directory/awesome-native-macosx-apps （第三方目录，非 Apple 官方；Spotlight 区为 MacNative Pro 付费赞助位）
核实日期：2026-12-18。只做筛选核实，未下载、未安装任何应用。

硬标准：真免费（freemium 须免费版够日常并注明限制）；Intel/Universal 且系统要求 ≤ macOS 15；贴合 AI 视频/图片创作、做课 PDF、小红书抖音快手运营、剪映、文件整理、截图录屏、下载素材；优先开源/知名开发者/官方渠道；清理类、剪贴板类、高权限类标注风险；长期不维护排除或降级。

---

## 一、推荐安装（10款）

### 1. IINA — 视频播放器
- 干什么：播几乎所有格式视频，替代 QuickTime，看素材、回放成片、查字幕轨都方便。
- 为什么适合：做视频天天要看素材和成片，QuickTime 格式支持太差。
- 免费情况：真免费开源 GPL-3.0，无付费层、无遥测。
- Intel/系统证据：官方下载页最新版 1.5.2（2026-11-28）写明 Requires macOS 12.0；GitHub 说明预编译为 universal binaries，可选 x86_64。https://iina.io/download/ ；https://github.com/iina/iina
- 官方下载：https://iina.io/download/
- 权限风险：低。别装来路不明的第三方插件（插件可联网、读文件）；nightly 版未签名不要用。

### 2. Rectangle — 窗口分屏
- 干什么：快捷键把窗口贴左/右半屏、四分之一、全屏，多窗口对照干活。
- 为什么适合：剪映、浏览器、文案、素材文件夹经常要并排看，13寸屏最缺这个。
- 免费情况：本体真免费开源 MIT。注意 Rectangle Pro 是独立付费版（试用10天），别误装。
- Intel/系统证据：当前 2.x 需 macOS 14+（官网版本页对旧系统分流反证）；第三方验包为 Universal。https://www.rectangleapp.com/versions ；https://www.rectangleapp.com/comparison
- 官方下载：https://www.rectangleapp.com/
- 权限风险：必须给「辅助功能」权限才能移动其他 App 窗口，属功能必需；官方称不收集用户数据，开源可审计。

### 3. HandBrake — 视频转码/压缩
- 干什么：把视频转格式、压体积、改分辨率帧率，上传平台前瘦身、素材转码。
- 为什么适合：成片太大传不动、格式不对要转，都是日常活。
- 免费情况：真免费开源 GPLv2，无水印无账号。
- Intel/系统证据：官方文档明文自 1.4.0 起 Universal Binary，Intel+Apple Silicon；支持表 macOS 15 Sequoia = Supported（需 1.8.0+，当前 1.11.2，2026-06-07）。https://handbrake.fr/docs/en/latest/technical/system-requirements.html
- 官方下载：https://handbrake.fr/ （只从官网下，假站多）
- 权限/性能：本地处理无敏感权限。但 16GB 只刚达官方 HD 转码门槛，4K 官方要求 32GB；Intel 机转码慢、发热，插电用，压 1080p 及以下没问题。

### 4. Maccy — 剪贴板历史
- 干什么：记录复制历史，文案、链接、提取码、提示词随用随调。
- 为什么适合：上架文案、夸克链接提取码、提示词来回复制，丢一次重找很烦。
- 免费情况：GitHub/Homebrew 版真免费开源 MIT；Mac App Store 版约 $9.99 是支持开发的付费渠道，别在商店误付。
- Intel/系统证据：官方 README 写明 macOS Sonoma 14 或更高；安装包为 Universal。https://github.com/p0deje/Maccy
- 官方下载：https://maccy.app/ 或 https://github.com/p0deje/Maccy/releases/latest
- 权限风险（本清单最高）：它记录你复制过的内容，密码、验证码、密钥复制过就可能进历史。默认忽略保密/临时类型但不能保证所有 App 都标记。复制敏感内容前先临时禁用，定期清空。官方警告 maccyapp.net 等是仿冒恶意站，maccy.app 是唯一官网。自动粘贴需辅助功能权限，可不开。

### 5. Alfred 6 — 启动器/文件搜索
- 干什么：快捷键秒开应用、搜文件、算数、查词，Spotlight 加强版。
- 为什么适合：素材、课件、文案文件多，找文件比 Finder 翻快得多；当前版正式支持 Intel+Sequoia，比 Raycast 旧线稳。
- 免费情况：免费版永久可用（启动、文件搜索、计算器、系统命令）。剪贴板历史、文本片段、工作流要 Powerpack 一次性付费（£40，非订阅），先免费用，不够再说。
- Intel/系统证据：官方帮助页 Alfred 6 支持 macOS 12+，下载页标注 Intel 与 Apple Silicon 均支持。https://www.alfredapp.com/help/getting-started/minimum-requirements/
- 官方下载：https://www.alfredapp.com/ （不要装 Mac App Store 里的 1.2 老古董版）
- 权限风险：按功能给，别全给。完全磁盘访问只在要搜受保护文件时才给；剪贴板历史默认关。

### 6. Stats — 菜单栏系统监控
- 干什么：菜单栏看 CPU、内存、磁盘、网络、温度、风扇。
- 为什么适合：Intel 机跑剪映、转码容易发热卡顿，看一眼就知道是内存爆了还是 CPU 满了。
- 免费情况：完全免费 MIT 开源，无付费层。
- Intel/系统证据：官方要求 macOS 12+，Universal 包，更新日志有 Intel 专项修复；v3.1.4，2026-12 仍在更新。https://github.com/exelban/stats/releases/latest
- 官方下载：https://github.com/exelban/stats/releases/latest
- 权限风险：低。不需辅助功能；Wi-Fi 名称要定位权限，不给不影响其他。别用它的 headless SSH 安装脚本（会开远程监控模块）。

### 7. FSNotes — Markdown 笔记
- 干什么：轻量笔记，纯 Markdown 文件存储，可 Git 备份。
- 为什么适合：文案草稿、选题、台账随手记，文件是纯文本不锁死，随时迁走。
- 免费情况：GitHub 版免费全功能（手动更新）；App Store 版 $8.99 一次性买自动更新，功能相同。
- Intel/系统证据：要求 macOS 12.4+，Universal 包。https://github.com/glushchenko/fsnotes/releases/latest
- 官方下载：https://fsnot.es/ 或 GitHub releases
- 权限风险：本清单最干净，不需辅助功能，隐私标签「不收集任何数据」。

### 8. LinearMouse — 鼠标滚动/加速度调节
- 干什么：鼠标与触控板滚动方向分开、关鼠标加速度、改按键。
- 为什么适合：有外接鼠标时这个能把手感调顺。
- 免费情况：完全免费 MIT 开源。
- Intel/系统证据：Universal 包（Homebrew 同时有 Intel 条目），最低系统约 10.15–12，Sequoia 没问题；v0.13.0，2026-11-15。https://github.com/linearmouse/linearmouse/releases/tag/v0.13.0
- 官方下载：https://linearmouse.app/en/
- 权限风险：必须给辅助功能（拦截改写鼠标事件是其工作原理）。只用触控板就不用装。

### 9. The Unarchiver — 解压 RAR/7z
- 干什么：解 RAR、7z 等系统自带工具打不开的压缩包。
- 为什么适合：下载素材、课件包经常是 rar/7z。
- 免费情况：真免费无内购，官网明说永远免费。
- Intel/系统证据：要求 macOS 10.13+，Universal 包，无 M1 限制。https://theunarchiver.com/
- 官方下载：https://theunarchiver.com/ 或 Mac App Store
- 权限/维护风险：最新版 4.3.9 是 2025-03-19，已逾1年半没更新（慢维护，停在 Sequoia 短期无碍）。开发者 MacPaw 会收集用量/设备/日志类数据（称不收集解压文件内容），新版带自家产品推广横幅；装完关分析选项，普通 zip 用系统自带即可。

### 10. Shottr — 截图/标注/OCR（freemium，商用要付费）
- 干什么：截图、标注、打码、滚动截图、图片文字识别（OCR 本地）。
- 为什么适合：给学员截图说明、截数据、截报错，比系统截图强很多。
- 免费情况：个人可长期免费（30天后弹升级提醒）；**商用必须买许可证，Basic 一次性 $12**。卖课接单属商用，真要用顺手建议买断，别白嫖条款。
- Intel/系统证据：要求 macOS Monterey 12+；官网未明文写 Universal，第三方验包为 Universal（证据弱于 HandBrake，安装时以安装器提示为准）。https://www.shottr.cc/kb/faq ；https://www.shottr.cc/purchase.html
- 官方下载：https://shottr.cc/
- 权限风险：必须给屏幕录制权限（截图工具通病）；滚动截图另需辅助功能，可不给。有匿名遥测可关。Upload 上传的图是公开链接，隐私截图别传。

---

## 二、可装可不装

- **PDFgear**（PDF 编辑/转换）：目前真免费无水印、更新勤（v2.31，2026-12），macOS 12+，Intel 大概率可装（官网未明文 Universal）。但闭源，AI 功能会把 PDF 内容发到 Microsoft Azure OpenAI，官方已预告未来高级功能可能收费，曾有隐私争议（公司已反驳，第三方审计只审了 Windows 版）。普通课件 PDF 可用，合同证件财务文件别用它的 AI/在线功能。https://www.pdfgear.com/pdfgear-for-mac/
- **ImageOptim**（图片无损压缩）：真免费开源，Universal，macOS 10.15+/11+。但最新版 1.9.3 停在 2023-10，三年多没新版，降级为可选。默认原地覆盖原图，批量前先备份。https://imageoptim.com/new/
- **Itsycal**（菜单栏小日历）：免费开源，轻量。系统日历够用就不用装。
- **Hidden Bar / Thaw**（隐藏菜单栏图标）：免费开源。菜单栏图标多到挤才需要。
- **Pika**（取色器）：免费开源。做封面配色偶尔用，系统自带数码测色计也能凑合。
- **Background Music**（单应用音量控制）：免费开源。开会/直播时压某个应用音量才用得上，装虚拟音频驱动类工具前想清。
- **AppCleaner**（卸载残留清理）：FreeMacSoft 免费版 3.7（2026-09-22）Universal、macOS 15+。闭源、要完全磁盘访问，官方自承极少数可能误找无关文件，删除前必须逐项核对；只从官网下，别和 Nektony 付费同名产品混淆。https://formulae.brew.sh/cask/appcleaner
- **Zipic**（图片压缩转换）：freemium，免费版每天25张，Pro $29.99 一次性。有 ImageOptim 就没必要。

---

## 三、明确不推荐及原因

- **Raycast（新装）**：当前 V2 要求 macOS Tahoe + Apple Silicon，这台机器装不了。官方给 Intel/Sequoia 留了冻结的 V1.104.39 旧线，功能停更、扩展生态按 V2 演进，不建议把习惯押在旧线上；同类需求选 Alfred 6。https://www.raycast.com/download/unsupported
- **OpenQuack**（本地语音转写）：官方明文只支持 Apple Silicon，Intel 直接不支持，且 alpha 未公证。https://github.com/larryxiao/openquack/blob/HEAD/docs/index.md
- **TinyCast**：主线要求 macOS 26+，Sequoia 只有已停止维护的单独构建，装上即无维护。https://github.com/abue-ammar/tinycast
- **DBeard**（清单 Spotlight 赞助位）：数据库 GUI，免费版限1连接/2标签，解锁 $69 起。赞助位不等于推荐，且与日常工作无关。https://dbeard.app/
- **Mole**（清理优化）：CLI 免费但 GUI 版 $19 买断；clean/purge 是永久删除，官方都建议先 --dry-run。清理类工具误删风险大，不推荐。https://mole.fit/blog/mole-cli-vs-mac-app
- **ScreenKite**（录屏）：能装（macOS 15+、Intel 可），但免费版导出带水印，Pro $49.99。假免费，不如系统录屏+剪映。https://www.screenkite.com/faq
- **Kap**（录屏）：免费但最新正式版停在 2022-10-27，停更超2年，Sequoia 下有录屏权限授予失败报告。https://github.com/wulkano/Kap/releases
- **MacDown 原版**：最新版 2020-01-03，停更远超2年，未签名被 Gatekeeper 拦。https://coffeetext.app/blog/coffee-vs-macdown
- **Pearcleaner**（清理）：免费、支持 Intel 和 macOS 15，但项目自 2025 年底基本停止维护，且要完全磁盘访问+特权辅助工具。给停更的清理工具最高权限，不划算。
- **清单里所有 Paid/Subscription 标注的**（CleanShot X、Pixelmator Pro、Fantastical、iStat Menus、Bartender、Sketch、Things 等）：不符合真免费标准，直接排除，不逐个核实。

---

## 安装顺序建议

先装 IINA、Rectangle、HandBrake、Alfred、Stats（无付费坑、权限可控）；Maccy 想清剪贴板隐私再装；Shottr 先免费试，商用顺手就 $12 买断；其余按需。所有下载只走上面官方链接，辅助功能/屏幕录制/完全磁盘访问只给官方原版。
