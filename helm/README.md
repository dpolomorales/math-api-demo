# Carpeta `helm`

Aquí está el **chart de Helm**: la receta que Kubernetes usa para desplegar math-api.

- `math-api/` — chart de la aplicación (valores, plantillas de Deployment y Service).

Helm convierte esos archivos YAML en manifiestos reales (`kubectl apply`). Argo CD apunta a `helm/math-api` y aplica `values-dev.yaml` encima de `values.yaml`.
