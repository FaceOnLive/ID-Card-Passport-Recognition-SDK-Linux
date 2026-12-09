Import `DocumentReader-API.postman_collection.json`.

baseUrl: `http://127.0.0.1:8082`

Flow: Health → Version (`/api/v1/backend`) → Machine code → License status → Activate () → Document process.

Set the collection variables `imageB64` (front) and `image2B64` (back) to base64 image data.

### Scan options

`"options": {}` — or no `options` at all — is the full default scan: identity fields **and** authenticity, all visual fields, all languages, image QA on `sharp` + `glare` + `cover`. Authenticity needs no request flag; it runs whenever the license includes Liveness.

Use **Document process (tuned options)** to change one setting at a time. It carries every public option with its default value:

| Key                                                     | Default            |
| ------------------------------------------------------- | ------------------ |
| `lang`                                                  | all languages      |
| `checks` (`sharp` / `glare` / `cover`)                  | all three on       |
| `checksStrict`                                          | `false`            |
| `verifyStrict`                                          | `false`            |
| `photo.cropped`                                         | `false`            |
| `fine.mergeNames`                                       | `true`             |
| `fine.qa.minDpi` / `fine.qa.maxTilt` / `fine.qa.margin` | `150` / `10` / `0` |

Delete a key to fall back to its default. Keys outside this list — including the old `response` block (`OCR` / `MRZ` / `Barcode` / `ImageQuality` / `Authenticity`) — are ignored.

**On `checks`:** the list picks which of the three gates the SDK asks the engine for. `bounds`, `perspective` and `resolution` always come back, driven by the `fine.qa` thresholds. An empty list sends no image-QA block at all, so the engine falls back to its own built-in quality checks — it is not an off switch for `imageQuality` in the result.
