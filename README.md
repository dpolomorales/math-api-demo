# Math API

Microservicio en **Python (Flask)** con cuatro operaciones: suma, resta, multiplicación y división. Se despliega con **Docker**, **Helm**, **Argo CD** y **GitHub Actions** (imagen en **Docker Hub público**).

No hay interfaz web: las pruebas se hacen con **Postman**.

## Arquitectura (flujo simple)

```mermaid
flowchart LR
  Dev[Desarrollador] -->|push main| Git[GitHub]
  Git --> CI[GitHub Actions]
  CI --> Hub[Docker Hub]
  CI -->|commit tag| Values[values.yaml]
  Argo[Argo CD] -->|sync| K8s[Pods math-api]
  Hub --> K8s
  Postman[Postman] -->|NodePort| K8s
```

## API

| Método | Ruta | Body |
|--------|------|------|
| POST | `/suma` | `{ "x": number, "y": number }` |
| POST | `/resta` | igual |
| POST | `/multiplicacion` | igual |
| POST | `/division` | igual (error 400 si `y` es 0) |
| GET | `/health` | — |

Respuesta de operación: `{ "operacion", "x", "y", "resultado" }`.

## Prueba local

```powershell
cd service
pip install -r requirements.txt
$env:PORT=8000; python main.py
```

O con Docker Compose:

```powershell
docker compose up --build
```

Importa `docs/math-api.postman_collection.json` y usa `baseUrl` = `http://localhost:8000`.

## Antes de desplegar

1. Repositorio Git: https://github.com/dpolomorales/math-api-demo
2. Crea el repositorio **público** `math-api` en Docker Hub (usuario `dpolomorales`, o ajusta `values.yaml`).
3. En GitHub → Settings → Secrets → Actions:
   - `DOCKERHUB_USERNAME`
   - `DOCKERHUB_TOKEN` (access token de Docker Hub)
4. Workflow permissions: **Read and write** (para el commit del bot en `values.yaml`).
5. Argo CD ya apunta a este repo en `argocd/application.yaml`.

La imagen pública puede descargarla cualquiera; solo tú (con el token) puedes publicar versiones nuevas. No incluyas secretos en el código ni en la imagen.

## Cluster local (kind)

Requisitos: Docker Desktop, [kind](https://kind.sigs.k8s.io/), kubectl, helm.

```powershell
.\scripts\setup-kind.ps1
.\scripts\install-argocd.ps1
```

Registrar la aplicación en Argo CD:

```powershell
kubectl apply -f argocd/application.yaml
```

O en la UI de Argo: New App con el mismo repo, path `helm/math-api`, `values-dev.yaml`, namespace `math-api`.

Instalación manual con Helm (sin Argo):

```powershell
helm lint helm/math-api
helm install math-api helm/math-api -n math-api --create-namespace -f helm/math-api/values-dev.yaml
```

Postman en el cluster: `baseUrl` = `http://localhost:30081`.

Comprobar pods:

```powershell
kubectl get pods -n math-api
```

### Overrides dev / prod

- `values-dev.yaml`: `replicas: 1`
- `values-prod.yaml`: `replicas: 3`

Argo usa `values-dev.yaml` por defecto. Para ver prod en plantillas:

```powershell
helm template math-api helm/math-api -f helm/math-api/values-prod.yaml
```

## Pipeline CI/CD

Archivo `.github/workflows/ci-cd.yaml`:

1. Push a `main` (excepto si solo cambian `helm/**/values*.yaml`).
2. Build y push `docker.io/<usuario>/math-api:<SHA>`.
3. Actualiza `helm/math-api/values.yaml` y commit con `[skip ci]`.
4. **Argo CD** despliega (Actions no llama a kubectl).

## Estructura

```text
math-api-demo/
├── service/           # Flask + Dockerfile
├── helm/math-api/
├── argocd/
├── .github/workflows/
├── docs/              # Colección Postman
└── scripts/
```