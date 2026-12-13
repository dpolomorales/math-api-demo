# Carpeta `scripts`

Scripts para montar el entorno local en Windows (PowerShell).

| Archivo | Para qué sirve |
|---------|----------------|
| `setup-kind.ps1` | Crea el cluster **kind** llamado `math-api`. |
| `kind-config.yaml` | Mapea el NodePort 30081 del cluster a `localhost:30081`. |
| `install-argocd.ps1` | Instala Argo CD y muestra usuario `admin` y la contraseña inicial. |

Requisitos: Docker Desktop, kind y kubectl en el PATH.

```powershell
.\scripts\setup-kind.ps1
.\scripts\install-argocd.ps1
```
