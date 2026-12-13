"""
Microservicio de operaciones matemáticas.

Recibe dos números en JSON (x e y) y devuelve el resultado de suma, resta,
multiplicación o división. Incluye /health para que Kubernetes compruebe que el pod está vivo.
"""

import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# Versión visible en /health; útil para comprobar un despliegue nuevo.
VERSION = "1.0.0"


def leer_operandos(peticion):
    """
    Lee el cuerpo JSON y devuelve (x, y) como números.
    Si el JSON es inválido o faltan datos, lanza ValueError con mensaje en español.
    """
    datos = peticion.get_json(silent=True)
    if datos is None:
        raise ValueError("El cuerpo debe ser JSON con los campos x e y.")

    if "x" not in datos or "y" not in datos:
        raise ValueError("Faltan los campos x e y en el JSON.")

    try:
        x = float(datos["x"])
        y = float(datos["y"])
    except (TypeError, ValueError):
        raise ValueError("x e y deben ser números.")

    return x, y


def responder_operacion(nombre, x, y, resultado):
    """Arma la respuesta JSON estándar de una operación."""
    return jsonify(
        {
            "operacion": nombre,
            "x": x,
            "y": y,
            "resultado": resultado,
        }
    )


@app.errorhandler(ValueError)
def manejar_error_valor(error):
    """Convierte errores de validación en respuesta 400."""
    return jsonify({"error": str(error)}), 400


@app.get("/health")
def health():
    """Kubernetes usa esta ruta para saber si el contenedor responde."""
    return jsonify({"status": "ok", "version": VERSION})


@app.post("/suma")
def suma():
    """Suma x + y."""
    x, y = leer_operandos(request)
    return responder_operacion("suma", x, y, x + y)


@app.post("/resta")
def resta():
    """Resta x - y."""
    x, y = leer_operandos(request)
    return responder_operacion("resta", x, y, x - y)


@app.post("/multiplicacion")
def multiplicacion():
    """Multiplica x * y."""
    x, y = leer_operandos(request)
    return responder_operacion("multiplicacion", x, y, x * y)


@app.post("/division")
def division():
    """Divide x / y. No se permite dividir entre cero."""
    x, y = leer_operandos(request)
    if y == 0:
        return jsonify({"error": "No se puede dividir entre cero."}), 400
    return responder_operacion("division", x, y, x / y)


if __name__ == "__main__":
    # Puerto configurable: en Kubernetes lo define Helm con la variable PORT.
    puerto = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=puerto)