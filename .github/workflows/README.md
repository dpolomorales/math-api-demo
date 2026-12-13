# Carpeta `.github/workflows`

Pipelines que GitHub ejecuta al hacer push.

| Archivo | Para qué sirve |
|---------|----------------|
| `ci-cd.yaml` | En push a `main`: construye la imagen, la sube a Docker Hub y actualiza el tag en `helm/math-api/values.yaml`. |

Argo CD es quien **despliega** en Kubernetes; este workflow no usa `kubectl`.

Secrets necesarios en el repo de GitHub: `DOCKERHUB_USERNAME` y `DOCKERHUB_TOKEN`.
