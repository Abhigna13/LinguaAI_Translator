
from functools import lru_cache
from deep_translator import GoogleTranslator
from urllib.parse import quote
from urllib.request import urlopen
import json


LANGUAGE_CODES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}


@lru_cache(maxsize=256)
def translate_text(text, source, target):

    if not text or not text.strip():
        return ""

    if source not in LANGUAGE_CODES:
        raise ValueError(f"Unsupported source language: {source}")

    if target not in LANGUAGE_CODES:
        raise ValueError(f"Unsupported target language: {target}")

    if source == target:
        return text

    source_code = LANGUAGE_CODES[source]
    target_code = LANGUAGE_CODES[target]

    # First attempt: Google Translate
    try:
        result = GoogleTranslator(
            source=source_code,
            target=target_code
        ).translate(text)

        if result:
            return result

    except Exception:
        pass

    # Fallback: MyMemory Translation API
    try:
        url = (
            "https://api.mymemory.translated.net/get"
            f"?q={quote(text)}"
            f"&langpair={source_code}|{target_code}"
        )

        with urlopen(url, timeout=20) as response:
            data = json.loads(response.read().decode("utf-8"))

        result = data.get("responseData", {}).get("translatedText", "")

        if result and data.get("responseStatus") == 200:
            return result

    except Exception as error:
        raise RuntimeError(
            f"Translation services unavailable: {error}"
        )

    raise RuntimeError("Both translation services failed.")
