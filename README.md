# Ecommerce

Single **git repository** for the coursework workspace. Microservice-style **catalog** and **order** APIs live as ordinary subdirectories (not nested git repositories):


| Path                    | Role                                                                                               |
| ----------------------- | -------------------------------------------------------------------------------------------------- |
| `catalog-service-repo/` | Catalog API (products, stock, reserve endpoint) — see its [README](catalog-service-repo/README.md) |
| `order-service-repo/`   | Order API (calls catalog over HTTP) — see its [README](order-service-repo/README.md)               |
| `k8s/`                  | Shared Kubernetes manifests used with `kustomization.yaml` at repo root                            |


Clone or copy this repo once; develop each service from its folder using the README there.


![alt text](image.png)