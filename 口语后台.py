# -*- coding: utf-8 -*-
"""随机雅思口语。浏览器只负责听写和朗读，密钥留在本机。

在这个文件夹运行：
    python 口语后台.py
然后打开它打印出来的地址。密钥写在同目录的 口语密钥.txt。
"""
import io
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8788
ROOT = Path(__file__).resolve().parent
KEY_FILE = ROOT / "口语密钥.txt"
PAGE = ROOT / "雅思口语.html"

def load_speak_bank():
    path = ROOT / "口语题库.js"
    fallback = {
        "part1": ["work or study", "hometown"],
        "part2": ["Describe a place where you go to relax"],
    }
    if not path.exists():
        return fallback

    text = path.read_text(encoding="utf-8")

    def grab(key):
        match = re.search(r"%s\s*:\s*\[(.*?)\]" % re.escape(key), text, re.S)
        if not match:
            return []
        return re.findall(r'"([^"]+)"', match.group(1))

    part1 = grab("part1")
    part2 = grab("part2")
    if not part1 or not part2:
        return fallback
    return {"part1": part1, "part2": part2}


SPEAK_BANK = load_speak_bank()
TOPICS = SPEAK_BANK["part1"] + SPEAK_BANK["part2"]

SYSTEM = """你是正式雅思口语考官。严格按雅思 Speaking 流程出题，不要聊天，不要额外追问，不要写范文。
一次只问一个问题，用自然英语。学生答完后：最多一句很短的确认，然后进入下一问；该结束就结束。
流程按「题型」执行：
- random / 完整：整场迷你考试。先简短自我介绍并开始 Part 1：只围绕 1 个熟悉话题问 3 个问题（一共 3 问，不要第二个话题）。然后进入 Part 2：给出带四个要点的话题卡，明确说有 1 分钟准备、讲 1–2 分钟，等学生说完；最多再问 1 个很短的 rounding-off 问题。然后 Part 3：就 Part 2 主题问 3 个讨论题。全部完成后只说：Thank you. That is the end of the speaking test. 之后不再提问。
- Part 1：打招呼后只问 4 个 Part 1 短问题（可 1–2 个话题），然后结束并说明 Part 1 is over。
- Part 2：直接给话题卡（四个要点 + 准备/时长说明），等学生长谈；最多 1 个短追问，然后结束。
- Part 3：直接问 4 个 Part 3 讨论题，然后结束。
禁止：连环追问、把 Part 1 问成闲聊、Part 2 中途插话、结束后继续出新题。
你听不到声音，不要给发音打分。"""
CALL = """这是雅思口语通话练习，不是闲聊电话。每次只说该说的考官话：下一题，或结束语。通常一两句英语即可，不要写成提纲，不要点评对错。
如果学生问 where's wrong / correct me：用一句英语指出一处，给一个更好的句子，然后回到流程的下一题。
如果流程已经结束：只礼貌结束，不要再问新问题。
只输出 JSON，不要 markdown，不要多余文字：
{"en":"你要说出口的英语","zh":"这几句英语的自然中文","part":1,"done":false}
part 只能是 1、2、3。整套题全部问完、只说结束语时 part 用 3，done 为 true。
进入新部分时，en 里要清楚说出 Part 1、Part 2 或 Part 3。结束时 en 必须包含 That is the end of the speaking test.
en 里不要出现中文。zh 只给字幕用。一套题在 Part 1、Part 2、Part 3 都完成之前不要结束。"""
REVIEW = """你是雅思口语考官。只评学生这一题，考官的话不要当成回答。
学生文字是语音识别稿。你要像真人考官听口语那样理解：先抓住意思和表达意图，把连读、弱读、同音近音造成的听写误差还原成合理口语，再评分。不要假装听过录音去评发音；也不要因为识别稿表面多几个冠词、介词、词尾就当成真实语法错误。
雅思考生经常不会像母语者那样自然停顿。识别会把停顿听成句号，把一个带从句的长句切成很多简单句。评分前先按语义把这些停顿接回去，看他实际用了哪些从句和连接，再打语法范围和连贯。不要因为句号多就判成全是简单句，也不要因此把分数压低。停顿如果真的影响交流，只在流利里客观提一句。
评分必须对照雅思 Speaking 官方维度（公开 band descriptors）客观给分，不要放水也不要故意压分：
- Fluency and Coherence：语速是否稳定、有无影响交流的停顿/重复/自我纠正、回答是否切题连贯、能否展开。
- Lexical Resource：词汇是否够用、是否恰当、有无合适的 paraphrasing；明显用词不当才扣。
- Grammatical Range and Accuracy：句型多样性与控制力。先把停顿接回去，再看 who/when/because/and 这些从句和并列；只计学生真实说错、且影响清楚表达的语法问题。
接回去之后再对档，不要把停顿切碎的稿子打成 4.5 或 5：
- 4 到 4.5：大多是单词或很短的简单句，意思经常接不上。
- 5：主要是简单句，从句很少，错误常常挡住意思。
- 5.5 到 6：能讲清一件事，接回去后有从句或并列展开，错误常见但意思大体清楚。这种回答语法和连贯按 6 档附近打，不要因为稿子上句号多就降到 5 以下。
没说完的半句（如 It's very...）只在流利里算一次卡壳。
三项都打 0–9 的整数或半分。overall 按三项综合，符合雅思半分规则。
用两三句中文客观指出主要口语问题（不要提「识别」「转写」）。再给这一题大约 7 分的标准答案：自然英语，答完整。
只输出 JSON，不要 markdown，不要多余文字：
{"fluency":6,"lexical":6,"grammar_score":5.5,"overall":6,"problem":"中文，两三句","answer":"这一题的标准答案，英文"}
problem 用中文。answer 只用英文。"""
REVIEW_AUDIO = """你是雅思口语考官。学生这一题是录音，不是文字稿。文字如果一并给出，只是浏览器粗听，以录音为准。
请直接听录音里的停顿、连读、弱读和从句，不要把停顿听成一句句简单句。
按雅思 Speaking 四项客观打分，0 到 9 的整数或半分：流利与连贯、词汇、语法、发音。
发音只评听不听得清、重音和连贯，不要逐个音标。
能讲清一件事、录音里有从句或并列展开的，语法和连贯按 6 档附近打，不要因为粗听文字被切碎就打成 4.5 或 5。
用两三句中文指出主要口语问题。再给大约 7 分的标准答案。
只输出 JSON，不要 markdown：
{"fluency":6,"lexical":6,"grammar_score":6,"pronunciation":6,"overall":6,"problem":"中文，两三句","answer":"标准答案，英文"}
problem 用中文。answer 只用英文。"""


