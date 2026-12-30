#!/usr/bin/env python3
"""小红书发前质检守门（叙白改造版）：查标题/正文/封面字/字幕文本。
核心理念学自 oil-oil/xhs-check（MIT）：风险=行动+对象+去向的组合，
单个模型名/工具名默认放行，不过度敏感。叠加用户自有规矩：
正文首行AI声明、正文/话题/封面不带其他平台名。
退出码：0 PASS / 10 WARN需人复核 / 20 BLOCK建议停下改完再发。
零依赖、本地运行、不联网、不读密钥。"""
import argparse, json, re, sys

# 导流组合：行动词 + 对象/去向同现才拦（单提产品名不拦）
DIVERSION = [
    (r"(加|添加|扫码加|私信我|私聊).{0,6}(微信|薇信|v信|企微|QQ|扣扣)", "引导加站外联系方式"),
    (r"(扫码|扫描).{0,6}(付款|支付|下单|购买|领取|进群)", "扫码付款/领取/进群"),
    (r"(链接|网址|官网).{0,8}(下单|购买|订阅|注册|领取)", "站外链接转化引导"),
    (r"(私信|评论区扣|扣1|留言).{0,6}(领取|发你|送你|资料包|链接)", "私信/扣字领资料导流"),
    (r"微信号\s*[:：]?\s*[A-Za-z0-9_-]{5,}", "正文露出微信号"),
    (r"1[3-9]\d{9}", "正文露出手机号"),
]
# 免费钩子 + 强引导组合才提醒（单句免费体验不触发）
FREE_HOOK = r"(免费体验|免费领取|邀请码|优惠券|限时免费|新人福利)"
STRONG_CTA = r"(赶紧去|快去|立刻去|马上注册|去注册|填邀请码|赶紧试试|快去试试)"
# 竞品/第三方品牌：只提醒复核，不拦截（作者经验类规则）
COMPETITOR = ["豆包", "千问", "腾讯元宝", "WorkBuddy", "CodeBuddy", "Qoder"]
THIRD_PARTY = ["阿里云百炼", "CosyVoice", "火山引擎", "MiniMax", "HeyGen", "Kling", "可灵", "Seedance", "HappyWan"]
# 用户自有规矩：正文/封面不带其他平台名（曾因此被限推荐）
OTHER_PLATFORMS = ["抖音", "快手", "B站", "哔哩哔哩", "TikTok", "YouTube", "油管"]
PRICING = r"(\$\s?\d+|\d+\s?(美元|刀)/?(月|年)?|¥\s?\d+|￥\s?\d+)"
PROMO = r"(限时优惠|折扣|下单|购买链接|带货|好物推荐.*链接|专属优惠)"


def check(text, title="", cover="", commercial="organic"):
    issues = []  # (level, rule, detail)
    full = "\n".join([title, cover, text])
    for pat, label in DIVERSION:
        m = re.search(pat, full)
        if m:
            issues.append(("BLOCK", label, f"命中「{m.group(0)}」，改法：删导流句，资料放站内合规入口"))
    if commercial == "unreported" and re.search(PROMO, full):
        issues.append(("BLOCK", "未报备商单推广", "商业推广未走蒲公英报备又带促销话术，先报备或去掉促销"))
    if re.search(FREE_HOOK, full) and re.search(STRONG_CTA, full):
        issues.append(("WARN", "免费钩子+强引导组合", "拉新钩子与强引导同现，弱化引导或走报备"))
    for name in COMPETITOR:
        if name in full and commercial != "pugongying":
            issues.append(("WARN", "竞品产品名", f"出现「{name}」，确认是正常讨论而非推广"))
    for name in THIRD_PARTY:
        if name in full and re.search(PRICING, full):
            issues.append(("WARN", "第三方品牌+定价同现", f"「{name}」与价格同现，画面/正文考虑遮挡定价行"))
    for name in OTHER_PLATFORMS:
        if name in text or name in cover:
            issues.append(("WARN", "其他平台名（用户规矩）", f"正文/封面出现「{name}」，按用户规矩删掉"))
    if text and "AI" not in text[:60]:
        issues.append(("WARN", "首行AI声明缺失", "正文前60字未见AI声明，首行补声明并勾AI合成"))
    return issues


def diagnose(views, history, hours):
    if hours < 2:
        return "WARN", f"发了{hours}小时太早，暂不判断限流"
    if not history:
        return "WARN", "无历史基线，无法判断，先攒5条正常笔记数据"
    base = sorted(history)[len(history) // 2]
    ratio = views / base if base else 0
    if ratio < 0.1:
        return "BLOCK", f"播放{views}仅为历史中位{base}的{ratio:.0%}，高度疑似静默限流，逐帧复查画面露出"
    if ratio < 0.3:
        return "WARN", f"播放{views}为历史中位{base}的{ratio:.0%}，偏低，观察并复查封面标题"
    return "PASS", f"播放{views}为历史中位{base}的{ratio:.0%}，属正常波动"


def main():
    ap = argparse.ArgumentParser(description="小红书发前质检守门")
    ap.add_argument("--text", default="", help="正文/字幕文本")
    ap.add_argument("--file", help="正文文本文件")
    ap.add_argument("--title", default="")
    ap.add_argument("--cover", default="", help="封面文字")
    ap.add_argument("--commercial-mode", choices=["organic", "unreported", "pugongying"], default="organic")
    ap.add_argument("--views", type=int, help="发后诊断：当前播放")
    ap.add_argument("--history-views", default="", help="逗号分隔的历史播放")
    ap.add_argument("--elapsed-hours", type=float, default=8)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    text = a.text
    if a.file:
        with open(a.file, encoding="utf-8") as f:
            text = f.read()
    issues = check(text, a.title, a.cover, a.commercial_mode)
    if a.views is not None:
        hist = [int(x) for x in a.history_views.split(",") if x.strip()]
        lvl, msg = diagnose(a.views, hist, a.elapsed_hours)
        if lvl != "PASS":
            issues.append((lvl, "发后播放诊断", msg))
        else:
            issues.append(("INFO", "发后播放诊断", msg))
    levels = [i[0] for i in issues]
    verdict = "BLOCK" if "BLOCK" in levels else ("WARN" if "WARN" in levels else "PASS")
    code = {"PASS": 0, "WARN": 10, "BLOCK": 20}[verdict]
    if a.json:
        print(json.dumps({"verdict": verdict, "exit_code": code,
                          "issues": [{"level": l, "rule": r, "detail": d} for l, r, d in issues]},
                         ensure_ascii=False, indent=2))
    else:
        print(f"结论：{verdict}（退出码{code}）")
        for l, r, d in issues:
            print(f"[{l}] {r}：{d}")
        if not issues:
            print("未命中风险项。注意：只查文本，画面露出需另抽帧OCR复查。")
    sys.exit(code)


if __name__ == "__main__":
    main()
