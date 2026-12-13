# Carpeta `templates`

Plantillas que Helm rellena con los valores de `values.yaml` (y los overrides).

| Archivo | Qué genera |
|---------|------------|
| `deployment.yaml` | Pods de math-api (imagen, réplicas, `PORT`, probes `/health`). |
| `service.yaml` | Service **NodePort** (puerto 30081) para acceder con Postman. |

Los nombres están fijos (`math-api`) para no complicar el chart.
