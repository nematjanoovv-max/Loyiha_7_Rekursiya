"""Vercel Serverless Function: /api/* so'rovlarini Python handleriga yo'naltiradi."""

from __future__ import annotations

import json
import sys
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app import handle_api_request  # noqa: E402


class handler(BaseHTTPRequestHandler):  # noqa: N801 - Vercel handler nomi
    """Vercel Python runtime kutadigan HTTP handler klassi."""

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        endpoint_vals = params.pop("endpoint", None)

        if endpoint_vals:
            target_path = f"/api/{endpoint_vals[0].lstrip('/')}"
            clean_query = urlencode(params, doseq=True)
        else:
            target_path = parsed.path
            clean_query = parsed.query

        status, payload = handle_api_request(target_path, clean_query)
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
