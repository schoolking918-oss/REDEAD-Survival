#!/usr/bin/env python3
"""Minimal loopback-only HTTP bridge between the Android app and llama.cpp."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import URLError, HTTPError
from urllib.request import Request, urlopen

HOST = os.environ.get("LOCALAI_BRIDGE_HOST", "127.0.0.1")
PORT = int(os.environ.get("LOCALAI_BRIDGE_PORT", "8000"))
LLM_URL = os.environ.get("LOCALAI_LLM_URL", "http://127.0.0.1:8080").rstrip("/")
MODEL = os.environ.get("LOCALAI_MODEL", "local-model")
MAX_BODY = 64 * 1024

class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print("[bridge] " + (fmt % args))

    def send_json(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_json(200, {"ok": True})

    def do_GET(self):
        if self.path == "/health":
            model_ok = False
            detail = "not reachable"
            try:
                req = Request(LLM_URL + "/health")
                with urlopen(req, timeout=3) as response:
                    model_ok = response.status == 200
                    detail = "reachable" if model_ok else "unexpected status"
            except Exception as exc:
                detail = str(exc)
            self.send_json(200, {
                "ok": True,
                "service": "LocalAI Termux Bridge",
                "llm_url": LLM_URL,
                "model_server": model_ok,
                "model_server_detail": detail
            })
            return
        self.send_json(404, {"error": "Not found"})

    def do_POST(self):
        if self.path != "/chat":
            self.send_json(404, {"error": "Not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > MAX_BODY:
                self.send_json(413, {"error": "Request body missing or too large"})
                return
            payload = json.loads(self.rfile.read(length))
            prompt = str(payload.get("message", "")).strip()
            if not prompt:
                self.send_json(400, {"error": "Message is required"})
                return
            upstream = json.dumps({
                "model": MODEL,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7,
                "max_tokens": 700,
                "stream": False
            }).encode()
            req = Request(
                LLM_URL + "/v1/chat/completions",
                data=upstream,
                headers={"Content-Type": "application/json"},
                method="POST"
            )
            with urlopen(req, timeout=180) as response:
                result = json.loads(response.read())
            answer = result.get("choices", [{}])[0].get("message", {}).get("content", "")
            self.send_json(200, {"response": answer, "model": result.get("model", MODEL)})
        except HTTPError as exc:
            detail = exc.read().decode(errors="replace")[:1200]
            self.send_json(502, {"error": "Model server returned an error", "detail": detail})
        except URLError as exc:
            self.send_json(503, {"error": "Cannot reach llama.cpp. Start llama-server on port 8080.", "detail": str(exc)})
        except Exception as exc:
            self.send_json(500, {"error": "Bridge error", "detail": str(exc)})

if __name__ == "__main__":
    print(f"LocalAI bridge listening on http://{HOST}:{PORT}")
    print(f"Forwarding chat to {LLM_URL}/v1/chat/completions")
    print("Loopback-only by default. Do not expose this unauthenticated bridge to the internet.")
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
