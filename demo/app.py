"""Gradio UI — HTTP client for the FaceSDK ID Document API.

Local only. Start the API first (run.bat on Windows, ./run.sh on Linux), then ``python demo``.
The same file serves all ID Document products; the product block below picks
recognition (OCR / MRZ / barcode / images), liveness (authenticity), or both.
"""

from __future__ import annotations

import base64
import json
import os
import time
from pathlib import Path

import gradio as gr
import requests

import ui

# ---- product settings (the only lines that differ between ID Document repos)
PRODUCT = "ID Document Recognition + Liveness"
RECOGNITION = True   # OCR / MRZ / barcode / cropped images
LIVENESS = True      # document authenticity checks
DEFAULT_API_PORT = "8082"
DEFAULT_DEMO_PORT = "9082"
START_HINT = "run.bat"
# ----

if RECOGNITION:
    from images_view import gallery_from_payload
    from result_view import _overall_label, _verification, build_result_view
if LIVENESS:
    from security_view import _status_kind, security_view_from_payload

# Language picker (full names from SDK maps). Field/want picker removed — always full OCR.
try:
    import token_names
    LANG_CHOICES = token_names.LANGUAGES
except Exception:  # noqa: BLE001
    LANG_CHOICES = [("English", "en")]
DEFAULT_LANGS: list[str] = []  # empty = all languages (full default)
DEFAULT_CHECKS = ["sharp", "glare", "cover"]

APP_ROOT = Path(__file__).resolve().parent.parent
SAMPLES = APP_ROOT / "assets" / "examples" / "samples"
API = os.environ.get(
    "API_BASE",
    f"http://127.0.0.1:{os.environ.get('PORT', os.environ.get('DOCSDK_PORT', DEFAULT_API_PORT))}",
).rstrip("/")
DEMO_PORT = int(os.environ.get("DEMO_PORT", DEFAULT_DEMO_PORT))
esc = ui.esc

if RECOGNITION and LIVENESS:
    ACTION, INTRO = "Recognize", ("<strong>Read and verify</strong> an ID document: fields from the visual zone, MRZ "
                                  "and barcode, portrait and signature crops, plus authenticity checks for printed "
                                  "copies and screen photos.")
elif RECOGNITION:
    ACTION, INTRO = "Recognize", ("<strong>Read</strong> an ID document: fields from the visual zone, MRZ and barcode, "
                                  "with portrait and signature crops.")
else:
    ACTION, INTRO = "Check liveness", ("<strong>Document liveness</strong>: is this the physical document, or a "
                                       "printed copy or a photo of a screen?")


def _license_status() -> tuple[bool, dict]:
    try:
        r = requests.get(f"{API}/api/v1/licenseStatus", timeout=5)
        body = r.json() if r.ok else {}
        data = body.get("result") if isinstance(body, dict) else None
        return True, data if isinstance(data, dict) else {}
    except Exception:  # noqa: BLE001
        return False, {}


def header_html() -> str:
    online, status = _license_status()
    return ui.header_html(PRODUCT, "Standard", API, status=status, online=online)


def _b64(path: str) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")


def _document_examples() -> list[list[str | None]]:
    images = ui.list_images(SAMPLES)
    files = {p.name: p for p in images}
    pairs: list[list[str | None]] = []
    used: set[str] = set()
    for path in sorted(files.values()):
        if "_front" not in path.stem:
            continue
        base = path.stem.rsplit("_front", 1)[0]
        back = next((files[f"{base}_back{s}"] for s in ui.IMAGE_SUFFIXES if f"{base}_back{s}" in files), None)
        pairs.append([str(path), str(back) if back else None])
        used.add(path.name)
        if back:
            used.add(back.name)
    pairs += [[str(p), None] for p in images if p.name not in used]
    return pairs


# ---------------------------------------------------------------- verdict


def _liveness_state(payload: dict) -> tuple[str, str]:
    """('ok' | 'bad' | 'idle', label) for the document authenticity result."""
    sec = payload.get("authenticity")
    if not isinstance(sec, dict):
        return "idle", "Not checked"
    kind = _status_kind(sec.get("overall"))
    label = str(sec.get("label") or "").strip()
    if kind == "success":
        return "ok", label or "Genuine"
    if kind == "fail":
        return "bad", label or "Failed"
    return "idle", label or "Not checked"


