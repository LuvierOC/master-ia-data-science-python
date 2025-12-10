from flask import Flask, request,jsonify, Response
import pandas as pd
import io

app = Flask(__name__)

# Lista interna para agregar JSON
lista_datos = []

@app.get("/saludo")
def saludo():
    return jsonify({"mensaje": "Hola Desde la api"})



@app.get("/lista")
def obtener_lista():
    return jsonify({
        "totalidad_lista": len(lista_datos),
        "datos": lista_datos
    })


@app.post("/ingresar")
def ingresar_datos():
    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Debes enviar un JSON"
        })
    lista_datos.append(data)

    return jsonify({
        "mensaje": "informacion agregada correctamente",
        "totalidad_lista": len(lista_datos)
    })

if __name__ == "__main__":
    app.run(debug=True)