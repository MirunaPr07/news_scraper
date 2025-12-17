from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Optional
import unicodedata

def strip_diacritice(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn")

def normalize(s: str) -> str:
    s = (s or "").lower()
    s = strip_diacritice(s)
    return " ".join(s.split())

def exact_occurrences(sursa: str, caut: str) -> int:
    s = normalize(sursa)
    c = normalize(caut)
    if not c:
        return 0
    return s.count(c)

def is_within_days(published: Optional[datetime], since_days: Optional[int]) -> bool:
    if since_days is None or since_days <= 0:
        return True
    if published is None:
        # daca nu am data, o las
        return True
    now = datetime.now(timezone.utc)
    limit = now - timedelta(days = since_days)
    pub = published if published.tzinfo else published.replace(tzinfo = timezone.utc) # ma asigur ca are timezone
    return pub >= limit
