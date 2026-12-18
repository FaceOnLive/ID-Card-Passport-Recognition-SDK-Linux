<!-- faceonlive-brand:start -->
<p align="center">
  <a href="https://faceonlive.com/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux"><img src="https://raw.githubusercontent.com/FaceOnLive/.github/main/profile/assets/faceonlive-banner.svg" alt="FaceOnLive" width="288" height="100"></a>
</p>

<p align="center">
<a href="https://solutions.faceonlive.si/docs?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux"><img src="https://raw.githubusercontent.com/FaceOnLive/.github/main/profile/assets/buttons/docs.svg" alt="Read the docs" width="137" height="28"></a>&nbsp;
<a href="https://huggingface.co/FaceOnLive"><img src="https://raw.githubusercontent.com/FaceOnLive/.github/main/profile/assets/buttons/demos.svg" alt="Try live demos" width="142" height="28"></a>&nbsp;
<a href="https://faceonlive.com/contacts/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux"><img src="https://raw.githubusercontent.com/FaceOnLive/.github/main/profile/assets/buttons/evaluation.svg" alt="Request evaluation" width="152" height="28"></a>
<br>
<a href="https://faceonlive.com/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux" title="FaceOnLive website"><img src="https://raw.githubusercontent.com/FaceOnLive/.github/main/profile/assets/icons/faceonlive.svg" alt="FaceOnLive website" width="24" height="24"></a>&ensp;
<a href="mailto:contact@faceonlive.com" title="Email FaceOnLive"><img src="https://raw.githubusercontent.com/FaceOnLive/.github/main/profile/assets/icons/email.svg" alt="Email FaceOnLive" width="24" height="24"></a>&ensp;
<a href="https://www.linkedin.com/company/faceonlive-sdk/" title="FaceOnLive on LinkedIn"><img src="https://raw.githubusercontent.com/FaceOnLive/.github/main/profile/assets/icons/linkedin.svg" alt="FaceOnLive on LinkedIn" width="24" height="24"></a>&ensp;
<a href="https://x.com/face_on_live" title="FaceOnLive on X"><img src="https://raw.githubusercontent.com/FaceOnLive/.github/main/profile/assets/icons/x.svg" alt="FaceOnLive on X" width="24" height="24"></a>&ensp;
<a href="https://huggingface.co/FaceOnLive" title="FaceOnLive on Hugging Face"><img src="https://raw.githubusercontent.com/FaceOnLive/.github/main/profile/assets/icons/huggingface.svg" alt="FaceOnLive on Hugging Face" width="24" height="24"></a>
<br>
<a href="https://solutions.faceonlive.si/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux"><img src="https://raw.githubusercontent.com/FaceOnLive/.github/main/profile/assets/agent-solutions-badge.png" alt="Agent Solutions" width="168" height="23" align="absmiddle"></a>&nbsp;
Self-hosted identity checks for AI agents via MCP and REST.
</p>

<p align="center"><sub><b>ID card, passport and driver license recognition for Linux: OCR, MRZ reading and ID document liveness detection. On-premise / on-device, fully offline. FaceOnLive.</b></sub></p>

