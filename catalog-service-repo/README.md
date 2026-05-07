# catalog-service-repo

**catalog-service** in this folder is part of the parent **Ecommerce** git repository (not a separate clone). Products + stock, REST `/api/v1/products`

## Development strategy

- **Stack:** Python 3.10+, FastAPI, SQLAlchemy, SQLite by default (`DATABASE_URL`).
- **Install:** `pip install -r requirements.txt`
- **Run:** `uvicorn app.main:app --host 127.0.0.1 --port 8001`
- **Test alone:** `GET /health`, `GET/POST /api/v1/products`, `POST /api/v1/products/{id}/reserve` (used by order-service).



## Deployment strategy

- **Docker:** `docker build -t catalog-service:latest .` then `docker run -p 8001:8000 -e DATABASE_URL=sqlite:////data/catalog.db -v catalogdata:/data catalog-service:latest`
- **Kubernetes:** apply `k8s/deployment.yaml` then `k8s/service.yaml` (ClusterIP `catalog-service:8000` inside cluster).

