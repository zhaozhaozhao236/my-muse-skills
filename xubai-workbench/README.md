# 叙白工作台 · Xubai Workbench

零依赖纯前端个人工作台：今日看板、待办、习惯打卡、快速笔记、记账（含账单 OCR）、快捷入口、番茄钟、数据导出/导入。数据只存浏览器 localStorage，不传后端。

打开 `index.html` 即可使用（或任意静态托管）。

## 来源与改造

- 来源：[yangyangyh-hub/workbuddy](https://github.com/yangyangyh-hub/workbuddy)，MIT 许可证（见 LICENSE，原版 README 保留为 README.upstream.md）
- 2026-12-26 拷贝改造：改名「叙白工作台」，快捷入口预置换成魔搭社区 / X / 小红书 / 我的技能仓库 / GitHub
- 扫毒结论：无遥测、无 Cookie 读取、无密钥、无数据外发；唯一外部请求是记账 OCR 首次使用时从 jsDelivr 懒加载固定版本 tesseract.js@7.0.0，图片只在本机浏览器处理

## 注意

数据存浏览器本地，清缓存/换设备会丢，重要数据请用导出功能备份。
