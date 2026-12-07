# -*- coding: utf-8 -*-
"""可选后台。不开它，句子页只背句子、听读音。开了之后才能问句子和单词。

用法：在这个文件夹里运行
    python 句子后台.py

模型二选一：
    本机 Ollama，环境变量 IELTS_MODEL，默认 qwen2.5:7b
    或设置 OPENAI_API_KEY、OPENAI_BASE_URL、OPENAI_MODEL
"""
import json
import os
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8787
ROOT = Path(__file__).resolve().parent
OLLAMA = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434").rstrip("/")


def model_name():
    if os.environ.get("OPENAI_API_KEY"):
        return os.environ.get("OPENAI_MODEL") or "gpt-4o-mini"
    return os.environ.get("IELTS_MODEL") or "qwen2.5:7b"


def ollama_up():
    try:
        with urllib.request.urlopen(OLLAMA + "/api/tags", timeout=1.5) as resp:
            return resp.status == 200
    except Exception:
        return False


def ready():
    if os.environ.get("OPENAI_API_KEY") and os.environ.get("OPENAI_BASE_URL"):
        return True, model_name()
    if ollama_up():
        return True, model_name()
    return False, ""


def chat(messages):
    key = os.environ.get("OPENAI_API_KEY")
    base = (os.environ.get("OPENAI_BASE_URL") or "").rstrip("/")
    if key and base:
        url = base + "/chat/completions"
        payload = {"model": model_name(), "messages": messages, "temperature": 0.3}
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"].strip()
    url = OLLAMA + "/api/chat"
    payload = {"model": model_name(), "messages": messages, "stream": False}
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["message"]["content"].strip()


def build_messages(body):
    kind = body.get("kind") or "sentence"
    sentence = (body.get("sentence") or "").strip()
    zh = (body.get("zh") or "").strip()
    word = (body.get("word") or "").strip()
    question = (body.get("question") or "").strip()
    if kind == "word":
        task = f"学生点了单词「{word}」。用中文说明：词性、在这句里的意思、一个更简单的替换。120字以内。"
    else:
        task = "学生在背整句。用中文说清这句的意思，并指出两个值得背的搭配。120字以内。"
    if question:
        task += "再回答学生的问题：" + question
    user = f"英文：{sentence}\n中文：{zh}\n{task}"
    return [
        {"role": "system", "content": "你是雅思词汇老师，回答短，不展开成课文。"},
        {"role": "user", "content": user},
    ]


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print(fmt % args)

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/health":
            ok, name = ready()
            self._json({"ok": ok, "model": name})
            return
        if path in ("/", "/雅思句子.html"):
            data = (ROOT / "雅思句子.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(data)
            return
        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        if not self.path.split("?", 1)[0].startswith("/ask"):
            self.send_response(404)
            self.end_headers()
            return
        ok, _name = ready()
        if not ok:
            self._json({"error": "后台开着，但没有连上模型。先开 Ollama，或设置 OPENAI_API_KEY 和 OPENAI_BASE_URL。"}, 503)
            return
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b"{}"
        try:
            body = json.loads(raw.decode("utf-8"))
            answer = chat(build_messages(body))
            self._json({"answer": answer})
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:300]
            self._json({"error": "模型请求失败：" + detail}, 502)
        except Exception as exc:
            self._json({"error": "模型请求失败：" + str(exc)}, 502)

    def _json(self, obj, code=200):
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"句子后台 http://{HOST}:{PORT}/health")
    server.serve_forever()