def _verdict(payload: dict, elapsed_ms: float) -> str:
    err = payload.get("errorCode")
    # A non-zero errorCode can come with a complete result (e.g. one page not
    # recognized), so it only counts as a failure when nothing usable came back.
    usable = (RECOGNITION and payload.get("documentName")) or (
        LIVENESS and isinstance(payload.get("authenticity"), dict)
    )
    if err not in (None, 0) and not usable:
        message = payload.get("message") or payload.get("errorMessage") or f"errorCode {err}"
        return ui.verdict_html("bad", "Could not process the document", esc(message))

    metrics: list[tuple[str, str]] = []
    kind, title, detail = "ok", "Document processed", ""
    if RECOGNITION:
        name = payload.get("documentName") or "Unknown document type"
        country = payload.get("countryName") or ""
        verify = _verification(payload)
        verify_label = _overall_label(verify.get("result")) if verify else "Not checked"
        title = str(name)
        detail = esc(country)
        if verify_label == "Not verified":
            kind = "warn"
        metrics += [("Country", country or "—"), ("Field cross-check", verify_label)]
        confidence = payload.get("confidence")
        if isinstance(confidence, (int, float)):
            metrics.append(("Type confidence", f"{confidence:.3f}"))
    if LIVENESS:
        live_kind, live_label = _liveness_state(payload)
        metrics.append(("Liveness", live_label))
        if not RECOGNITION:
            kind = {"ok": "ok", "bad": "bad"}.get(live_kind, "warn")
            title = {"ok": "Genuine document", "bad": "Liveness check failed"}.get(live_kind, "Liveness not checked")
            detail = esc(live_label)
        elif live_kind == "bad":
            kind = "bad"
            detail = (detail + " · " if detail else "") + "Liveness check failed"
    metrics.append(("Round trip", f"{elapsed_ms:.0f} ms"))
    big_tag = ""
    if LIVENESS and RECOGNITION:
        live_kind, live_label = _liveness_state(payload)
        cls = {"ok": "fp-tag-live", "bad": "fp-tag-spoof"}.get(live_kind, "fp-tag-warn")
        big_tag = f'<span class="{cls}">Liveness · {esc(live_label)}</span>'
    return ui.verdict_html(kind, title, detail, extra=big_tag) + ui.metrics_html(metrics)


def idle_html() -> str:
    return ui.verdict_html("idle", "No result yet",
                           f"Upload the front (and back if it has one), or pick a sample, then press {ACTION}.")


# ---------------------------------------------------------------- action


def _outputs(verdict: str, summary: str = "", rows=None, sec_summary: str = "", sec_rows=None,
             gallery=None, raw: str = ""):
    out = [verdict]
    if RECOGNITION:
        out += [summary, rows or []]
    if LIVENESS:
        out += [sec_summary, sec_rows or []]
    if RECOGNITION:
        out += [gallery or []]
    out.append(raw)
    return tuple(out)


def _as_tokens(value) -> list[str]:
    """Accept a dropdown list or a legacy comma string; return clean tokens."""
    if isinstance(value, (list, tuple)):
        return [str(x).strip() for x in value if str(x).strip()]
    return [x.strip() for x in str(value or "").split(",") if x.strip()]


def _build_options(lang, checks: list[str] | None, checks_strict: bool, verify_strict: bool,
                   cropped: bool, merge_names: bool, qa_min_dpi, qa_max_tilt, qa_margin) -> dict:
    """Public keep-list options only. Pipeline is always full KYC + verify in the SDK."""
    opts: dict = {}
    langs = _as_tokens(lang)
    if langs:
        opts["lang"] = langs
    # Public QA trio; empty list disables QA.
    opts["checks"] = [c for c in (checks or []) if c in ("sharp", "glare", "cover")]
    if checks_strict and opts["checks"]:
        opts["checksStrict"] = True
    if verify_strict and LIVENESS:
        opts["verifyStrict"] = True
    if cropped:
        opts["photo"] = {"cropped": True}
    fine: dict = {"mergeNames": bool(merge_names)}
    # Defaults match SDK: 150 dpi / 10° / 0% indent (0 is a valid margin).
    dpi = int(qa_min_dpi) if isinstance(qa_min_dpi, (int, float)) else 150
    tilt = int(qa_max_tilt) if isinstance(qa_max_tilt, (int, float)) else 10
    margin = int(qa_margin) if isinstance(qa_margin, (int, float)) else 0
    fine["qa"] = {"minDpi": dpi, "maxTilt": tilt, "margin": margin}
    opts["fine"] = fine
    return opts