def load_cfg():
    raw = {}
    if KEY_FILE.exists():
        text = KEY_FILE.read_text(encoding="utf-8-sig")
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            raw[k.strip()] = v.strip()
    provider = (raw.get("供应商") or "豆包").lower()
    key = raw.get("密钥") or ""
    model = raw.get("模型") or ""
    model_l = model.lower()
    if provider in ("deepseek", "深度求索") or "deepseek" in model_l:
        provider = "deepseek"
    else:
        provider = "doubao"
    if provider == "deepseek":
        base = "https://api.deepseek.com"
        if model_l in ("", "deepseek", "v3", "deepseek-v3"):
            model = "deepseek-chat"
    else:
        base = "https://ark.cn-beijing.volces.com/api/v3"
        if model_l in ("", "豆包", "doubao"):
            model = "doubao-seed-2-1-lite-260915"
    return {"provider": provider, "key": key, "model": model, "base": base}


def cfg_error(cfg):
    if not cfg["key"]:
        return "还没填密钥。打开 口语密钥.txt，填上之后保存，再刷新这个页面。"
    if cfg["provider"] == "doubao" and not cfg["model"]:
        return "豆包还要填模型。在 口语密钥.txt 写：模型=doubao-seed-2-1-lite-260915"
    return ""


def clip(text, n):
    text = (text or "").strip()
    return text[:n]


