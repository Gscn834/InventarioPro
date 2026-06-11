from models.database import Database


class ProductoController:
    def __init__(self):
        # Instanciamos el modelo de base de datos
        self.db = Database()

    def obtener_inventario_completo(self):
        """ Recupera todos los productos de la base de datos """
        query = "SELECT * FROM productos ORDER BY id DESC"
        return self.db.consultar_todos(query)

    def _obtener_siguiente_id(self):
        """ Método privado para predecir el próximo ID (AUTO_INCREMENT) """
        query = """
                SELECT AUTO_INCREMENT
                FROM information_schema.TABLES
                WHERE TABLE_SCHEMA = 'inventariopro_db' \
                  AND TABLE_NAME = 'productos' \
                """
        resultado = self.db.consultar_todos(query)
        if resultado and resultado[0]['AUTO_INCREMENT']:
            return resultado[0]['AUTO_INCREMENT']
        return 1

    def _generar_codigo_etiqueta(self, nombre, categoria):
        """ Método privado que genera el código de barras sintético """
        id_proximo = self._obtener_siguiente_id()
        prefijo_cat = categoria[:4].upper().strip()
        return f"PROD-{prefijo_cat}-{id_proximo}"

    def registrar_producto(self, datos):
        """ Aplica reglas de negocio y registra en MySQL """
        # Validación de tipos de datos provenientes del diccionario
        try:
            cantidad = int(datos['cantidad'])
            precio = float(datos['precio'])
            if cantidad < 0 or precio < 0:
                return False
        except ValueError:
            return False

        # Generación de la etiqueta usando métodos de la misma clase
        codigo_barras = self._generar_codigo_etiqueta(datos['nombre'], datos['categoria'])

        # Preparación de la consulta SQL parametrizada
        sql_insert = """
                     INSERT INTO productos (nombre, categoria, cantidad, precio, codigo_barras)
                     VALUES (%s, %s, %s, %s, %s) \
                     """
        valores = (datos['nombre'], datos['categoria'], cantidad, precio, codigo_barras)

        # Inserción a través del Modelo
        return self.db.ejecutar_query(sql_insert, valores)

    def eliminar_producto(self, id_producto):
        """ Elimina físicamente un registro mediante su ID """
        sql_delete = "DELETE FROM productos WHERE id = %s"
        return self.db.ejecutar_query(sql_delete, (id_producto,))