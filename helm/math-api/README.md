# Carpeta `helm/math-api`

Chart Helm del microservicio.

| Archivo | Para qué sirve |
|---------|----------------|
| `Chart.yaml` | Nombre y versión del paquete Helm. |
| `values.yaml` | Valores por defecto (imagen, puerto, réplicas). El pipeline actualiza el **tag** de la imagen. |
| `values-dev.yaml` | Override de desarrollo: 1 réplica. |
| `values-prod.yaml` | Override de producción: 3 réplicas. |
| `templates/` | Plantillas del Deployment y del Service (solo `.yaml` / `.yml` / `.tpl` / `.txt`). |

### Contenido de `templates/`

| Archivo | Qué genera |
|---------|------------|
| `deployment.yaml` | Pods de math-api (imagen, réplicas, `PORT`, probes `/health`). |
| `service.yaml` | Service **NodePort** (puerto 30081) para acceder con Postman. |

Los nombres están fijos (`math-api`) para no complicar el chart. **No** pongas `README.md` dentro de `templates/`: `helm lint` lo rechaza.

```powershell
helm lint helm/math-api
helm template math-api helm/math-api -f helm/math-api/values-dev.yaml
```

