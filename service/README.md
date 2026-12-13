# Carpeta `service`

Código del **único microservicio**: una calculadora HTTP en Python (Flask).

| Archivo | Para qué sirve |
|---------|----------------|
| `main.py` | Rutas `/suma`, `/resta`, `/multiplicacion`, `/division` y `/health`. |
| `requirements.txt` | Dependencia: Flask. |
| `Dockerfile` | Receta para empaquetar la API en una imagen Docker. |

Probar en esta carpeta:

```powershell
pip install -r requirements.txt
$env:PORT=8000; python main.py
```

Desde la raíz del proyecto también puedes usar `docker compose up --build`.