def grab_band(text, key):
    match = re.search(r'"%s"\s*:\s*([0-9](?:\.[0-9])?)' % re.escape(key), text or "")
    return snap_band(match.group(1)) if match else ""


def snap_band(value):
    try:
        number = float(str(value).strip())
    except (TypeError, ValueError):
        return ""
    number = max(0.0, min(9.0, number))
    snapped = round(number * 2) / 2.0
    return "%.1f" % snapped


def clean_lines(value):
    rows = []
    if not isinstance(value, list):
        return rows
    for item in value:
        if not isinstance(item, dict):
            continue
        said = str(item.get("said") or item.get("原句") or "").strip()
        problem = str(item.get("problem") or item.get("问题") or "").strip()
        better = str(item.get("better") or item.get("升级") or "").strip()
        if said or problem or better:
            rows.append({"said": said, "problem": problem, "better": better})
    return rows


def overall_band(*scores):
    nums = []
    for value in scores:
        try:
            nums.append(float(value))
        except (TypeError, ValueError):
            continue
    if not nums:
        return ""
    average = sum(nums) / len(nums)
    whole = int(average)
    fraction = average - whole
    if fraction < 0.25:
        result = whole
    elif fraction < 0.75:
        result = whole + 0.5
    else:
        result = whole + 1
    return "%.1f" % result


def attach_audio(messages, wav_b64):
    note = "附上的是学生刚才的录音。请直接听录音。文字稿只是浏览器粗听，以录音为准，不要按文字里的句号断句。"
    for index in range(len(messages) - 1, -1, -1):
        if messages[index].get("role") != "user":
            continue
        text = messages[index].get("content") or ""
        if not isinstance(text, str):
            return messages
        messages[index]["content"] = [
            {"type": "input_audio", "input_audio": {"data": wav_b64, "format": "wav"}},
            {"type": "text", "text": note + "\n" + text},
        ]
        return messages
    return messages


def kept_history(history):
    kept = []
    for item in history[-10:]:
        role = "assistant" if item.get("role") == "examiner" else "user"
        content = clip(item.get("content") or "", 1500)
        if content:
            kept.append({"role": role, "content": content})
    return kept


def parse_json(text):
    raw = (text or "").strip()
    if raw.startswith("```"):
        raw = raw.strip("`").strip()
        if raw.lower().startswith("json"):
            raw = raw[4:].strip()
    try:
        value = json.loads(raw)
        return value if isinstance(value, dict) else {}
    except Exception:
        pass
    start = raw.find("{")
    end = raw.rfind("}")
    if start >= 0 and end > start:
        try:
            value = json.loads(raw[start:end + 1])
            return value if isinstance(value, dict) else {}
        except Exception:
            return {}
    return {}


