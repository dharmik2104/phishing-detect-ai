from typing import List, Dict, Any
from .features import aggregate_features
from .models import load_model
from pathlib import Path

DEFAULT_MODEL = Path(__file__).resolve().parents[2] / "artifacts" / "phish_rf.joblib"


def predict(
    subject: str,
    body: str,
    from_email: str = "",
    reply_to: str = "",
    urls: List[str] = None,
    model_path: str = None,
) -> Dict[str, Any]:
    model = load_model(str(model_path or DEFAULT_MODEL))
    feats = aggregate_features(subject, body, from_email, reply_to, urls or [])
    proba = model.predict_proba([feats])[0][1]
    label = int(proba >= 0.5)
    return {"label": label, "probability": float(proba), "features": feats}


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Phishing detection inference")
    parser.add_argument("text", help="Email body or URL to test")
    args = parser.parse_args()

    result = predict(
        subject="",
        body=args.text,
        urls=[args.text] if args.text.startswith("http") else [],
    )
    print(result)
