import json
from pathlib import Path

from flask import Flask, jsonify

# Creación de la aplicación Flask
app = Flask(__name__)
# Definición de la ruta (/cupones) con un método GET
@app.route('/cupones', methods=['GET'])
def obtener_cupones():
    ruta_json = Path(__file__).resolve().parent / "data" / "datos_cupones.json"
    with ruta_json.open(encoding="utf-8") as archivo:
        cupones = json.load(archivo)
    return jsonify(cupones)
    
if __name__ == '__main__':
    app.run(debug=True, port=5000)