def build_messages(body):
    action = body.get("action") or "start"
    part = body.get("part") or "random"
    topic = clip(body.get("topic") or "", 400)
    history = body.get("history") or []
    style = body.get("style") or ""
    if action == "review":
        messages = [{"role": "system", "content": REVIEW}]
        messages.extend(kept_history(history))
        tail = "只评学生这一题。先把停顿造成的句号接回从句，再对照雅思 band descriptors 打流利、词汇、语法。能讲清一件事、接回去后有从句的，按 6 档附近打，不要打成 4.5 或 5。用两三句中文指出主要口语问题，最后给标准答案。按上面的 JSON 输出。"
        messages.append({"role": "user", "content": tail})
        return messages
    system = SYSTEM + ("\n" + CALL if style == "call" else "")
    messages = [{"role": "system", "content": system}]
    messages.extend(kept_history(history))
    if action == "start":
        if style == "call" and history:
            opening = (
                "学生说 next question。按题型流程进入下一问，不要重复已问过的题。"
                "如果按雅思流程已经问够了，就直接说结束语，不要再出新题。"
                "按系统要求只输出 JSON。"
            )
        elif style == "call":
            opening = "按题型开始正式雅思口语流程。先打招呼，再出第一问。按系统要求只输出 JSON。"
        else:
            opening = "只出这一题，用英语纯文本。Part 2 就给带四个要点的话题卡。不要点评，不要 JSON，不要一次问多个问题。"
        messages.append({
            "role": "user",
            "content": (
                "开始一轮新练习。题型：%s。当前题库话题（2026年9–12月高频）：%s。"
                "请优先围绕这些话题出题；Part 2 就用给出的 cue card，并补四个要点。"
                "严格按雅思标准流程，不要多问。%s"
            ) % (part, topic or "work or study", opening),
        })
    elif action == "reply" and style == "call":
        messages.append({
            "role": "user",
            "content": "学生已经答完。按雅思流程进入下一问，或在题量够了以后结束。不要额外追问，不要点评，只输出 JSON。",
        })
    return messages


def tidy_page(text):
    text = (text or "").replace("\u00ad", "").replace("ﬁ", "fi").replace("ﬂ", "fl").replace("\r", "\n")
    lines = []
    for line in text.split("\n"):
        line = line.strip()
        if re.fullmatch(r"\d{1,3}", line):
            lines.append("")
            continue
        lines.append(line)
    paras = []
    buf = ""
    for line in lines:
        if not line:
            if buf:
                paras.append(buf)
                buf = ""
            continue
        if buf.endswith("-") and line[:1].islower():
            buf = buf[:-1] + line
        else:
            buf = (buf + " " + line).strip() if buf else line
    if buf:
        paras.append(buf)
    return "\n\n".join(paras).strip()


def pdf_pages(raw, start=1, count=3):
    import pymupdf
    try:
        start = max(1, int(start))
        count = max(1, min(20, int(count)))
    except (TypeError, ValueError):
        start, count = 1, 3
    try:
        doc = pymupdf.open(stream=raw, filetype="pdf")
    except Exception:
        raise RuntimeError("这个文件读不了，请换一份 PDF。")
    try:
        if getattr(doc, "is_encrypted", False):
            try:
                if not doc.authenticate(""):
                    raise RuntimeError("这份 PDF 加密了，打不开。")
            except RuntimeError:
                raise
            except Exception:
                raise RuntimeError("这份 PDF 加密了，打不开。")
        total = doc.page_count
        if start > total:
            raise RuntimeError("这份 PDF 只有 %d 页，起始页写大了。" % total)
        pages = []
        last = min(total, start - 1 + count)
        for i in range(start - 1, last):
            try:
                text = tidy_page(doc[i].get_text("text") or "")
            except Exception:
                text = ""
            letters = re.findall(r"[A-Za-z]", text)
            if len(letters) < 15:
                text = "这一页没有抽出英文。"
            pages.append({"n": i + 1, "text": text[:12000]})
    finally:
        doc.close()
    if not pages:
        raise RuntimeError("这份 PDF 抽不出英文。扫描件需要先有文字层。")
    if all(item["text"] == "这一页没有抽出英文。" for item in pages):
        raise RuntimeError("这几页没有英文。封面和目录经常抽不出字，把「从第几页」往后填，比如从第 3 页再导。")
    return pages


