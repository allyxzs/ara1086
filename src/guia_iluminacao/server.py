"""Local HTTP server (stdlib only, 127.0.0.1:10860)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import demo, guide
from .web import PAGE


def handle(method, path, body=b""):
    """Pure handler returning (status, content_type, payload) — testable."""
    if method == "GET" and path == "/api/health":
        return 200, "application/json", json.dumps(
            {"ok": True, "agente": "ara1086", "porta": 10860})
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", json.dumps({"recommendations": demo()})
    if method == "POST" and path == "/api/guide":
        try:
            data = json.loads(body or b"{}")
            result = guide(data["road_type"], float(data["length_m"]),
                           int(data.get("sides", 1)))
        except Exception as exc:  # noqa: BLE001 - report to client
            return 400, "application/json", json.dumps({"error": str(exc)})
        return 200, "application/json", json.dumps(result)
    if method == "GET" and path in ("/", "/index.html"):
        return 200, "text/html; charset=utf-8", PAGE
    return 404, "application/json", json.dumps({"error": "not found"})


class Handler(BaseHTTPRequestHandler):
    def _reply(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else b""
        status, ctype, payload = handle(method, self.path, body)
        raw = payload.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        self._reply("GET")

    def do_POST(self):
        self._reply("POST")

    def log_message(self, *args):
        pass


def serve():
    print("ARA 1086 Public Lighting Guide at http://127.0.0.1:10860")
    ThreadingHTTPServer(("127.0.0.1", 10860), Handler).serve_forever()
