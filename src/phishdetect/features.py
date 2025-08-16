
import re
import tldextract
from urllib.parse import urlparse
from typing import Dict, Any, List

def clean_text(text: str) -> str:
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", " ", text)  # strip HTML
    text = re.sub(r"\s+", " ", text).strip()
    return text.lower()

def extract_url_features(url: str) -> Dict[str, Any]:
    if not url or not isinstance(url, str):
        return {
            "url_len": 0,
            "url_num_digits": 0,
            "url_num_special": 0,
            "url_has_ip": 0,
            "url_num_subdomains": 0,
            "url_tld_len": 0,
        }
    u = url.strip()
    parsed = urlparse(u if re.match(r"^https?://", u) else "http://" + u)
    host = parsed.netloc
    # IP address in URL?
    has_ip = 1 if re.match(r"^(\d{1,3}\.){3}\d{1,3}$", host) else 0
    ext = tldextract.extract(host)
    num_subdomains = len([s for s in ext.subdomain.split('.') if s]) if ext.subdomain else 0
    tld_len = len(ext.suffix or "")
    return {
        "url_len": len(u),
        "url_num_digits": sum(c.isdigit() for c in u),
        "url_num_special": len(re.findall(r"[^\w]", u)),
        "url_has_ip": has_ip,
        "url_num_subdomains": num_subdomains,
        "url_tld_len": tld_len,
    }

SUSPICIOUS_TOKENS = [
    "verify","reset","bank","account","update","confirm",
    "suspend","urgent","immediately","login","password","click",
    "reward","prize","win","secure","alert","unusual"
]

def lexical_flags(text: str) -> Dict[str, int]:
    """Count presence of suspicious tokens."""
    text = clean_text(text)
    feats = {}
    for tok in SUSPICIOUS_TOKENS:
        feats[f"tok_{tok}"] = 1 if tok in text else 0
    feats["num_exclam"] = text.count("!")
    feats["num_urls_like"] = len(re.findall(r"https?://\S+|www\.\S+", text))
    return feats

def header_mismatch(from_email: str, reply_to: str) -> int:
    if not from_email or not reply_to:
        return 0
    def domain(e: str) -> str:
        m = re.search(r"@([^>\s]+)", e)
        return m.group(1).lower() if m else ""
    return 1 if domain(from_email) and domain(reply_to) and domain(from_email) != domain(reply_to) else 0

def aggregate_features(subject: str, body: str, from_email: str, reply_to: str, urls: List[str]) -> Dict[str, Any]:
    subject = subject or ""
    body = body or ""
    all_text = f"{subject} {body}"
    feats = {}
    feats.update(lexical_flags(all_text))
    url_feats_list = [extract_url_features(u) for u in (urls or []) if u]
    if url_feats_list:
        for k in url_feats_list[0].keys():
            feats[k] = max(f[k] for f in url_feats_list)
    else:
        feats.update(extract_url_features(""))
    feats["header_mismatch"] = header_mismatch(from_email or "", reply_to or "")
    feats["subject_len"] = len(subject)
    feats["body_len"] = len(body)
    return feats
