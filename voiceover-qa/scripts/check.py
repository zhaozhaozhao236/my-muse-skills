#!/usr/bin/env python3
"""配音质检:把每段配音的语音识别文本与原稿逐段比对,揪出念错/漏念/数字错。

自写实现(叙白改造版)。两种输入:
  1) --script narration.json --transcripts transcripts.json
     两个都是 JSON 字符串数组,长度必须相等(不等=音画错位,直接报错)。
  2) --script narration.json --audio-dir audio/
     audio/ 里放 seg_01.wav/mp3... 按文件名排序,用本地 faster-whisper 转写。
     需 HF_HUB_DISABLE_XET=1;模型默认 small(已缓存),--model 可改。

判定:归一化后字符相似度 >=0.85 通过;0.75~0.85 警告(多半同音字误报,人工听);
<0.75 不通过。关键数字(阿拉伯/中文数字归一后)对不上,无论相似度多高都不通过。
稿中出现多音字单独标记提醒试听。退出码:全过 0,有不通过 1,输入错误 2。
"""
import argparse, difflib, json, re, sys
from pathlib import Path

HETERONYMS = "还重长行得乐发干调看"
CN_DIGIT = {"零": 0, "一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5,
            "六": 6, "七": 7, "八": 8, "九": 9}
CN_UNIT = {"十": 10, "百": 100, "千": 1000, "万": 10000, "亿": 100000000}


def normalize(text):
    text = text.lower()
    return re.sub(r"[\s，。！？、；：,.!?;:\"'“”‘’（）()\[\]《》<>·…—\-~～/\\|]", "", text)


def cn_number_to_int(s):
    if "点" in s:
        head, _, tail = s.partition("点")
        h = cn_number_to_int(head)
        if h is None or not tail or any(c not in CN_DIGIT for c in tail):
            return None
        return h + "." + "".join(str(CN_DIGIT[c]) for c in tail)
    total, section, last = 0, 0, None
    for c in s:
        if c in CN_DIGIT:
            last = CN_DIGIT[c]
        elif c in CN_UNIT:
            unit = CN_UNIT[c]
            if unit >= 10000:
                section = (section + (last or 0)) * unit
                total += section
                section, last = 0, None
            else:
                section += (last if last is not None else 1) * unit
                last = None
        else:
            return None
    return str(total + section + (last or 0))


def extract_numbers(text):
    nums = []
    for m in re.finditer(r"\d+(?:\.\d+)?", text):
        v = float(m.group())
        nums.append(str(int(v)) if v == int(v) else m.group())
    for m in re.finditer(r"[零一二两三四五六七八九十百千万亿]+(?:点[零一二三四五六七八九]+)?", text):
        v = cn_number_to_int(m.group())
        if v is not None:
            nums.append(v)
    return sorted(nums)


def transcribe_dir(audio_dir, model_name):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("缺 faster-whisper:用 videolab 的 python 跑,或改用 --transcripts", file=sys.stderr)
        sys.exit(2)
    files = sorted(p for p in audio_dir.iterdir()
                   if p.suffix.lower() in {".wav", ".mp3", ".m4a", ".flac", ".ogg"})
    if not files:
        print(str(audio_dir) + " 里没有音频文件", file=sys.stderr)
        sys.exit(2)
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    out = []
    for f in files:
        segments, _ = model.transcribe(str(f), language="zh")
        out.append("".join(s.text for s in segments).strip())
        print("转写 " + f.name + ": " + out[-1])
    return out


def main():
    ap = argparse.ArgumentParser(description="配音回译质检")
    ap.add_argument("--script", required=True)
    ap.add_argument("--transcripts")
    ap.add_argument("--audio-dir")
    ap.add_argument("--model", default="small")
    ap.add_argument("--pass-threshold", type=float, default=0.85)
    ap.add_argument("--warn-threshold", type=float, default=0.75)
    ap.add_argument("--report")
    args = ap.parse_args()

    script = json.loads(Path(args.script).read_text(encoding="utf-8"))
    if args.transcripts:
        heard = json.loads(Path(args.transcripts).read_text(encoding="utf-8"))
    elif args.audio_dir:
        heard = transcribe_dir(Path(args.audio_dir), args.model)
    else:
        print("必须给 --transcripts 或 --audio-dir", file=sys.stderr)
        return 2
    if len(script) != len(heard):
        print("段数对不上:原稿 %d 段 vs 识别 %d 段" % (len(script), len(heard)), file=sys.stderr)
        return 2

    lines, fails, warns = [], 0, 0
    for i, (want, got) in enumerate(zip(script, heard), 1):
        sim = difflib.SequenceMatcher(None, normalize(want), normalize(got)).ratio()
        want_nums, got_nums = extract_numbers(want), extract_numbers(got)
        num_ok = want_nums == got_nums
        hetero = sorted({c for c in want if c in HETERONYMS})
        if not num_ok or sim < args.warn_threshold:
            verdict = "不通过"
            fails += 1
        elif sim < args.pass_threshold:
            verdict = "警告(疑同音字误报,人工听)"
            warns += 1
        else:
            verdict = "通过"
        line = "第%d段 %s 相似度=%.3f" % (i, verdict, sim)
        if not num_ok:
            line += " 数字对不上:稿=%s 听到=%s" % (want_nums, got_nums)
        if hetero:
            line += " 多音字提醒试听:" + "".join(hetero)
        line += "\n  稿:" + want + "\n  听:" + got
        lines.append(line)
        print(line)
    summary = "共 %d 段:不通过 %d,警告 %d,通过 %d" % (len(script), fails, warns, len(script) - fails - warns)
    print(summary)
    if args.report:
        Path(args.report).write_text("# 配音质检报告\n\n" + "\n\n".join(lines) + "\n\n" + summary + "\n", encoding="utf-8")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
