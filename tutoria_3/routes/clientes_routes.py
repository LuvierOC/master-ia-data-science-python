from flask import Blueprint, request, jsonify
from flasgger import swag_from
from db import get_connection

clientes_bp = Blueprint("clientes", __name__)

@clientes_bp.get("/")
@swag_from("../swagger/clientes/obtener_clientes.yml")
def obtener_clientes():
    conn = get_connection()
    if not conn:
        return jsonify({"error": "Error al conectar a la base de datos"}), 500
    
    cursor = None
    
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM clientes")
        clientes = cursor.fetchall()
        return jsonify(clientes),200
    
    except Exception as e:
         return jsonify({"error": "error en los detalles de obtener clientes", "detalle":str(e)}), 500
    
    finally:
        if cursor:
            cursor.close()
        conn.close()