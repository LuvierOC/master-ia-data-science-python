
import mysql.connector
from mysql.connector import Error

conexion = mysql.connector.connect(
    host="localhost",
    port= 3307,
    user="root",
    password="admin123",
    database="tienda"
)

cursor = conexion.cursor()

cursor.execute("SELECT * FROM productos")

resultado = cursor.fetchall()

for fila in resultado:
    print(fila)