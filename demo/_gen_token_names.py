#!/usr/bin/env python3
"""Regenerate ``token_names.py`` for the demo's language / field / barcode pickers.

Reads the same SDK maps the API manual is built from
(``build_libraries/src/vendor_map.cpp`` + ``_gen_field_reverse.inc``) and the
human-readable name tables, then writes a static ``token_names.py`` the Gradio
demo imports. Run from this ``demo/`` folder after the SDK token maps change:

    python _gen_token_names.py

The committed ``token_names.py`` is the runtime artifact; this generator only
needs the sibling SDK repo checked out and is never imported by the app.
"""
from __future__ import annotations

import re
from pathlib import Path

DEMO = Path(__file__).resolve().parent
# repositories/APPs/<app>/demo -> repositories/SDKs/<...-Windows-SDK>/build_libraries/src
SDK_SRC = (DEMO / ".." / ".." / ".."
           / "SDKs" / "ID-Document-Recognition-LivenessDetection-Windows-SDK"
           / "build_libraries" / "src").resolve()

pair_re = re.compile(r'\{\s*"([^"]+)"\s*,\s*(\d+)\s*\}')
inc = (SDK_SRC / "_gen_field_reverse.inc").read_text(encoding="utf-8")
fields = pair_re.findall(inc)
vm = (SDK_SRC / "vendor_map.cpp").read_text(encoding="utf-8")
lang_body = vm.split("langMap()", 1)[1].split("fieldMap()", 1)[0]
bar_body = vm.split("barcodeMap()", 1)[1].split("}  // namespace", 1)[0]
langs = pair_re.findall(lang_body)
bars = pair_re.findall(bar_body)
if not langs or not fields or not bars:
    raise SystemExit(f"parse failed: langs={len(langs)} fields={len(fields)} bars={len(bars)}")

