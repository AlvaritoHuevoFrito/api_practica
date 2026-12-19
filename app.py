from flask import Flask, jsonify
# Creación de la aplicación Flask
app = Flask(__name__)
# Definición de la ruta (/clientes) con un método GET
@app.route('/cupones', methods=['GET'])
def obtener_cupones():
# Creamos una lista con los datos de varios usuarios
    cupones = [
        {
            "id": "0001",
            "marketplace": "amazon",
            "producto": "portatil",
            "precio_producto": "4000",
            "total_cupon": "20",
            "unidades": "euros"
        }
    ]
    # Devolvemos la lista de cupones
    return jsonify(cupones)
    
if __name__ == '__main__':
    app.run(debug=True, port=5000)