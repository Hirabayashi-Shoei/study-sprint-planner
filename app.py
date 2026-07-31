from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json

HOST = "0.0.0.0"
PORT = 8000
STATIC = Path(__file__).parent / "static"

class AppHandler(BaseHTTPRequestHandler):
    def _send(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = "index.html" if self.path == "/" else self.path.lstrip("/")
        file_path = STATIC / path
        if file_path.is_file() and STATIC in file_path.resolve().parents:
            types = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "application/javascript; charset=utf-8"}
            self._send(200, types.get(file_path.suffix, "application/octet-stream"), file_path.read_bytes())
        else:
            self._send(404, "text/plain; charset=utf-8", "Not Found".encode())

    def do_POST(self):
        if self.path != "/api/plan":
            self._send(404, "application/json", b'{"error":"Not Found"}')
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            data = json.loads(self.rfile.read(length))
            topic = str(data.get("topic", "")).strip()[:80]
            minutes = max(15, min(240, int(data.get("minutes", 45))))
            level = str(data.get("level", "入門"))
            if not topic:
                raise ValueError("学習テーマを入力してください")
            learn = max(5, round(minutes * 0.35))
            practice = max(5, round(minutes * 0.45))
            review = max(5, minutes - learn - practice)
            focus = {"入門": "用語と全体像", "標準": "代表的な手法と演習", "発展": "応用課題と弱点分析"}.get(level, "用語と全体像")
            result = {
                "topic": topic, "minutes": minutes, "level": level,
                "steps": [
                    {"name": "理解", "minutes": learn, "detail": f"{topic}の{focus}を資料で確認する"},
                    {"name": "演習", "minutes": practice, "detail": f"{topic}の小さな問題を自分で解く"},
                    {"name": "振り返り", "minutes": review, "detail": "理解できた点と次回の課題を3行で記録する"}
                ]
            }
            self._send(200, "application/json; charset=utf-8", json.dumps(result, ensure_ascii=False).encode())
        except Exception as e:
            self._send(400, "application/json; charset=utf-8", json.dumps({"error": str(e)}, ensure_ascii=False).encode())

if __name__ == "__main__":
    print(f"Study Sprint Planner: http://localhost:{PORT}")
    ThreadingHTTPServer((HOST, PORT), AppHandler).serve_forever()