# --- human-readable names (kept in sync with docs/_gen_manual.py) ---------
LANG_NAMES = {
    "aa": "Afar", "af": "Afrikaans", "am": "Amharic", "ar": "Arabic",
    "ar-sa": "Arabic (Saudi Arabia)", "ar-iq": "Arabic (Iraq)", "ar-eg": "Arabic (Egypt)",
    "ar-ly": "Arabic (Libya)", "ar-dz": "Arabic (Algeria)", "ar-ma": "Arabic (Morocco)",
    "ar-tn": "Arabic (Tunisia)", "ar-om": "Arabic (Oman)", "ar-ye": "Arabic (Yemen)",
    "ar-sy": "Arabic (Syria)", "ar-jo": "Arabic (Jordan)", "ar-lb": "Arabic (Lebanon)",
    "ar-kw": "Arabic (Kuwait)", "ar-ae": "Arabic (U.A.E.)", "ar-bh": "Arabic (Bahrain)",
    "ar-qa": "Arabic (Qatar)", "as": "Assamese", "az": "Azerbaijani",
    "az-latn": "Azerbaijani (Latin)", "az-cyrl": "Azerbaijani (Cyrillic)",
    "be": "Belarusian", "bg": "Bulgarian", "bn": "Bengali", "bo": "Tibetan", "br": "Breton",
    "bs": "Bosnian", "bs-latn": "Bosnian (Latin)", "bs-cyrl": "Bosnian (Cyrillic)",
    "ca": "Catalan", "cs": "Czech", "cy": "Welsh", "da": "Danish", "de": "German",
    "de-de": "German (Germany)", "de-ch": "German (Switzerland)", "de-at": "German (Austria)",
    "de-lu": "German (Luxembourg)", "de-li": "German (Liechtenstein)", "dv": "Divehi",
    "el": "Greek", "en": "English", "en-us": "English (United States)",
    "en-gb": "English (United Kingdom)", "en-au": "English (Australia)",
    "en-ca": "English (Canada)", "en-nz": "English (New Zealand)", "en-ie": "English (Ireland)",
    "en-za": "English (South Africa)", "en-jm": "English (Jamaica)", "en-tt": "English (Trinidad)",
    "en-zw": "English (Zimbabwe)", "en-ph": "English (Philippines)", "en-in": "English (India)",
    "en-my": "English (Malaysia)", "en-sg": "English (Singapore)", "es": "Spanish",
    "es-es": "Spanish (Spain)", "es-mx": "Spanish (Mexico)", "es-gt": "Spanish (Guatemala)",
    "es-cr": "Spanish (Costa Rica)", "es-pa": "Spanish (Panama)",
    "es-do": "Spanish (Dominican Republic)", "es-ve": "Spanish (Venezuela)",
    "es-co": "Spanish (Colombia)", "es-pe": "Spanish (Peru)", "es-ar": "Spanish (Argentina)",
    "es-ec": "Spanish (Ecuador)", "es-cl": "Spanish (Chile)", "es-uy": "Spanish (Uruguay)",
    "es-py": "Spanish (Paraguay)", "es-bo": "Spanish (Bolivia)", "es-sv": "Spanish (El Salvador)",
    "es-hn": "Spanish (Honduras)", "es-ni": "Spanish (Nicaragua)", "es-pr": "Spanish (Puerto Rico)",
    "es-us": "Spanish (United States)", "et": "Estonian", "eu": "Basque", "fa": "Persian",
    "fi": "Finnish", "fo": "Faroese", "fr": "French", "fr-fr": "French (France)",
    "fr-be": "French (Belgium)", "fr-ca": "French (Canada)", "fr-ch": "French (Switzerland)",
    "fr-lu": "French (Luxembourg)", "fr-mc": "French (Monaco)", "fy": "Frisian", "ga": "Irish",
    "gd": "Scottish Gaelic", "gl": "Galician", "gn": "Guarani", "gu": "Gujarati", "ha": "Hausa",
    "he": "Hebrew", "hi": "Hindi", "hr": "Croatian", "hu": "Hungarian", "hy": "Armenian",
    "id": "Indonesian", "ig": "Igbo", "ii": "Yi", "is": "Icelandic", "it": "Italian",
    "it-it": "Italian (Italy)", "it-ch": "Italian (Switzerland)", "iu": "Inuktitut",
    "ja": "Japanese", "ja-jp": "Japanese (Japan)", "ka": "Georgian", "kk": "Kazakh",
    "kl": "Greenlandic", "km": "Khmer", "kn": "Kannada", "ko": "Korean",
    "ko-kr": "Korean (Korea)", "kok": "Konkani", "ky": "Kyrgyz", "lb": "Luxembourgish",
    "lo": "Lao", "lt": "Lithuanian", "lv": "Latvian", "mi": "Maori", "mk": "Macedonian",
    "ml": "Malayalam", "mn": "Mongolian", "mni": "Manipuri", "mr": "Marathi", "ms": "Malay",
    "ms-my": "Malay (Malaysia)", "ms-bn": "Malay (Brunei)", "mt": "Maltese", "my": "Burmese",
    "nb": "Norwegian Bokmal", "ne": "Nepali", "nl": "Dutch", "nl-nl": "Dutch (Netherlands)",
    "nl-be": "Dutch (Belgium)", "nn": "Norwegian Nynorsk", "no": "Norwegian",
    "nso": "Northern Sotho", "oc": "Occitan", "or": "Odia", "pa": "Punjabi", "pl": "Polish",
    "pl-pl": "Polish (Poland)", "ps": "Pashto", "pt": "Portuguese",
    "pt-br": "Portuguese (Brazil)", "pt-pt": "Portuguese (Portugal)", "qu": "Quechua",
    "ro": "Romanian", "ro-ro": "Romanian (Romania)", "ru": "Russian",
    "ru-ru": "Russian (Russia)", "rw": "Kinyarwanda", "sa": "Sanskrit", "sah": "Yakut",
    "sd": "Sindhi", "se": "Northern Sami", "si": "Sinhala", "sk": "Slovak", "sl": "Slovenian",
    "sma": "Southern Sami", "smj": "Lule Sami", "smn": "Inari Sami", "sms": "Skolt Sami",
    "sq": "Albanian", "sr": "Serbian", "sr-latn": "Serbian (Latin)",
    "sr-cyrl": "Serbian (Cyrillic)", "sv": "Swedish", "sv-se": "Swedish (Sweden)",
    "sv-fi": "Swedish (Finland)", "sw": "Swahili", "syr": "Syriac", "ta": "Tamil",
    "te": "Telugu", "tg": "Tajik", "th": "Thai", "ti": "Tigrinya", "tk": "Turkmen",
    "tn": "Tswana", "tr": "Turkish", "tr-tr": "Turkish (Turkey)", "tt": "Tatar",
    "ug": "Uyghur", "uk": "Ukrainian", "uk-ua": "Ukrainian (Ukraine)", "ur": "Urdu",
    "uz": "Uzbek", "uz-latn": "Uzbek (Latin)", "uz-cyrl": "Uzbek (Cyrillic)",
    "vi": "Vietnamese", "vi-vn": "Vietnamese (Vietnam)", "wen": "Sorbian", "wo": "Wolof",
    "xh": "Xhosa", "yi": "Yiddish", "yo": "Yoruba", "zh": "Chinese (Simplified)",
    "zh-cn": "Chinese (China)", "zh-hans": "Chinese (Simplified)",
    "zh-sg": "Chinese (Singapore)", "zh-tw": "Chinese (Traditional, Taiwan)",
    "zh-hant": "Chinese (Traditional)", "zh-hk": "Chinese (Hong Kong)",
    "zh-mo": "Chinese (Macao)", "zu": "Zulu",
    "latin": "Latin script (alias)", "cyrillic": "Cyrillic script (alias)",
}

