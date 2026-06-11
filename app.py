# =============================================================================
# PROYECTO: SISTEMA DE INVENTARIO BÁSICO (INVENTARIO PRO)
# INSTITUTO PROFESIONAL DE LIDERES, IPL
# CARRERA: INGENIERIA DE DESARROLLO DE SOFTWARE
# ASIGNATURA: INTRODUCCIÓN A LA PROGRAMACIÓN
# AUTOR: OMAR JAVIER GASCON CARRERA - V-28221725
# =============================================================================

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# -----------------------------------------------------------------------------
# MODELO DE DATOS (Estructura de Datos en Memoria)
# -----------------------------------------------------------------------------
# Se utiliza una lista de diccionarios global para almacenar los productos.
# Cada diccionario representa un producto con sus propiedades esenciales.
inventario = [
    {"id": 1, "nombre": "Laptop HP", "categoria": "Electrónica", "cantidad": 15, "precio": 750.00,
     "codigo_barras": "PROD-ELEC-1"},
    {"id": 2, "nombre": "Silla Ergonómica", "categoria": "Mobiliario", "cantidad": 8, "precio": 120.50,
     "codigo_barras": "PROD-MOBL-2"}
]

# Contador para garantizar identificadores únicos
contador_id = 3


# -----------------------------------------------------------------------------
# FUNCIONES DE LÓGICA DE NEGOCIO (Modularización)
# -----------------------------------------------------------------------------
def generar_codigo_etiqueta(nombre, categoria, id_producto):
    """
    Código de barras sintético estandarizado para el etiquetado
    Toma las primeras 4 letras de la categoría en mayúsculas y el ID
    """
    prefijo_cat = categoria[:4].upper().strip()
    return f"PROD-{prefijo_cat}-{id_producto}"


# -----------------------------------------------------------------------------
# CONTROLADORES Y RUTAS (Control de Flujo de la Aplicación Web)
# -----------------------------------------------------------------------------

@app.route('/')
def index():
    """
    Ruta Principal: La interfaz de usuario del programa
    Pasa la lista de inventario actual al archivo HTML para ser visualizado
    """
    return render_template('index.html', productos=inventario)


@app.route('/agregar', methods=['POST'])
def agregar_producto():
    """
    POST: Toma los datos enviados desde el formulario,
    se realiza una validación de tipos de datos y añade el producto al inventario.
    """
    global contador_id

    # Captura y limpieza de datos provenientes del formulario HTML
    nombre = request.form.get('nombre').strip()
    categoria = request.form.get('categoria').strip()
    cantidad_str = request.form.get('cantidad')
    precio_str = request.form.get('precio')

    # Estructura de Control: Validación de campos obligatorios vacíos
    if not nombre or not categoria or not cantidad_str or not precio_str:
        return redirect(url_for('index'))

    # Estructura de Control (Manejo de Excepciones): Conversión segura de tipos de datos
    try:
        cantidad = int(cantidad_str)
        precio = float(precio_str)

        # Validación de reglas de negocio (Valores no negativos)
        if cantidad < 0 or precio < 0:
            return redirect(url_for('index'))

    except ValueError:
        # Si la conversión falla (ej. texto en lugar de números), redirige de forma segura
        return redirect(url_for('index'))

    # Generación automatizada del código de barras para el etiquetado
    codigo_barras = generar_codigo_etiqueta(nombre, categoria, contador_id)

    # Construcción del nuevo registro (Diccionario)
    nuevo_producto = {
        "id": contador_id,
        "nombre": nombre,
        "categoria": categoria,
        "cantidad": cantidad,
        "precio": precio,
        "codigo_barras": codigo_barras
    }

    # Estructura de Datos: Adición del elemento a la lista global
    inventario.append(nuevo_producto)

    # Incremento del contador para el siguiente registro
    contador_id += 1

    return redirect(url_for('index'))


@app.route('/eliminar/<int:id_producto>')
def eliminar_producto(id_producto):
    """
    GET: Se busca un producto por su ID dentro de la lista
    y lo elimina del sistema si existe.
    """
    global inventario
    # Bucle 'for' con condicional integrado (List Comprehension) para filtrar el producto
    inventario = [p for p in inventario if p['id'] != id_producto]
    return redirect(url_for('index'))


# -----------------------------------------------------------------------------
# PUNTO DE ENTRADA DE LA APLICACIÓN
# -----------------------------------------------------------------------------
if __name__ == '__main__':
    # Ejecuta el servidor local en modo desarrollo para depuración activa
    app.run(debug=True)