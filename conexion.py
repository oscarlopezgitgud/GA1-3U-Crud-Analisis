# Importa la libreria mysql.connector para conectar Python con MySQL
import mysql.connector

# Define una función llamada obtener_conexion
def obtener_conexion():
    # Crea la conexion con la lase de datos MySQL
    conexion = mysql.connector.connect(

        host="localhost",
        user="root",
        password="123456789",
        database="biblioteca_db"
        )

    return conexion