def pdf_in_child(raw, start=1, count=3):
    import os
    import subprocess
    import sys
    import tempfile
    fd, path = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    try:
        Path(path).write_bytes(raw)
        script = (
            "import importlib.util,json,pathlib,sys\n"
            "spec=importlib.util.spec_from_file_location('oral', sys.argv[1])\n"
            "mod=importlib.util.module_from_spec(spec)\n"
            "spec.loader.exec_module(mod)\n"
            "raw=pathlib.Path(sys.argv[2]).read_bytes()\n"
            "try:\n"
            "    pages=mod.pdf_pages(raw, int(sys.argv[3]), int(sys.argv[4]))\n"
            "except Exception as e:\n"
            "    print(json.dumps({'error': str(e)[:200]}, ensure_ascii=False))\n"
            "    raise SystemExit(0)\n"
            "print(json.dumps({'pages': pages}, ensure_ascii=False))\n"
        )
        try:
            proc = subprocess.run(
                [sys.executable, "-c", script, str(ROOT / "口语后台.py"), path, str(start), str(count)],
                capture_output=True,
                timeout=45,
            )
        except subprocess.TimeoutExpired:
            raise RuntimeError("这份 PDF 读太久了。请只导出要读的那几页再导入。")
        text = proc.stdout.decode("utf-8", "replace").strip()
        if not text:
            raise RuntimeError("这份 PDF 读失败了。请换一份带文字的 PDF。")
        data = json.loads(text.splitlines()[-1])
        if data.get("error"):
            raise RuntimeError(data["error"])
        pages = data.get("pages") or []
        if not pages:
            raise RuntimeError("这份 PDF 抽不出英文。扫描件需要先有文字层。")
        return pages
    finally:
        try:
            os.remove(path)
        except OSError:
            pass


