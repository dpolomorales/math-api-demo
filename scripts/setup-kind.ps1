# Crea el cluster kind para math-api. Requiere Docker Desktop en ejecución.
# Si algo falla, el script se detiene.
$ErrorActionPreference = "Stop"

# Carpeta donde está este script (para localizar kind-config.yaml).
$here = $PSScriptRoot

# Comprueba que el comando kind esté instalado y en el PATH.
if (-not (Get-Command kind -ErrorAction SilentlyContinue)) {
  Write-Host "kind no está en PATH. Instálalo antes de continuar."
  exit 1
}

# Crea el cluster kind llamado math-api usando el mapeo de puertos del config.
kind create cluster --name math-api --config "$here\kind-config.yaml"

# Muestra info del cluster y confirma el contexto kubectl kind-math-api.
kubectl cluster-info --context kind-math-api

# Aviso: la API será alcanzable en el NodePort cuando despliegues el chart.
Write-Host "Cluster listo. La API quedará en http://localhost:30081 cuando despliegues el chart."
