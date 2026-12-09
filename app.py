#!/usr/bin/env python3
"""Flask HTTP API for DocumentReader — wraps sdk.py. Use with Postman or ``python demo``.

Exposes /api/* for Postman, curl, and the Gradio demo. Does not embed Gradio.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from flask import Flask, Response, request
from werkzeug.exceptions import HTTPException

import http_body
import license_ux
import sdk

ROOT = Path(__file__).resolve().parent
app = Flask(__name__)


def envelope(success: bool, code: int, message: str, data=None, status: int = 200):
    return Response(
        json.dumps(
            {
                "success": success,
                "code": code,
                "message": message,
                "request_id": None,
                "result": data,
            }
        ),
        status=status,
        mimetype="application/json",
    )


def sdk_json(result):
    raw = result if isinstance(result, (bytes, bytearray)) else str(result).encode()
    return Response(raw, mimetype="application/json")


@app.after_request
def cors(resp):
    resp.headers["Access-Control-Allow-Origin"] = "*"
    resp.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return resp


@app.route("/api/<path:_unused>", methods=["OPTIONS"])
def options(_unused):
    return Response(status=204)


@app.get("/api/v1/health")
def health():
    return envelope(True, 0, "OK", {"status": "ok"})


@app.get("/api/v1/license/device-id")
def machinecode():
    return envelope(True, 0, "OK", {"deviceId": sdk.get_machine_code()})


@app.get("/api/v1/licenseStatus")
def license_status():
    license_ux.reload_if_changed(ROOT, sdk.activate)
    return envelope(True, 0, "OK", sdk.get_license_status())


@app.get("/api/v1/backend")
def backend():
    name = (os.environ.get("LIVEPLUGIN_BACKEND") or "cpu").strip().lower()
    return envelope(
        True,
        0,
        "OK",
        {
            "product": "DocumentReader",
            "sdk_version": "1.0.0",
            "backend": name or "cpu",
        },
    )


@app.post("/api/v1/license/activate")
def activate():
    raw = http_body.activate_license_bytes()
    if not raw:
        return envelope(False, -1, "Empty license", None)
    path = license_ux.save_license(ROOT, raw)
    res = sdk.activate(str(path))
    license_ux.remember_loaded(ROOT)
    mc = sdk.get_machine_code()
    if res != 0:
        return envelope(
            False, -1, "Invalid license", {"activated": False, "deviceId": mc}
        )
    sdk.init_sdk()
    return envelope(
        True, 0, "Successfully activated", {"activated": True, "deviceId": mc}
    )


@app.post("/api/v1/documents/process")
def document_process():
    license_ux.reload_if_changed(ROOT, sdk.activate)
    data = http_body.parse_body()
    images = data.get("images")
    if images is None and data.get("image") is not None:
        images = [data["image"]]
    # Prefer nested options; also accept modern FaceSDK keys at the request root.
    # Public keep-list (+ legacy isCropped/response for old callers).
    modern_keys = (
        "lang", "checks", "checksStrict", "verifyStrict", "photo", "fine",
        "response", "isCropped",
    )
    options = data.get("options") if isinstance(data.get("options"), dict) else {}
    options = dict(options)
    for k in modern_keys:
        if k in data and k not in options:
            options[k] = data[k]
    if not options:
        options = {
            k: data[k]
            for k in ("response", "isCropped")
            if k in data
        }
    return sdk_json(
        sdk.document_process(images or [], data.get("rfid") or "", options or None)
    )


def _split_document_pages():
    data = http_body.parse_body()
    images = data.get("images")
    if images is None and data.get("image") is not None:
        images = [data["image"]]
    extra = {}
    if isinstance(data.get("options"), dict):
        extra.update({k: v for k, v in data["options"].items() if k != "response"})
    for k in (
        "lang", "checks", "checksStrict", "verifyStrict", "photo", "fine",
        "isCropped",
    ):
        if k in data and k not in extra:
            extra[k] = data[k]
    if "isCropped" in data:
        extra["isCropped"] = data["isCropped"]
    return images or [], data.get("rfid") or "", extra


@app.post("/api/v1/documents/recognize")
def document_recognition():
    """OCR / MRZ / barcode only. Caller response flags are ignored."""
    license_ux.reload_if_changed(ROOT, sdk.activate)
    images, rfid, extra = _split_document_pages()
    return sdk_json(sdk.document_recognition(images, rfid, extra or None))


@app.post("/api/v1/documents/liveness")
def document_liveness():
    """Authenticity / security only. Caller response flags are ignored."""
    license_ux.reload_if_changed(ROOT, sdk.activate)
    images, rfid, extra = _split_document_pages()
    return sdk_json(sdk.document_liveness(images, rfid, extra or None))


@app.post("/api/v1/documents/general")
def general_process():
    license_ux.reload_if_changed(ROOT, sdk.activate)
    data = http_body.parse_body()
    return sdk_json(sdk.general_process(data.get("image") or "", data.get("options")))


@app.errorhandler(HTTPException)
def http_error(ex: HTTPException):
    if ex.code == 404:
        return envelope(False, -10, "Not found", None, 404)
    return envelope(False, -19, ex.description or str(ex), None, ex.code or 500)


@app.errorhandler(Exception)
def fail(ex: Exception):
    if isinstance(ex, HTTPException):
        return http_error(ex)
    return envelope(False, -19, str(ex), None, 500)


def main() -> None:
    license_ux.bootstrap(
        ROOT,
        get_machine_code=sdk.get_machine_code,
        activate=sdk.activate,
        init_sdk=sdk.init_sdk,
    )
    port = int(os.environ.get("PORT", os.environ.get("DOCSDK_PORT", "8082")))
    host = os.environ.get("DOCSDK_BIND_HOST", "0.0.0.0")
    print("API listening on http://{0}:{1}".format(host, port))
    app.run(host=host, port=port, threaded=True)


if __name__ == "__main__":
    main()
