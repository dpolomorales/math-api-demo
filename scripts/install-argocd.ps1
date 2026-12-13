# Instala Argo CD en el cluster actual y muestra la contraseña del usuario admin.
# Si algo falla, el script se detiene.
$ErrorActionPreference = "Stop"

# Queda creado el namespace argocd (si ya existe, apply no falla).
kubectl create namespace argocd --dry-run=client -o yaml | kubectl apply -f -

# Se instalan en el cluster todos los componentes oficiales de Argo CD.
kubectl apply --server-side --force-conflicts -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml

# Se espera hasta que el Deployment argocd-server esté disponible (máx. 5 minutos).
kubectl wait --for=condition=available deployment/argocd-server -n argocd --timeout=300s

# Se lee del Secret la contraseña inicial de admin (viene en Base64).
$pwd = kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}"

# Se decodifica la contraseña a texto legible.
$decoded = [System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String($pwd))

# Se muestran en consola el usuario, la contraseña y cómo abrir la UI.
Write-Host "Usuario: admin"
Write-Host "Contraseña: $decoded"
Write-Host "UI: kubectl port-forward svc/argocd-server -n argocd 8081:443"
Write-Host "Entra a https://localhost:8081 (certificado autofirmado)."
