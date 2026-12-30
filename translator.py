
import os
import json
import urllib.request
import urllib.parse
import urllib.error
import html
from functools import lru_cache

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "models",
    "nllb-200-distilled-600M"
)

LANGUAGE_CODES = {
    "English": "eng_Latn",
    "Hindi": "hin_Deva",
    "Telugu": "tel_Telu",
    "Tamil": "tam_Taml",
    "French": "fra_Latn",
    "German": "deu_Latn",
    "Spanish": "spa_Latn"
}

MYMEMORY_CODES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}


@lru_cache(maxsize=1)
def load_model():
    import torch
    from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

    if not os.path.isdir(MODEL_PATH):
        raise RuntimeError(f"NLLB model not found: {MODEL_PATH}")

    tokenizer = AutoTokenizer.from_pretrained(
        MODEL_PATH, local_files_only=True
    )
    model = AutoModelForSeq2SeqLM.from_pretrained(
        MODEL_PATH, local_files_only=True
    )
    model.eval()
    return tokenizer, model


def translate_text(text, source, target):
    if not text or not text.strip():
        return ""

    if source not in LANGUAGE_CODES or target not in LANGUAGE_CODES:
        raise ValueError("Unsupported language selected.")

    if source == target:
        return text

    # Render: use MyMemory directly, without tokens or Cloudflare
    if os.getenv("RENDER", "").lower() == "true" or os.getenv("RENDER_SERVICE_ID"):

        params = {
            "q": text,
            "langpair": (
                f"{MYMEMORY_CODES[source]}|{MYMEMORY_CODES[target]}"
            )
        }

        email = os.getenv("MYMEMORY_EMAIL")
        if email:
            params["de"] = email

        url = (
            "https://api.mymemory.translated.net/get?"
            + urllib.parse.urlencode(params)
        )

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "LinguaAI-Translator/1.0"}
        )

        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                data = json.loads(response.read().decode("utf-8"))

            if data.get("responseStatus") != 200:
                raise RuntimeError(
                    f"MyMemory API error: {data.get('responseDetails')}"
                )

            translated = data.get("responseData", {}).get("translatedText")

            if not translated:
                raise RuntimeError("MyMemory returned an empty translation.")

            return html.unescape(translated)

        except Exception as exc:
            raise RuntimeError(
                f"MyMemory translation failed: {exc}"
            ) from exc

    # Local: original NLLB model
    import torch

    tokenizer, model = load_model()
    tokenizer.src_lang = LANGUAGE_CODES[source]

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    with torch.inference_mode():
        output = model.generate(
            **inputs,
            forced_bos_token_id=tokenizer.convert_tokens_to_ids(
                LANGUAGE_CODES[target]
            ),
            max_length=512
        )

    result = tokenizer.batch_decode(
        output, skip_special_tokens=True
    )[0]

    corrections = {
        "ఎలా మీరు?": "మీరు ఎలా ఉన్నారు?"
    }

    return corrections.get(result.strip(), result)
