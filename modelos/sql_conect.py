"""
Módulo de conexión a la base de datos MySQL del sistema Noel.

Este módulo centraliza la creación de conexiones a la base de datos
`noel_gestion_datos`. Las credenciales se leen desde variables de entorno
(archivo .env) para evitar exponer datos sensibles en el código fuente.

Funciones públicas:
    - get_connection(): devuelve una conexión activa a MySQL.
    - test_connection(): comprueba que la conexión funciona (útil para debugging).

Variables de entorno requeridas (ver .env.example):
    DB_HOST     -> Host del servidor MySQL (por defecto 127.0.0.1)
    DB_USER     -> Usuario de MySQL (por defecto root)
    DB_PASSWORD -> Contraseña del usuario
    DB_NAME     -> Nombre de la base de datos (por defecto noel_gestion_datos)
"""

import os

import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# Carga las variables definidas en el archivo .env al entorno del proceso.
load_dotenv()


def get_connection():
    """
    Crea y devuelve una conexión a la base de datos MySQL de Noel.

    Las credenciales se obtienen de variables de entorno mediante os.getenv,
    con valores por defecto razonables para un entorno de desarrollo local.

    Returns:
        mysql.connector.connection.MySQLConnection: conexión abierta a la BD.

    Raises:
        mysql.connector.Error: si no es posible establecer la conexión
        (servidor apagado, credenciales incorrectas o BD inexistente).
    """
    # Lectura de credenciales desde el entorno (.env). Se definen valores
    # por defecto para que el desarrollo local funcione sin configuración extra.
    host = os.getenv("DB_HOST", "127.0.0.1")
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "")
    database = os.getenv("DB_NAME", "noel_gestion_datos")

    try:
        # Establece la conexión con los parámetros leídos del entorno.
        conexion = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
        )
        return conexion
    except Error as error:
        # Se relanza la excepción tras imprimir un mensaje descriptivo
        # para facilitar el diagnóstico del problema.
        print("❌ Error al conectar con la base de datos MySQL.")
        print(f"   Detalle técnico: {error}")
        print("   Comprueba que:")
        print("   1. El servidor MySQL está en ejecución.")
        print("   2. Las credenciales del archivo .env son correctas.")
        print(f"   3. La base de datos '{database}' existe.")
        raise


def test_connection():
    """
    Comprueba si es posible conectarse a la base de datos.

    Intenta abrir una conexión con get_connection() y la cierra de inmediato.
    Está pensada para ejecutarse de forma manual durante el debugging.

    Returns:
        bool: True si la conexión se estableció correctamente, False en caso
        contrario.
    """
    try:
        conexion = get_connection()
        if conexion.is_connected():
            # Información útil del servidor para confirmar la conexión.
            info_servidor = conexion.get_server_info()
            print("✅ Conexión exitosa a la base de datos MySQL.")
            print(f"   Versión del servidor: {info_servidor}")
            conexion.close()
            print("   Conexión cerrada correctamente.")
            return True
        return False
    except Error:
        # get_connection() ya imprime el detalle del error; aquí solo
        # indicamos el resultado de la prueba.
        print("⚠️  La prueba de conexión ha fallado.")
        return False


# Permite probar la conexión ejecutando este archivo directamente:
#   python modelos/sql_conect.py
if __name__ == "__main__":
    test_connection()
