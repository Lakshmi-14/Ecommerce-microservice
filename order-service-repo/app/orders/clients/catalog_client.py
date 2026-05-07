import os
from typing import Any, Dict, Optional

import httpx

DEFAULT_CATALOG = "http://127.0.0.1:8001"


class CatalogClient:
    def __init__(self, base_url: Optional[str] = None):
        self.base_url = (base_url or os.getenv("CATALOG_SERVICE_URL", DEFAULT_CATALOG)).rstrip("/")

    def reserve(self, product_id: int, quantity: int) -> Dict[str, Any]:
        url = f"{self.base_url}/api/v1/products/{product_id}/reserve"
        try:
            with httpx.Client(timeout=10.0) as client:
                r = client.post(url, json={"quantity": quantity})
        except httpx.RequestError as e:
            raise ValueError("catalog_unreachable") from e
        body = r.json()
        if body.get("status") != "success":
            err = body.get("error") or "catalog_error"
            if err == "product_not_found":
                raise ValueError("product_not_found")
            if err == "insufficient_stock":
                raise ValueError("insufficient_stock")
            raise ValueError(err)
        return body["data"]
