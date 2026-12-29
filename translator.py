
import os
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Use Argos-compatible chunk setting if Argos is used elsewhere
os.environ.setdefault("ARGOS_CHUNK_TYPE", "MINISBD")

MODEL_PATH = "models/nllb-200-distilled-600M"

LANGUAGE_CODES = {
    "English": "eng_Latn",
    "Hindi": "hin_Deva",
    "Telugu": "tel_Telu",
    "Tamil": "tam_Taml",
    "French": "fra_Latn",
    "German": "deu_Latn",
    "Spanish": "spa_Latn"
}

# Load the model once when the module is imported
tokenizer = AutoTokenizer.from_pretrained(
    MODEL_PATH,
    local_files_only=True
)

model = AutoModelForSeq2SeqLM.from_pretrained(
    MODEL_PATH,
    local_files_only=True
)

model.eval()


def translate_text(text, source, target):
    try:
        if not text or not text.strip():
            return "Please enter text to translate."

        if source not in LANGUAGE_CODES or target not in LANGUAGE_CODES:
            return "Unsupported language selected."

        if source == target:
            return text

        tokenizer.src_lang = LANGUAGE_CODES[source]

        inputs = tokenizer(
            text.strip(),
            return_tensors="pt",
            truncation=True,
            max_length=512
        )

        target_language_id = tokenizer.convert_tokens_to_ids(
            LANGUAGE_CODES[target]
        )

        with torch.inference_mode():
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

    except Exception as e:
        return f"Translation failed: {e}"
