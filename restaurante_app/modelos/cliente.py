from modelos.producto import Producto

class Cliente:
    # Constructor con los datos del cliente y su lista de productos consumidos
    def __init__(self, cedula, nombre, mesa):
        self.cedula = cedula
        self.nombre = nombre
        self.mesa = mesa
        self.productos_consumidos = []

    # Método para agregar un producto al consumo del cliente
    def agregar_producto(self, producto):
        if producto.disponible:
            self.productos_consumidos.append(producto)
        else:
            print(f"Aviso: El producto '{producto.nombre}' está agotado.")

    # Método para calcular el valor total del consumo del cliente
    def calcular_total(self):
        total = 0.0
        for producto in self.productos_consumidos:
            total += producto.precio
        return total

    # Método especial para mostrar los datos del cliente y su cuenta
    def __str__(self):
        nombres_productos = []
        for producto in self.productos_consumidos:
            nombres_productos.append(producto.nombre)

        detalle = ", ".join(nombres_productos) if nombres_productos else "Sin consumo"
        return (
            f"Cliente: {self.nombre} (CI: {self.cedula}) | Mesa: {self.mesa} | "
            f"Consumo: [{detalle}] | Total a pagar: ${self.calcular_total():.2f}"
        )