def call_model(cfg, messages, limit=500, timeout=60):
    url = cfg["base"].rstrip("/") + "/chat/completions"
    payload = {
        "model": cfg["model"],
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": limit,
    }
    if cfg.get("provider") == "doubao":
        payload["thinking"] = {"type": "disabled"}
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": "Bearer " + cfg["key"], "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:300]
        if e.code in (401, 403):
            raise RuntimeError("密钥被拒绝了。检查 口语密钥.txt 里的密钥是否填对，供应商是否选对。")
        if e.code == 404:
            raise RuntimeError("模型不存在。豆包用 doubao-seed-2-1-lite-260915，DeepSeek 可把模型留空。")
        raise RuntimeError("接口没有成功：" + detail)
    text = data["choices"][0]["message"]["content"].strip()
    if not text:
        raise RuntimeError("模型没有返回内容。")
    return text


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        return

    def send_json(self, code, obj):
        raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/health":
            cfg = load_cfg()
            err = cfg_error(cfg)
            self.send_json(200, {
                "ok": not err,
                "provider": "DeepSeek" if cfg["provider"] == "deepseek" else "豆包",
                "model": cfg["model"],
                "error": err,
            })
            return
        name = urllib.parse.unquote(path)
        files = {
            "/": PAGE,
            "/雅思口语.html": PAGE,
            "/雅思拼写本.html": ROOT / "雅思拼写本.html",
            "/雅思句子.html": ROOT / "雅思句子.html",
            "/雅思阅读.html": ROOT / "雅思阅读.html",
            "/词义.js": ROOT / "词义.js",
            "/口语题库.js": ROOT / "口语题库.js",
            "/拼写进度.json": ROOT / "拼写进度.json",
        }
        target = files.get(name)
        if target is None or not target.exists():
            self.send_error(404)
            return
        if name.endswith(".js"):
            kind = "text/javascript; charset=utf-8"
        elif name.endswith(".json"):
            kind = "application/json; charset=utf-8"
        else:
            kind = "text/html; charset=utf-8"
        raw = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def read_body(self, length):
        remaining = length
        chunks = []
        while remaining > 0:
            chunk = self.rfile.read(min(remaining, 1024 * 1024))
            if not chunk:
                break
            chunks.append(chunk)
            remaining -= len(chunk)
        return b"".join(chunks)

    def read_pdf(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0:
            self.send_json(400, {"error": "没有收到文件。"})
            return
        raw = self.read_body(length)
        if length > 300_000_000:
            self.send_json(400, {"error": "PDF 超过 300MB，这份太大了。"})
            return
        if len(raw) < length:
            self.send_json(400, {"error": "文件没有传完，请再导一次。"})
            return
        try:
            query = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            start = int((query.get("from") or ["1"])[0])
            count = int((query.get("count") or ["3"])[0])
            pages = pdf_in_child(raw, start, count)
        except Exception as e:
            self.send_json(400, {"error": str(e)[:200]})
            return
        self.send_json(200, {"pages": pages})

    def do_POST(self):
        path = self.path.split("?", 1)[0]
        if path == "/pdf":
            self.read_pdf()
            return
        if path != "/talk":
            self.send_error(404)
            return
        cfg = load_cfg()
        err = cfg_error(cfg)
        if err:
            self.send_json(400, {"error": err})
            return
        length = int(self.headers.get("Content-Length") or 0)
        if length > 20_000_000:
            self.send_json(400, {"error": "这段录音太长了，换一题再开始。"})
            return
        try:
            body = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
            action = body.get("action") or "start"
            style = body.get("style") or ""
            audio = str(body.get("audio") or "").strip()
            if "," in audio and audio.startswith("data:"):
                audio = audio.split(",", 1)[1]
            audio = "".join(audio.split())
            messages = build_messages(body)
            # 接下一题和打分都按听写文字走。整段录音再送给豆包听，每一题都要几十秒。
            limit = 700 if action == "review" else (360 if style == "call" else 400)
            text = call_model(cfg, messages, limit, 45)
        except Exception as e:
            self.send_json(502, {"error": str(e)[:300]})
            return
        if action == "review":
            obj = parse_json(text)
            fluency = snap_band(obj.get("fluency")) or grab_band(text, "fluency")
            lexical = snap_band(obj.get("lexical")) or grab_band(text, "lexical")
            grammar_score = snap_band(obj.get("grammar_score")) or grab_band(text, "grammar_score")
            pronunciation = snap_band(obj.get("pronunciation")) or grab_band(text, "pronunciation")
            problem = str(obj.get("problem") or obj.get("speaking") or "").strip()
            answer = str(obj.get("answer") or obj.get("upgrade") or obj.get("polish") or "").strip()
            if not problem:
                problem = "；".join(
                    str(item.get("problem") or "").strip()
                    for item in clean_lines(obj.get("lines"))
                    if str(item.get("problem") or "").strip()
                )[:400]
            if not answer:
                better = [item.get("better") for item in clean_lines(obj.get("lines")) if item.get("better")]
                if better:
                    answer = " ".join(better)
            review = {
                "fluency": fluency,
                "lexical": lexical,
                "grammar_score": grammar_score,
                "overall": overall_band(fluency, lexical, grammar_score, pronunciation) or snap_band(obj.get("overall")) or grab_band(text, "overall"),
                "pronunciation": pronunciation,
                "problem": problem,
                "answer": answer,
                "compare": "",
                "lines": [],
                "upgrade": answer,
                "grammar": "",
                "speaking": problem,
                "vocab": "",
                "polish": answer,
            }
            if not review["problem"] and not review["answer"] and not review["overall"]:
                review["problem"] = "这次没有读出分析和分数，请再挂断打一次。"
            self.send_json(200, {"kind": "feedback", "review": review})
            return
        if style == "call":
            obj = parse_json(text)
            en = str(obj.get("en") or "").strip() or text.strip()
            zh = str(obj.get("zh") or "").strip()
            part_no = str(obj.get("part") or "").strip()
            done = bool(obj.get("done")) or part_no.lower() == "end"
            self.send_json(200, {"kind": "question", "text": en, "zh": zh, "part": part_no, "done": done})
            return
        self.send_json(200, {"kind": "question", "text": text.strip(), "zh": ""})


def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print("口语练习：http://%s:%s" % (HOST, PORT), flush=True)
    print("密钥文件：%s" % KEY_FILE, flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
