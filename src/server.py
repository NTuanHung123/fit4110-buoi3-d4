from __future__ import annotations

import json
import os
import re
import sys
import uuid
from datetime import date, datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", "8000"))
SERVICE = "D4 Device Handover API"
# Demo keys are set in the shell for local lab use; never commit real keys.
ADMIN_KEY = os.environ.get("D4_API_KEY", "")
VIEWER_KEY = os.environ.get("D4_VIEWER_KEY", "")

handovers = {
    "HD001": {
        "handoverId": "HD001", "deviceId": "DV900", "sender": "Nguyen Van A",
        "receiver": "Nguyen Van B", "handoverDate": "2026-12-08",
        "condition": "GOOD", "note": "Phieu du lieu mau"
    }
}
active_devices = {item["deviceId"] for item in handovers.values()}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


class ApiHandler(BaseHTTPRequestHandler):
    server_version = "FIT4110-D4/1.0"

    def log_message(self, fmt, *args):
        # Use JSON lines so the consumer's X-Request-Id can be found reliably.
        rid = getattr(self, "request_id", "-")
        entry = {"time": utc_now(), "requestId": rid, "client": self.client_address[0],
                 "method": self.command, "path": self.path, "message": fmt % args}
        line = json.dumps(entry, ensure_ascii=False)
        print(line, flush=True)
        log_path = os.path.join(os.path.dirname(__file__), "..", "provider.log")
        with open(log_path, "a", encoding="utf-8") as log_file:
            log_file.write(line + "\n")

    def _rid(self):
        rid = self.headers.get("X-Request-Id", "").strip()
        if not rid or len(rid) > 64:
            rid = "req-" + uuid.uuid4().hex[:12]
        self.request_id = rid
        return rid

    def _send(self, status, payload, extra_headers=None):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Request-Id", self.request_id)
        for key, value in (extra_headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)

    def _error(self, status, code, message, details=None):
        payload = {"code": code, "message": message, "requestId": self.request_id,
                   "timestamp": utc_now()}
        if details:
            payload["details"] = details
        self._send(status, payload)

    def _auth(self, write=False):
        key = self.headers.get("X-API-Key", "")
        if not key or key not in {ADMIN_KEY, VIEWER_KEY}:
            self._error(401, "UNAUTHORIZED", "Thieu hoac sai API key, vui long gui header X-API-Key hop le")
            return False
        if write and key != ADMIN_KEY:
            self._error(403, "FORBIDDEN", "API key hop le nhung khong co quyen tao phieu ban giao")
            return False
        return True

    def do_GET(self):
        self._rid()
        path = urlparse(self.path).path
        if path == "/health":
            self._send(200, {"status": "UP", "service": SERVICE, "version": "1.0.0", "timestamp": utc_now()})
            return
        if not path.startswith("/v1/device-handovers"):
            self._error(404, "NOT_FOUND", "Khong tim thay endpoint")
            return
        if not self._auth(write=False):
            return
        if path == "/v1/device-handovers":
            self._send(200, {"items": list(handovers.values()), "count": len(handovers)})
            return
        match = re.fullmatch(r"/v1/device-handovers/([^/]+)", path)
        if not match:
            self._error(400, "INVALID_HANDOVER_ID", "Ma phieu ban giao khong hop le")
            return
        handover_id = match.group(1)
        if not re.fullmatch(r"HD[0-9]{3,}", handover_id):
            self._error(400, "INVALID_HANDOVER_ID", "Ma phieu phai co dang HDxxx")
            return
        item = handovers.get(handover_id)
        if not item:
            self._error(404, "HANDOVER_NOT_FOUND", "Khong tim thay phieu ban giao")
            return
        self._send(200, item)

    def do_POST(self):
        self._rid()
        if urlparse(self.path).path != "/v1/device-handovers":
            self._error(404, "NOT_FOUND", "Khong tim thay endpoint")
            return
        if not self._auth(write=True):
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 1_000_000:
                raise ValueError("empty or oversized body")
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            if not isinstance(data, dict):
                raise ValueError("body must be an object")
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            self._error(400, "INVALID_HANDOVER_DATA", "Request body phai la JSON object hop le")
            return

        required = ["deviceId", "sender", "receiver", "handoverDate", "condition"]
        details = []
        for field in required:
            value = data.get(field)
            if not isinstance(value, str) or not value.strip():
                details.append({"field": field, "issue": "Truong nay la bat buoc va khong duoc de trong"})
        if data.get("condition") not in {"GOOD", "DAMAGED"}:
            details.append({"field": "condition", "issue": "Gia tri phai la GOOD hoac DAMAGED"})
        try:
            date.fromisoformat(data.get("handoverDate", ""))
        except (TypeError, ValueError):
            details.append({"field": "handoverDate", "issue": "Ngay phai theo dinh dang YYYY-MM-DD"})
        if details:
            self._error(400, "INVALID_HANDOVER_DATA", "Du lieu ban giao khong hop le", details)
            return

        device_id = data["deviceId"].strip()
        if device_id in active_devices:
            self._error(409, "HANDOVER_CONFLICT", "Thiet bi dang trong mot qua trinh ban giao khac")
            return
        handover_id = "HD%03d" % (max([int(x[2:]) for x in handovers] or [0]) + 1)
        item = {key: data[key] for key in required}
        if "note" in data:
            item["note"] = data["note"]
        item["handoverId"] = handover_id
        handovers[handover_id] = item
        active_devices.add(device_id)
        self._send(201, item, {"Location": f"/v1/device-handovers/{handover_id}"})

    def do_PUT(self):
        self._rid()
        self._error(405, "METHOD_NOT_ALLOWED", "Phuong thuc nay khong duoc ho tro")

    def do_DELETE(self):
        self._rid()
        self._error(405, "METHOD_NOT_ALLOWED", "Phuong thuc nay khong duoc ho tro")


if __name__ == "__main__":
    try:
        server = ThreadingHTTPServer((HOST, PORT), ApiHandler)
        print(f"Serving {SERVICE} on {HOST}:{PORT}", flush=True)
        server.serve_forever()
    except OSError as exc:
        print(f"Unable to start server on {HOST}:{PORT}: {exc}", file=sys.stderr, flush=True)
        raise


