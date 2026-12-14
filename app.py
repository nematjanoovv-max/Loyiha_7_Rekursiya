"""7-mavzu: Rekursiya Simulyatori uchun mahalliy Python veb-server."""

from __future__ import annotations

import json
import os
import sys
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

BASE_DIR = Path(__file__).resolve().parent
WEB_DIR = BASE_DIR / "public"

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from algorithms import (  # noqa: E402
    run_benchmarks,
    trace_factorial_iterative,
    trace_factorial_recursive,
    trace_fib_iterative,
    trace_fib_tree,
    trace_hanoi,
)


def handle_api_request(path: str, query_string: str) -> tuple[int, dict[str, Any]]:
    """API so'rovlarini qayta ishlaydi (mahalliy server va Vercel uchun umumiy)."""
    params = parse_qs(query_string)

    try:
        if path == "/api/factorial":
            n = int(params.get("n", ["5"])[0])
            return HTTPStatus.OK, {
                "recursive": trace_factorial_recursive(n),
                "iterative": trace_factorial_iterative(n),
            }

        if path == "/api/fibonacci":
            n = int(params.get("n", ["5"])[0])
            return HTTPStatus.OK, {
                "tree": trace_fib_tree(n),
                "iterative": trace_fib_iterative(n),
            }

        if path == "/api/hanoi":
            n = int(params.get("n", ["3"])[0])
            mode = params.get("mode", ["recursive"])[0]
            return HTTPStatus.OK, trace_hanoi(n, mode=mode)

        if path == "/api/benchmark":
            return HTTPStatus.OK, run_benchmarks()

        return HTTPStatus.NOT_FOUND, {"error": "Topilmadi"}
    except ValueError as exc:
        return HTTPStatus.BAD_REQUEST, {"error": str(exc)}
    except Exception as exc:  # pragma: no cover - himoya
        return HTTPStatus.INTERNAL_SERVER_ERROR, {"error": f"Ichki xatolik: {exc}"}


class SimulatorHandler(BaseHTTPRequestHandler):
    """Statik interfeys va JSON API ni uzatuvchi HTTP handler."""

    def _send_json(self, status: int, payload: dict[str, Any]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, file_path: Path) -> None:
        if not file_path.exists():
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "index.html topilmadi"})
            return
        content = file_path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path.startswith("/api/"):
            status, payload = handle_api_request(parsed.path, parsed.query)
            self._send_json(status, payload)
            return

        if parsed.path in ("/", "/index.html"):
            self._send_html(WEB_DIR / "index.html")
            return

        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Sahifa topilmadi"})

    def log_message(self, format: str, *args: Any) -> None:
        return


def main() -> None:
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    server = ThreadingHTTPServer((host, port), SimulatorHandler)
    url = f"http://{host}:{port}"
    print("=" * 56)
    print("  7-mavzu: Rekursiya Vizual Simulyatori ishga tushdi!")
    print(f"  Brauzerda oching: {url}")
    print("  To'xtatish uchun: Ctrl + C")
    print("=" * 56)
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer to'xtatildi.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
