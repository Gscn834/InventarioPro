from flask import Flask, render_template, request, redirect, url_for
from controllers.producto_controller import ProductoController

app = Flask(__name__, template_folder='views')

# Instanciamos el controlador principal
controlador = ProductoController()


@app.route('/')
def index():
    """ Renderiza la Vista principal inyectando los datos del Controlador """
    productos_data = controlador.obtener_inventario_completo()
    return render_template('index.html', productos=productos_data)


@app.route('/agregar', methods=['POST'])
def agregar_producto():
    """ Captura los datos del formulario y los envía al Controlador """
    # Empaquetamos los datos en un diccionario para mantener el código limpio
    datos_producto = {
        'nombre': request.form.get('nombre').strip(),
        'categoria': request.form.get('categoria').strip(),
        'cantidad': request.form.get('cantidad'),
        'precio': request.form.get('precio')
    }

    # Verificamos rápidamente que no existan campos vacíos
    if all(datos_producto.values()):
        controlador.registrar_producto(datos_producto)

    return redirect(url_for('index'))


@app.route('/eliminar/<int:id_producto>')
def eliminar_producto(id_producto):
    """ Solicita al Controlador la eliminación de un ID específico """
    controlador.eliminar_producto(id_producto)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)