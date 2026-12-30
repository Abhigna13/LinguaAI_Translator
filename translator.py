
import os
from functools import lru_cache
from html import unescape

import requests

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

LANG_CODES = {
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

    # Render: MyMemory online translation
    if os.getenv("RENDER", "").lower() == "true" or os.getenv("RENDER_SERVICE_ID"):

        chunks = []
        current = ""

        for char in text:
            if len((current + char).encode("utf-8")) > 450:
                if current:
                    chunks.append(current)
                current = char
            else:
                current += char

        if current:
            chunks.append(current)

        translated_chunks = []

        for chunk in chunks:
            response = requests.get(
                "https://api.mymemory.translated.net/get",
                params={
                    "q": chunk,
                    "langpair": f"{LANG_CODES[source]}|{LANG_CODES[target]}",
                    "de": os.getenv("MYMEMORY_EMAIL", "")
                },
                timeout=20
            )

            if response.status_code == 429:
                raise RuntimeError(
                    "Translation limit reached. Please try again later."
                )

            response.raise_for_status()
            data = response.json()

            if data.get("responseStatus") != 200:
                raise RuntimeError(
                    data.get("responseDetails", "Translation service unavailable")
                )

            translated = data.get("responseData", {}).get("translatedText")

            if not translated:
                raise RuntimeError("Translation result was empty.")

            translated_chunks.append(unescape(translated))

        return " ".join(translated_chunks)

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
