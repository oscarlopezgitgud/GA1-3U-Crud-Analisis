# Importar la función desde el archivo conexion.py
from conexion import obtener_conexion

# Define una función llamada iniciar_sesion
def iniciar_sesion():
    # Crear una conexión con la base de datos
    conexion = obtener_conexion()
    # Crear un cursor para ejecutar instrucciones SQL
    cursor = conexion.cursor()