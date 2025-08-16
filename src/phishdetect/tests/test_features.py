
from phishdetect.features import aggregate_features

def test_features_basic():
    feats = aggregate_features("Hello", "Reset your password!", "a@b.com", "", ["http://example.com"])
    assert "tok_reset" in feats
    assert "url_len" in feats
