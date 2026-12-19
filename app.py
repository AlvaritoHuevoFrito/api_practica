import json
from pathlib import Path

from flask import Flask, jsonify, url_for

# Creación de la aplicación Flask
app = Flask(__name__)


@app.route('/')
def home():
    cupones_url = url_for("obtener_cupones")
    cupones_q_url = f"{cupones_url}?q=amazon"
    return f"""<!doctype html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <title>&Iacute;ndice de la API</title>
</head>
<body>
    <h1>&Iacute;ndice de endpoints</h1>
    <h2>Cupones</h2>
    <p>M&eacute;todo: GET</p>
    <p>Descripci&oacute;n: Devuelve los cupones almacenados en formato JSON.</p>
    <p>Ruta: <code>{cupones_url}</code></p>
    <p>Ejemplo de uso:
        <a href="{cupones_url}">{cupones_url}</a>
        <a href="{cupones_q_url}">{cupones_q_url}</a>
    </p>
</body>
</html>"""


# Definición de la ruta (/cupones) con un método GET
@app.route('/cupones', methods=['GET'])
def obtener_cupones():
    ruta_json = Path(__file__).resolve().parent / "data" / "datos_cupones.json"
    with ruta_json.open(encoding="utf-8") as archivo:
        cupones = json.load(archivo)
    return jsonify(cupones)
    
if __name__ == '__main__':
    app.run(debug=True, port=5000)