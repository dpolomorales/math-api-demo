# Imagen base pequeña con Python 3.12
FROM python:3.12-slim

WORKDIR /app

# Dependencias del microservicio (solo Flask)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código de la API
COPY main.py .

# Usuario sin privilegios de administrador
RUN useradd --create-home --uid 1000 app
USER app

ENV PORT=8000
EXPOSE 8000

# Arranque directo con el intérprete Python
CMD ["python", "main.py"]