> Part of the [FaceOnLive](https://faceonlive.com/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux) on-premises identity verification suite · [solutions.faceonlive.si](https://solutions.faceonlive.si/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux) · [ID-Card-Passport-Recognition-SDK-Linux on GitHub](https://github.com/FaceOnLive/ID-Card-Passport-Recognition-SDK-Linux)
<!-- faceonlive-brand:end -->

# FaceOnLive ID Card, Passport & Driver License Recognition SDK for Linux — OCR, MRZ & Document Liveness

<!-- faceonlive-overview:start -->
<p align="center">
<img src="https://img.shields.io/badge/platform-Linux-7A5BC4?style=flat-square&logo=linux&logoColor=white" alt="badge">
<img src="https://img.shields.io/badge/runs-100%25_offline-2A1E3D?style=flat-square" alt="badge">
<img src="https://img.shields.io/badge/by-FaceOnLive-EC8A3A?style=flat-square" alt="badge">
</p>

On-premise **ID card, passport and driver license recognition server for Linux**: OCR, MRZ reading and ID document liveness detection behind a REST API, fully offline.

| | |
| --- | --- |
| **Platform** | Linux |
| **Integration** | REST API · Python |
| **Deployment** | On-premise server — your hardware, your network |
| **Website** | [faceonlive.com](https://faceonlive.com/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux) · [solutions.faceonlive.si](https://solutions.faceonlive.si/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux) |

### Highlights

- **Document recognition** — ID cards, passports and driver licenses
- **Data extraction** — OCR, MRZ, barcode and QR fields
- **ID document liveness** — screening for copies and screen replays
- **Private by design** — offline, no cloud calls; documents stay on your device or server

### Use cases

eKYC / KYC onboarding · bank, fintech and telecom account opening · hotel, airport and visitor registration · age-restricted sales · document fraud screening.
<!-- faceonlive-overview:end -->

<!-- faceonlive-seo:start -->
## ID document recognition on Linux: FAQ

**How do I scan ID cards, passports and driver licenses on Linux?**
The SDK reads the document from the camera or an image and returns structured data: OCR for the printed fields, MRZ for passports and ID cards, and barcode or QR data. It runs on your own server with no cloud calls.

**Can it detect fake IDs (document forensics)?**
ID document liveness screens for copies and screen replays. With a Recognition + Liveness license it also reports document authenticity checks: physical document, security patterns, photo origin and barcode format. It is a visual authenticity check, not a lookup against the issuing authority.

**Does it work offline? Where do the ID images go?**
It works offline. Document images and extracted data stay on your server; nothing is sent to FaceOnLive.

**How do I verify that the person is the one on the ID?**
Read the document, check the selfie with face liveness, then match the selfie to the ID portrait. See the related repositories below for each step.

**How do I get a license?**
Request a trial at [solutions.faceonlive.si](https://solutions.faceonlive.si/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux). License keys are bound to your server's machine code, which the server prints on startup.

**Prefer an API to hosting it yourself?**
See the [hosted API option](https://solutions.faceonlive.si/hosted-api?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux): the same kinds of checks as REST endpoints, with nothing to host.

### Related repositories

| Need | Repository |
|---|---|
| Face recognition + liveness (Linux) | [Face-Recognition-SDK-Linux](https://github.com/FaceOnLive/Face-Recognition-SDK-Linux) |
| Face liveness / anti-spoofing (Linux) | [Face-Liveness-Detection-SDK-Linux](https://github.com/FaceOnLive/Face-Liveness-Detection-SDK-Linux) |
| ID document liveness & forensics (Linux) | [ID-Document-Liveness-Detection-SDK-Linux](https://github.com/FaceOnLive/ID-Document-Liveness-Detection-SDK-Linux) |
| Deepfake detection (Linux) | [DeepFake-Detection-SDK-Linux](https://github.com/FaceOnLive/DeepFake-Detection-SDK-Linux) |
| MRZ parser for passports and ID cards (Python + JS) | [mrz-parser](https://github.com/FaceOnLive/mrz-parser) |
| eKYC reference app (ID + selfie) | [ekyc-reference-app](https://github.com/FaceOnLive/ekyc-reference-app) |
| Python client for the Identity Hub API | [faceonlive-python](https://github.com/FaceOnLive/faceonlive-python) |
| eKYC, liveness and ID verification guides | [kyc-guides](https://github.com/FaceOnLive/kyc-guides) |
| Identity verification for AI agents (MCP) | [IDV-Agent](https://github.com/FaceOnLive/IDV-Agent) |

**Next step:** [read the Linux docs](https://solutions.faceonlive.si/docs?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux#doc-linux) or [request a trial](https://solutions.faceonlive.si/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux).

<!-- faceonlive-seo:end -->


## Quick start

- **Local:** download CPU runtime into `lib/cpu/` — [Start the API](#local-linux-runsh), then `./run.sh` — API on **8082**
- **Confirm it is running:** `curl -s http://127.0.0.1:8082/api/v1/health` (no license needed yet)
- Contact FaceOnLive with your machine code to obtain a license key, then activate with `POST /api/v1/license/activate` — [Activate your license](#activate-your-license)
- **Try it:** Postman, curl, or local Gradio demo on **9082** (`python3 demo`)

## Features

| Feature                                                | Supported |
| ------------------------------------------------------ | --------- |
| ID card, passport, and driver's license recognition    | ✓         |
| MRZ, barcode, QR, and OCR data extraction              | ✓         |
| Document detection and type classification             | ✓         |
| Auto-capture and image quality analysis                | ✓         |
| Face, portrait, and signature extraction from document | ✓         |
| NFC / RFID chip reading (where available)              | ✓         |
| Document authenticity / liveness checks                | ✓         |

## Start the API

You do **not** need a license to start the API. The server prints your machine code on startup, which you'll need to [activate your license](#activate-your-license). Product endpoints unlock after you activate.

### Local Linux (`./run.sh`)

This option runs the server directly on your machine. It requires glibc **2.38 or newer** (for example, Ubuntu 24.04). Check your version with `ldd --version`. No GPU is needed; this product runs on CPU only.

#### 1. Go to the project folder

```bash
cd ID-Card-Passport-Recognition-SDK-Linux
```

#### 2. Download the runtime

The `lib/cpu/` folder is empty on GitHub because the native libraries and model files are too large to host there.

1. Download **`runtime.zip`** from [Releases](https://github.com/FaceOnLive/ID-Card-Passport-Recognition-SDK-Linux/releases).
2. Extract it.
3. Place the files **directly** in `lib/cpu/`, not in a subfolder.

Your project should look like this:

```text
ID-Card-Passport-Recognition-SDK-Linux/
└── lib/
    └── cpu/
        ├── libDocumentReaderSDK.so
        ├── libdoc-eng.so
        ├── documentsdk_models.dat
        └── ... (remaining runtime files)
```

> ⚠️ If the archive nests the files in a folder, move them up so you don't end up with `lib/cpu/SomeFolder/libDocumentReaderSDK.so`.

#### 3. Install dependencies and run

```bash
pip3 install -r requirements.txt
./run.sh
```

The API starts at **http://127.0.0.1:8082**, and the machine code is printed in the terminal. Continue with [Activate your license](#activate-your-license).

## Activate your license

Licenses work **offline** and are tied to the machine code of the environment where the server runs.

1. **Start the server** with `./run.sh` (see [Start the API](#start-the-api)). You don't need a license for the first start.
2. **Get your machine code.** It's printed in the startup log, or you can fetch it with `GET /api/v1/license/device-id`.
3. **Send the machine code to FaceOnLive**. We'll reply with a license key for that machine code.
4. **Activate the license.** Save the license key to `license.txt` in the project root, replacing anything already in the file. Then send it to the running server:

   ```bash
   curl -s -X POST http://127.0.0.1:8082/api/v1/license/activate \
     -H 'Content-Type: text/plain' \
     --data-binary @license.txt
   ```

### License capabilities (Recognition + Liveness)

After activation, `GET /api/v1/licenseStatus` reports what the key unlocks. The Gradio demo shows the same summary as **License: …** at the top of the page.

| Capability                  | Meaning                                                                                   |
| --------------------------- | ----------------------------------------------------------------------------------------- |
| **Recognition**             | OCR, MRZ, barcode/QR, and document type classification                                    |
| **Liveness** (authenticity) | Document authenticity: physical document, security patterns, photo origin, barcode format |

Typical labels:

- **Recognition + Liveness** — full identity verification (Fields + Liveness tabs)
- **Recognition** — OCR, MRZ, and barcode only; Security stays empty / not checked
- **Liveness** — authenticity / document liveness only; OCR/MRZ/barcode stays empty / not checked
- **Not licensed** — machine code only until you activate

Check status anytime:

```bash
curl -s http://127.0.0.1:8082/api/v1/licenseStatus
```

Authenticity is **not** requested with a flag any more. `POST /api/v1/documents/process` always runs the full pipeline — identity fields plus authenticity — and the license decides whether the `authenticity` block comes back. Set `verifyStrict` if you want the stricter authenticity status. See [Scan options](#scan-options).

---

## Scan options

The public option surface is a **keep-list**. Send them under `options` (nested) or at the request root:

```json
{ "images": [ { "image": "<BASE64>", "page_idx": 0 } ], "options": {} }
```

**Empty `{}` — or no `options` at all — is the recommended full scan**: full KYC identity + authenticity, all visual fields, all languages, and image QA on `sharp` + `glare` + `cover`.

| Key               | Full name                  | What it does                                                                     | Default      |
| ----------------- | -------------------------- | -------------------------------------------------------------------------------- | ------------ |
| `lang`            | Languages to read          | Visual-zone OCR language filter, e.g. `["en","de-de"]`. Omit or `[]` = no filter. | all          |
| `checks`          | Image quality checks       | Any of `sharp`, `glare`, `cover`. `[]` sends no QA block (see note).                       | all three on |
| `checksStrict`    | Affect overall status      | A failed QA check fails the optical / overall status.                            | `false`      |
| `verifyStrict`    | Stricter security status   | Stricter authenticity overall status.                                            | `false`      |
| `photo.cropped`   | Already cropped            | The image is already edge-cropped, so skip document locating.                    | `false`      |
| `fine.mergeNames` | Merge names across sources | Prefer the longest name spelling when MRZ, barcode and OCR disagree.             | `true`       |
| `fine.qa.minDpi`  | Minimum DPI                | Image QA resolution floor.                                                       | `150`        |
| `fine.qa.maxTilt` | Maximum tilt angle         | Perspective angle threshold, in degrees.                                         | `10`         |
| `fine.qa.margin`  | Edge indent %              | Minimum gap between the document and the image edge, in percent.                 | `0`          |

**On `checks`:** the list picks which of the three gates the SDK asks the engine for; `bounds`, `perspective` and `resolution` always come back, driven by the `fine.qa` thresholds. An empty list sends **no** image-QA block at all, so the engine falls back to its own built-in quality checks — it is not an off switch for `imageQuality` in the result.

Example — English-only OCR, stricter status, pre-cropped image:

```json
{
  "lang": ["en"],
  "checks": ["sharp", "glare", "cover"],
  "checksStrict": true,
  "verifyStrict": true,
  "photo": { "cropped": true },
  "fine": { "mergeNames": true, "qa": { "minDpi": 150, "maxTilt": 10, "margin": 0 } }
}
```

Keys outside this list are **ignored**, so an old caller that sends `use`, `want`, `verify`, `reply`, `dates`, `ageMin` or a `response` flag block still scans — those keys simply do nothing. Legacy `isCropped` / `alreadyCropped` still map to `photo.cropped`. Full reference: SDK `docs/DOCUMENT_SDK_API_MANUAL.md` and [CAPABILITIES.md](CAPABILITIES.md).

---

## Try it

### Health

```bash
curl -s http://127.0.0.1:8082/api/v1/health
```

### Postman

Import [`postman/DocumentReader-API.postman_collection.json`](postman/DocumentReader-API.postman_collection.json).

Default base URL: `http://127.0.0.1:8082`

### Demo UI (Gradio) — local only

```bash
pip3 install -r requirements-demo.txt
./run_demo.sh
```

Or:

```bash
pip3 install -r requirements-demo.txt
DEMO_PORT=9082 API_BASE=http://127.0.0.1:8082 python3 demo
```

Open **[http://127.0.0.1:9082](http://127.0.0.1:9082)** in your browser. Sample images, if included, are in `assets/examples/samples/`. The page header shows your current license status (for example `Recognition + Liveness`), taken from `/api/v1/licenseStatus`.

Drop the front (and the back if the document has one) on the left, or pick a sample, then press **Recognize**. The result panel on the right has four tabs:

- **Fields** — document type, country, field cross-check, image quality, and OCR / MRZ / barcode fields
- **Liveness** — overall and per-page authenticity: photo origin, physical document, security patterns, barcode format (needs a Liveness-capable license)
- **Images** — portrait, signature, ghost portrait, barcodes, and cropped pages
- **Raw JSON** — the `requestOptions` that were sent plus the full `/api/v1/documents/process` response, so you can copy a working body straight into your own integration

#### Scan settings dialog

Everything in [Scan options](#scan-options) is editable from the **⚙︎ Scan settings** button, and a chip row under it shows the current selection without opening the dialog:

- **Visual zone** — *Languages* is a searchable multi-select listing every supported language by full name (type "german", pick **German (Germany)**), not a token string. Leave it empty for all languages. *Merge names across sources* maps to `fine.mergeNames`.
- **Image quality** — the `sharp` / `glare` / `cover` gates, *Affect the overall status* (`checksStrict`), and the three thresholds: DPI, angle in degrees, and document position indent in percent.
- **Other** — *Stricter security status* (`verifyStrict`) and *Already edge-cropped* (`photo.cropped`).

Press **Done** to apply. The exact options the demo sent are echoed under the verdict and in the **Raw JSON** tab.

---

## Setup on your own app

Two paths. You do **not** need the Gradio demo in production.

**HTTP** (any language) — start the API (see [Start the API](#start-the-api)), then call:

```bash
curl -s -X POST http://127.0.0.1:8082/api/v1/documents/recognize \
  -H 'Content-Type: application/json' \
  -d '{"images":[{"image":"<BASE64>"}]}'
curl -s -X POST http://127.0.0.1:8082/api/v1/documents/liveness \
  -H 'Content-Type: application/json' \
  -d '{"images":[{"image":"<BASE64>"}]}'
curl -s -X POST http://127.0.0.1:8082/api/v1/documents/process \
  -H 'Content-Type: application/json' \
  -d '{"images":[{"image":"<BASE64>"}],"options":{}}'
```

`"options": {}` runs the full default scan. To narrow it, send the keep-list keys from [Scan options](#scan-options):

```bash
curl -s -X POST http://127.0.0.1:8082/api/v1/documents/process \
  -H 'Content-Type: application/json' \
  -d '{"images":[{"image":"<BASE64>"}],"options":{"lang":["en"],"checks":["sharp","glare","cover"],"verifyStrict":true}}'
```

**Python in-process** — keep `lib/cpu/` beside [`sdk.py`](sdk.py) and call the SDK directly. See [About SDK](#about-sdk).

---

## About SDK

Use the Python bindings in [`sdk.py`](sdk.py). Return code `0` means success.

```python
import sdk

machine_code = sdk.get_machine_code()
print("machineCode:", machine_code)

ret = sdk.activate("license.txt")
ret = sdk.init_sdk()

result = sdk.document_recognition([{"image": base64_front}])
result = sdk.document_liveness([{"image": base64_front}])
result = sdk.document_process([{"image": base64_front}], rfid="", options={})

# Front + back, English OCR only, stricter authenticity status
result = sdk.document_process(
    [
        {"image": base64_front, "page_idx": 0},
        {"image": base64_back, "page_idx": 1},
    ],
    rfid="",
    options={"lang": ["en"], "verifyStrict": True},
)

result = sdk.general_process(base64_image, options={})
print(sdk.get_license_status())  # recognition / authenticity flags + label
```

Optional session APIs: `sdk.start_new_session()`, `sdk.start_new_page()`, `sdk.unload()`.

HTTP endpoints: `/api/v1/health`, `/api/v1/license/device-id`, `/api/v1/licenseStatus`, `/api/v1/backend`, `/api/v1/license/activate`, `/api/v1/documents/recognize`, `/api/v1/documents/liveness`, `/api/v1/documents/process`, `/api/v1/documents/general`.

<!-- faceonlive-footer:start -->
---

## More from FaceOnLive

| Product | Platforms |
| ------- | --------- |
| **Face Recognition + Liveness** | [Android](https://github.com/FaceOnLive/Face-Recognition-SDK-Android) · [iOS](https://github.com/FaceOnLive/Face-Recognition-SDK-iOS) · [Flutter](https://github.com/FaceOnLive/Face-Recognition-SDK-Flutter) · [Linux](https://github.com/FaceOnLive/Face-Recognition-SDK-Linux) · [Windows](https://github.com/FaceOnLive/Face-Recognition-SDK-Windows) · [.NET](https://github.com/FaceOnLive/Face-Recognition-SDK-Windows-DotNet) |
| **Face Liveness Detection (anti-spoofing)** | [Android](https://github.com/FaceOnLive/Face-Liveness-Detection-SDK-Android) · [iOS](https://github.com/FaceOnLive/Face-Liveness-Detection-SDK-iOS) · [Linux](https://github.com/FaceOnLive/Face-Liveness-Detection-SDK-Linux) |
| **ID Card, Passport & Driver License** | [Android](https://github.com/FaceOnLive/ID-Card-Passport-Recognition-SDK-Android) · [iOS](https://github.com/FaceOnLive/ID-Card-Passport-Recognition-SDK-iOS) · [Flutter](https://github.com/FaceOnLive/ID-Card-Passport-Recognition-SDK-Flutter) · [Linux](https://github.com/FaceOnLive/ID-Card-Passport-Recognition-SDK-Linux) · [Windows](https://github.com/FaceOnLive/ID-Card-Passport-Recognition-SDK-Windows) |
| **ID Document Liveness** | [Linux](https://github.com/FaceOnLive/ID-Document-Liveness-Detection-SDK-Linux) |
| **DeepFake Detection** | [Linux](https://github.com/FaceOnLive/DeepFake-Detection-SDK-Linux) |
| **AI agents & MCP** | [IDV-Agent](https://github.com/FaceOnLive/IDV-Agent) · [solutions.faceonlive.si](https://solutions.faceonlive.si/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux) |

**Website** [faceonlive.com](https://faceonlive.com/?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux) · **Docs** [solutions.faceonlive.si/docs](https://solutions.faceonlive.si/docs?utm_source=github&utm_medium=readme&utm_campaign=ID-Card-Passport-Recognition-SDK-Linux) · **Demos** [Hugging Face](https://huggingface.co/FaceOnLive) · **Contact** [contact@faceonlive.com](mailto:contact@faceonlive.com) · [LinkedIn](https://www.linkedin.com/company/faceonlive-sdk/) · [X](https://x.com/face_on_live)
<!-- faceonlive-footer:end -->
