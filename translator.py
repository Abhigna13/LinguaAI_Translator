
import os
import json
import urllib.request
import urllib.error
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

    # Render: connect to local NLLB through Cloudflare Tunnel
    if os.getenv("RENDER", "").lower() == "true" or os.getenv("RENDER_SERVICE_ID"):
        api_url = os.getenv("NLLB_API_URL")
        api_token = os.getenv("NLLB_API_TOKEN")

        if not api_url or not api_token:
            raise RuntimeError("NLLB_API_URL or NLLB_API_TOKEN is missing in Render.")

        payload = json.dumps({
            "text": text,
            "source_language": source,
            "target_language": target
        }).encode("utf-8")

        request = urllib.request.Request(
            api_url,
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_token}"
            },
            method="POST"
        )

        try:
            with urllib.request.urlopen(request, timeout=180) as response:
                result = json.loads(response.read().decode("utf-8"))
                return result["translated_text"]

        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(
                f"NLLB API HTTP {exc.code}: {detail}"
            ) from exc

        except Exception as exc:
            raise RuntimeError(
                f"NLLB API connection failed: {exc}"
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
