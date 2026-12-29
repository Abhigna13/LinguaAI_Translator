
import os
import torch
from functools import lru_cache
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Hugging Face model repository
MODEL_ID = "facebook/nllb-200-distilled-600M"

# Local model directory (used when available)
MODEL_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "models",
    "nllb-200-distilled-600M"
)

# Supported languages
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

    # Use local model if available; otherwise download from Hugging Face
    model_source = (
        MODEL_PATH if os.path.isdir(MODEL_PATH)
        else MODEL_ID
    )

    tokenizer = AutoTokenizer.from_pretrained(model_source)

    model = AutoModelForSeq2SeqLM.from_pretrained(
        model_source
    )

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    model.to(device)
    model.eval()

    return tokenizer, model, device


def translate_text(text, source, target):

    if not text or not text.strip():
        return ""

    if source not in LANGUAGE_CODES:
        raise ValueError(f"Unsupported source language: {source}")

    if target not in LANGUAGE_CODES:
        raise ValueError(f"Unsupported target language: {target}")

    if source == target:
        return text

    tokenizer, model, device = load_model()

    tokenizer.src_lang = LANGUAGE_CODES[source]

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=512
    ).to(device)

    target_language_id = tokenizer.convert_tokens_to_ids(
        LANGUAGE_CODES[target]
    )

    with torch.no_grad():
        translated_tokens = model.generate(
            **inputs,
            forced_bos_token_id=target_language_id,
            max_new_tokens=256,
            num_beams=4
        )

    translated_text = tokenizer.batch_decode(
        translated_tokens,
        skip_special_tokens=True
    )[0]

    return translated_text
