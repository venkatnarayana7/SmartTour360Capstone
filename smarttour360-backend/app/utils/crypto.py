"""
Crypto Utils — Pseudonymization, Hashing, K-Anonymity.
GDPR Article 25: Privacy by Default. No PII stored in plaintext anywhere.
"""
import hmac
import hashlib
import json
import os
from collections import Counter
from app.config import settings


def pseudonymize(user_id: str) -> str:
    """
    HMAC-SHA256 one-way pseudonymization.
    Cannot be reversed without PSEUDONYM_SECRET_KEY.
    Returns first 32 hex chars (128 bits).
    """
    key = settings.PSEUDONYM_SECRET_KEY.encode()
    return hmac.new(
        key=key,
        msg=user_id.encode("utf-8"),
        digestmod=hashlib.sha256,
    ).hexdigest()[:32]


def sha256_dict(data: dict) -> str:
    """Produce a deterministic SHA-256 hex hash of a dict."""
    canonical = json.dumps(data, sort_keys=True).encode()
    return hashlib.sha256(canonical).hexdigest()


def anonymize_aggregate(records: list[dict], k: int = 5) -> list[dict]:
    """
    K-anonymity: suppress groups with fewer than k members.
    Used for aggregated reporting — ensures no group is individually identifiable.
    """
    counts = Counter(r.get("region_code", "XX") for r in records)
    return [r for r in records if counts[r.get("region_code", "XX")] >= k]
