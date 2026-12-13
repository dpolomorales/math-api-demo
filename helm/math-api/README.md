# Carpeta `helm/math-api`

Chart Helm del microservicio.

| Archivo | Para qué sirve |
|---------|----------------|
| `Chart.yaml` | Nombre y versión del paquete Helm. |
| `values.yaml` | Valores por defecto (imagen, puerto, réplicas). El pipeline actualiza el **tag** de la imagen. |
| `values-dev.yaml` | Override de desarrollo: 1 réplica. |
| `values-prod.yaml` | Override de producción: 3 réplicas. |
| `templates/` | Plantillas del Deployment y del Service. |

```powershell
helm lint helm/math-api
helm template math-api helm/math-api -f helm/math-api/values-dev.yaml
```
