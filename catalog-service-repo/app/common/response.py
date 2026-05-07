from typing import Any, Optional


def ok(data: Any) -> dict:
    return {"status": "success", "data": data, "error": None}


def err(message: str, data: Optional[Any] = None) -> dict:
    return {"status": "error", "data": data, "error": message}