def process(front, back, lang, checks, checks_strict, verify_strict, cropped,
            merge_names, qa_min_dpi, qa_max_tilt, qa_margin):
    online, lic = _license_status()
    if not online:
        return _outputs(ui.verdict_html("bad", "API offline", f"Start the API with {START_HINT} first."))
    if not lic.get("licensed"):
        return _outputs(ui.verdict_html("warn", "Not licensed", "Activate with your license key first."))
    if not front:
        return _outputs(ui.verdict_html("warn", "Add the front of the document first"))
    missing = []
    if RECOGNITION and not lic.get("recognition"):
        missing.append("recognition (OCR / MRZ / barcode)")
    if LIVENESS and not lic.get("authenticity"):
        missing.append("liveness")

    images = [{"image": _b64(front), "page_idx": 0}]
    if back:
        images.append({"image": _b64(back), "page_idx": 1})
    options = _build_options(lang, checks, checks_strict, verify_strict, cropped,
                             merge_names, qa_min_dpi, qa_max_tilt, qa_margin)
    if RECOGNITION:
        path = "/api/v1/documents/process"
        body = {"images": images, "options": options}
    else:
        path, body = "/api/v1/documents/liveness", {"images": images, "options": options}

    started = time.perf_counter()
    try:
        r = requests.post(f"{API}{path}", json=body, timeout=180)
    except Exception as ex:  # noqa: BLE001
        return _outputs(ui.verdict_html("bad", "Request failed", esc(ex)))
    elapsed = (time.perf_counter() - started) * 1000
    try:
        payload = r.json()
    except Exception:  # noqa: BLE001
        return _outputs(ui.verdict_html("bad", f"Invalid response (HTTP {r.status_code})"), raw=r.text or "")
    raw_obj = {
        "requestOptions": options,
        "response": payload if isinstance(payload, dict) else payload,
    }
    raw = json.dumps(raw_obj, indent=2, ensure_ascii=False)
    if not isinstance(payload, dict):
        return _outputs(ui.verdict_html("bad", "Unexpected response"), raw=raw)

    verdict = _verdict(payload, elapsed)
    notes = [f"Not on this license: {', '.join(missing)}."] if missing else []
    if payload.get("licenseError"):
        notes.append(f"License: {payload['licenseError']}")
    fine = options.get("fine") or {}
    notes.append(
        f"lang={options.get('lang') or 'all'} · "
        f"checks={options.get('checks')} · "
        f"checksStrict={bool(options.get('checksStrict'))} · "
        f"verifyStrict={bool(options.get('verifyStrict'))} · "
        f"fine={list(fine.keys()) or '—'}"
    )
    if notes:
        verdict += "".join(f'<p class="fp-alert warn">{esc(n)}</p>' for n in notes)

    summary = rows = sec_summary = sec_rows = gallery = None
    if RECOGNITION:
        summary, rows = build_result_view(payload)
        gallery = gallery_from_payload(payload)
        if not gallery:
            summary += "\n\n*No portrait, signature or page crops in this response.*"
    if LIVENESS:
        sec_summary, sec_rows = security_view_from_payload(payload)
    return _outputs(verdict, summary or "", rows, sec_summary or "", sec_rows, gallery, raw)


def _settings_summary_html(langs, checks, checks_strict, verify_strict) -> str:
    """Compact chip row shown on the main panel so settings are visible without opening the dialog."""
    def chip(text: str) -> str:
        return f'<span class="fp-count">{esc(text)}</span>'
    chips = [
        chip(f"{len(langs or [])} lang" if langs else "lang · all"),
        chip(f"{len(checks or [])} QA"),
    ]
    if checks_strict:
        chips.append(chip("checksStrict"))
    if LIVENESS and verify_strict:
        chips.append(chip("verifyStrict"))
    return ('<p class="fp-hint" style="margin:8px 0 0">Current settings — open '
            '<b>Scan settings</b> to change:</p>'
            '<div class="fp-counts">' + "".join(chips) + "</div>")

# ---------------------------------------------------------------- layout


