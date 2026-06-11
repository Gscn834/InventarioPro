import mysql.connector
from mysql.connector import Error


class Database:
    def __init__(self):
        self.config = {
            'host': 'localhost',
            'user': 'root',
            'password': '',
            'database': 'inventariopro_db'
        }

    def conectar(self):
        """ Establece la conexion con MySQL """
        try:
            conexion = mysql.connector.connect(**self.config)
            if conexion.is_connected():
                return conexion
        except Error as e:
            print(f"Error critico de conexión {e}")
            return None

    def ejecutar_query(self, query, params=None):
        """ Ejecuta sentencias INSERT, UPDATE, DELETE """
        conexion = self.conectar()
        if conexion:
            cursor = conexion.cursor()
            try:
                cursor.execute(query, params or ())
                conexion.commit()
                return True
            except Error as e:
                print(f"Error al ejecutar query: {e}")
                conexion.rollback()
                return False
            finally:
                cursor.close()
                conexion.close()

    def consultar_todos(self, query, params=None):
        """ Ejecuta sentencias SELECT devolviendo diccionarios """
        conexion = self.conectar()
        resultados = []
        if conexion:
            cursor = conexion.cursor(dictionary=True)
            try:
                cursor.execute(query, params or ())
                resultados = cursor.fetchall()
            except Error as e:
                print(f"Error al realizar la consulta: {e}")
            finally:
                cursor.close()
                conexion.close()
        return resultados