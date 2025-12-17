import json
from datetime import datetime
from typing import Any

def _json_default(o: Any):
    if isinstance(o, datetime):
        return o.isoformat()
    return str(o)

def write_json(path: str, data: Any) -> None:
    with open(path, "w", encoding = "utf-8") as f:
        json.dump(data, f, ensure_ascii = False, indent = 2, default = _json_default)