def main() -> None:
    examples = _document_examples()
    with gr.Blocks(title=f"FaceSDK {PRODUCT}", fill_width=True) as demo:
        header = gr.HTML(header_html())
        ui.consent_row("Documents are processed only on this computer. Nothing is sent to FaceSDK or anyone else.")
        gr.HTML(f'<p class="fp-intro">{INTRO}</p>')
        with gr.Row(equal_height=False):
            with gr.Column(scale=5, elem_classes=["fp-panel"]):
                with gr.Row():
                    front = gr.Image(type="filepath", label="Front", sources=["upload", "webcam", "clipboard"], height=260)
                    back = gr.Image(type="filepath", label="Back (optional)", sources=["upload", "webcam", "clipboard"], height=260)
                if examples:
                    gr.Examples(examples, inputs=[front, back], label="Samples (front and back)")
                open_settings = gr.Button("⚙︎  Scan settings", elem_classes=["fp-settings-btn"], size="lg")
                settings_summary = gr.HTML(_settings_summary_html(
                    DEFAULT_LANGS, DEFAULT_CHECKS, False, False))
                btn = gr.Button(ACTION, elem_classes=["primary"], size="lg")
            with gr.Column(scale=6, elem_classes=["fp-panel"]):
                verdict = gr.HTML(idle_html())
                outputs = [verdict]
                with gr.Tabs():
                    if RECOGNITION:
                        with gr.Tab("Fields"):
                            summary = gr.Markdown("*Fields from the visual zone, MRZ and barcode appear here.*")
                            table = ui.result_dataframe()
                        outputs += [summary, table]
                    if LIVENESS:
                        with gr.Tab("Liveness"):
                            sec_summary = gr.Markdown("*Authenticity checks for each page appear here.*")
                            sec_table = ui.result_dataframe(headers=["Page", "Check", "Status"], label="Liveness by page")
                        outputs += [sec_summary, sec_table]
                    if RECOGNITION:
                        with gr.Tab("Images"):
                            gallery = ui.result_gallery(label="Portrait, signature and page crops")
                        outputs.append(gallery)
                    with gr.Tab("Raw JSON"):
                        raw = gr.Code(language="json", label="API response")
                    outputs.append(raw)

        # ---- Scan settings dialog (modal) — keep list only ----------------
        with gr.Group(elem_classes=["fp-sheet"], visible=False) as settings_modal:
            with gr.Column(elem_classes=["fp-dialog"]):
                with gr.Row(elem_classes=["fp-dialog-head"]):
                    gr.HTML('<p class="fp-h2">Scan settings</p>')
                    close_settings = gr.Button("✕", elem_classes=["fp-x"], size="sm", min_width=44)
                gr.HTML(
                    '<p class="fp-hint">Pipeline is always full identity'
                    + (' + authenticity' if LIVENESS else '')
                    + '. Empty language list = all languages; all visual fields are extracted.</p>'
                )
                with gr.Group():
                    gr.HTML('<p class="fp-group-title">Visual zone</p>')
                    lang = gr.Dropdown(
                        choices=LANG_CHOICES, value=DEFAULT_LANGS,
                        multiselect=True, filterable=True,
                        label="Languages (lang / LCID filter)",
                        info="Leave empty for all languages.",
                    )
                    merge_names = gr.Checkbox(
                        label="Merge names across sources (fine.mergeNames)", value=True,
                        info="Prefer the longest name spelling when sources differ. Default on.",
                    )
                with gr.Group():
                    gr.HTML('<p class="fp-group-title">Image quality</p>')
                    checks = gr.CheckboxGroup(
                        choices=[
                            ("Focus (sharp)", "sharp"),
                            ("Glare (glare)", "glare"),
                            ("Occlusion (cover)", "cover"),
                        ],
                        value=DEFAULT_CHECKS,
                        label="QA gates",
                        info="Uncheck all to disable image QA.",
                    )
                    checks_strict = gr.Checkbox(
                        label="Affect the overall status (checksStrict)", value=False)
                    with gr.Row():
                        qa_min_dpi = gr.Number(
                            label="DPI threshold (dpi)", value=150, precision=0,
                            info="Minimum resolution in dpi (fine.qa.minDpi). Default 150.",
                        )
                        qa_max_tilt = gr.Number(
                            label="Angle threshold (°)", value=10, precision=0,
                            info="Max tilt in degrees (fine.qa.maxTilt). Default 10.",
                        )
                        qa_margin = gr.Number(
                            label="Document position indent (%)", value=0, precision=0,
                            info="Min edge gap as percent of image (fine.qa.margin). Default 0.",
                        )
                with gr.Group():
                    gr.HTML('<p class="fp-group-title">Other</p>')
                    verify_strict = gr.Checkbox(
                        label="Stricter security status (verifyStrict)", value=False, visible=LIVENESS)
                    cropped = gr.Checkbox(label="Already edge-cropped (photo.cropped)", value=False)
                done_settings = gr.Button("Done", elem_classes=["primary", "fp-dialog-done"])

        def _close_and_summarize(lg, ck, cs, vs):
            return gr.update(visible=False), _settings_summary_html(lg, ck, cs, vs)

        open_settings.click(lambda: gr.update(visible=True), outputs=[settings_modal])
        close_settings.click(lambda: gr.update(visible=False), outputs=[settings_modal])
        done_settings.click(
            _close_and_summarize,
            inputs=[lang, checks, checks_strict, verify_strict],
            outputs=[settings_modal, settings_summary],
        )

        btn.click(
            process,
            inputs=[front, back, lang, checks, checks_strict, verify_strict, cropped,
                    merge_names, qa_min_dpi, qa_max_tilt, qa_margin],
            outputs=outputs,
        )
        btn.click(header_html, outputs=[header])
        demo.load(header_html, outputs=[header])

    print(f"Gradio demo -> http://127.0.0.1:{DEMO_PORT}  (API {API})")
    ui.launch(demo, DEMO_PORT, server_name="0.0.0.0")


if __name__ == "__main__":
    main()
