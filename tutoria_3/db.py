import mysql.connector
from mysql.connector import Error

def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            port="3307",
            user="root",
            password="admin123",
            database="supermercado_db"
        )
        print("se conecto a la base de datos")
        return connection
    except Error as e:
        print("Error al conectar a MySQL:", e)
        return None
    
