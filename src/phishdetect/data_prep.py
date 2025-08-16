
import csv
from typing import List, Dict
from .features import aggregate_features

def read_csv(path: str) -> List[Dict]:
    rows = []
    with open(path, newline='', encoding='utf-8') as f:
        r = csv.DictReader(f)
        for row in r:
            rows.append(row)
    return rows

def to_dataset(rows: List[Dict]):
    X, y = [], []
    for r in rows:
        urls = []
        if r.get("urls"):
            urls = [u.strip() for u in r["urls"].split() if u.strip()]
        feats = aggregate_features(
            subject=r.get("subject",""),
            body=r.get("body",""),
            from_email=r.get("from_email",""),
            reply_to=r.get("reply_to",""),
            urls=urls
        )
        X.append(feats)
        y.append(1 if (r.get("label","").strip().lower() == "phishing") else 0)
    return X, y