BAR_NAMES = {
    "unknown": "Unknown / unspecified", "code128": "Code 128", "code39": "Code 39",
    "ewc": "EAN/UPC composite (EWC)", "ean8": "EAN-8", "stl25": "Industrial 2 of 5",
    "itf": "Interleaved 2 of 5", "pdf417": "PDF417", "qr": "QR Code",
    "qrcode": "QR Code (alias)", "aztec": "Aztec", "datamatrix": "Data Matrix",
    "dm": "Data Matrix (alias)", "code93": "Code 93", "upca": "UPC-A",
    "codabar": "Codabar", "pharma": "Pharmacode", "pzn": "PZN (Germany)",
}

FIELD_OVERRIDE = {
    "documentClassCode": "Document class code",
    "issuingStateCode": "Issuing state / country code",
    "documentNumber": "Document number", "dateOfExpiry": "Date of expiry",
    "dateOfIssue": "Date of issue", "dateOfBirth": "Date of birth",
    "placeOfBirth": "Place of birth", "personalNumber": "Personal number",
    "surname": "Surname / family name", "givenNames": "Given names / first names",
    "mothersName": "Mother's name", "nationality": "Nationality", "sex": "Sex / gender",
    "height": "Height", "weight": "Weight", "eyesColor": "Eye color",
    "hairColor": "Hair color", "address": "Address", "authority": "Issuing authority",
    "surnameAndGivenNames": "Surname and given names", "nationalityCode": "Nationality code",
    "passportNumber": "Passport number", "mrzType": "MRZ type", "mrzStrings": "MRZ lines (raw)",
    "documentClassName": "Document class name", "issuingStateName": "Issuing state / country name",
    "optionalData": "Optional data", "visaId": "Visa ID", "dlClass": "Driver license class",
}


def camel_to_title(s: str) -> str:
    out: list[str] = []
    for i, c in enumerate(s):
        if c.isupper() and i and (not s[i - 1].isupper() or (i + 1 < len(s) and s[i + 1].islower())):
            out.append(" ")
        out.append(c)
    t = "".join(out)
    t = t.replace("Mrz", "MRZ").replace("mrz", "MRZ").replace("Rfid", "RFID").replace("Ocr", "OCR")
    t = t.replace("Dl ", "DL ").replace("Ipi", "IPI").replace("Can", "CAN")
    return (t[:1].upper() + t[1:]) if t else t


def field_name(tok: str) -> str:
    return FIELD_OVERRIDE.get(tok, camel_to_title(tok))


def _choices(pairs, namer):
    """[(label, token)] sorted by label; token appended when a name repeats."""
    seen: dict[str, int] = {}
    out: list[tuple[str, str]] = []
    for tok, _id in sorted(set((t, i) for t, i in pairs), key=lambda p: p[0]):
        name = namer(tok)
        seen[name] = seen.get(name, 0) + 1
    counts = seen
    for tok, _id in sorted(set((t, i) for t, i in pairs), key=lambda p: p[0]):
        name = namer(tok)
        label = f"{name} ({tok})" if counts.get(name, 0) > 1 else name
        out.append((label, tok))
    out.sort(key=lambda p: p[0].lower())
    return out


languages = _choices(langs, lambda t: LANG_NAMES.get(t, t))
visual_fields = _choices(fields, field_name)
barcode_kinds = _choices(bars, lambda t: BAR_NAMES.get(t, t))


def _emit(name, rows):
    body = ",\n".join(f"    ({label!r}, {tok!r})" for label, tok in rows)
    return f"{name} = [\n{body},\n]\n"


header = (
    '"""Full-name token lists for the demo pickers (languages, visual fields,\n'
    "barcode kinds). GENERATED by ``_gen_token_names.py`` from the SDK token maps\n"
    "— do not edit by hand. Each entry is ``(full name, token)`` for a\n"
    "``gr.Dropdown(multiselect=True, choices=...)``; the token is what the API\n"
    'receives in ``lang`` / ``want`` / ``fine.barcodeKinds``."""\n\n'
)
out_text = (
    header
    + _emit("LANGUAGES", languages) + "\n"
    + _emit("VISUAL_FIELDS", visual_fields) + "\n"
    + _emit("BARCODE_KINDS", barcode_kinds)
)
(DEMO / "token_names.py").write_text(out_text, encoding="utf-8")
print(f"wrote token_names.py: languages={len(languages)} fields={len(visual_fields)} barcodes={len(barcode_kinds)}")
