import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

from functools import lru_cache


MODEL_NAME = "cross-encoder/nli-deberta-v3-base"


# Load model only once
@lru_cache(maxsize=1)
def load_nli_model():

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME
    )

    model.eval()

    device = torch.device(
        "cuda" if torch.cuda.is_available() else "cpu"
    )

    model.to(device)

    return tokenizer, model, device


def normalize_label(label):

    label = label.lower()

    if "entailment" in label:
        return "ENTAILMENT"

    elif "contradiction" in label:
        return "CONTRADICTION"

    elif "neutral" in label:
        return "NEUTRAL"

    return None


def analyze_evidence(claim, evidence):

    tokenizer, model, device = load_nli_model()

    results = []

    for item in evidence:

        content = item.get("content", "")

        if not content.strip():
            continue

        inputs = tokenizer(
            claim,
            content,
            return_tensors="pt",
            truncation=True,
            max_length=512
        )

        inputs = {
            key: value.to(device)
            for key, value in inputs.items()
        }

        with torch.no_grad():

            outputs = model(**inputs)

            probabilities = torch.softmax(
                outputs.logits,
                dim=-1
            )[0]

        id2label = model.config.id2label

        # Read model labels
        labels = {}

        for index, score in enumerate(probabilities):

            raw_label = id2label.get(
                index,
                id2label.get(str(index), "")
            )

            normalized = normalize_label(raw_label)

            labels[index] = normalized

        # Fallback mapping for this model
        if all(label is None for label in labels.values()):

            labels = {
                0: "CONTRADICTION",
                1: "ENTAILMENT",
                2: "NEUTRAL"
            }

        best_index = int(
            torch.argmax(probabilities).item()
        )

        best_label = labels.get(best_index)

        if best_label is None:
            raise ValueError(
                f"Unrecognized NLI label: "
                f"{id2label.get(best_index)}"
            )

        results.append({

            "title": item.get("title", ""),

            "url": item.get("url", ""),

            "nli_verdict": best_label,

            "nli_score": round(
                float(probabilities[best_index].item()),
                4
            )

        })

    return results