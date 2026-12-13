# Carpeta `argocd`

Definición de la **aplicación de Argo CD**.

| Archivo | Para qué sirve |
|---------|----------------|
| `application.yaml` | Dice a Argo qué repo Git mirar, qué chart Helm usar (`helm/math-api`), `values-dev.yaml` y el namespace `math-api`. |

Antes de aplicar, sustituye `repoURL` por la URL real de tu repositorio en GitHub.

```powershell
kubectl apply -f argocd/application.yaml
```

Argo sincroniza el cluster con Git de forma automática (`automated`, `prune`, `selfHeal`).
