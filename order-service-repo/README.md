# order-service-repo

**order-service** in this folder is part of the parent **Ecommerce** git repository (not a separate clone). It persists orders and calls **catalog-service** over HTTP to reserve stock before insert.

## Development strategy

- **Stack:** Python 3.10+, FastAPI, SQLAlchemy, **httpx**, SQLite default.
- **Install:** `pip install -r requirements.txt`
- **Env:** `DATABASE_URL` (default `sqlite:///./orders.db`), `**CATALOG_SERVICE_URL`** (default `http://127.0.0.1:8001`) must point at a running catalog service.
- **Run (after catalog is up):** `uvicorn app.main:app --host 127.0.0.1 --port 8002`
- **Failure cases:** `catalog_unreachable` when network/DNS fails; `insufficient_stock` / `product_not_found` propagated from catalog envelope.

## Deployment strategy

- **Docker:** `docker build -t order-service:latest .` then run with `-e CATALOG_SERVICE_URL=http://host.docker.internal:8001` when catalog is on host (Windows/Mac).
- **Kubernetes:** apply `k8s/deployment.yaml` + `k8s/service.yaml`; `CATALOG_SERVICE_URL=http://catalog-service:8000` inside cluster.

