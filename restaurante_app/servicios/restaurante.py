from modelos.cliente import Cliente
from modelos.producto import Producto

class Restaurante:
    # Constructor del servicio principal que gestiona menú y clientes
    def __init__(self, nombre):
        self.nombre = nombre
        self.menu = []
        self.clientes = []

    # Método para registrar un nuevo producto en el menú
    def agregar_producto_menu(self, producto):
        self.menu.append(producto)

    # Método para registrar un cliente en el restaurante
    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Método para buscar un cliente por cédula y un producto por código y registrar el consumo
    def registrar_consumo(self, cedula_cliente, codigo_producto):
        cliente_encontrado = None
        for cliente in self.clientes:
            if cliente.cedula == cedula_cliente:
                cliente_encontrado = cliente
                break

        producto_encontrado = None
        for producto in self.menu:
            if producto.codigo == codigo_producto:
                producto_encontrado = producto
                break

        if cliente_encontrado is not None and producto_encontrado is not None:
            cliente_encontrado.agregar_producto(producto_encontrado)
        else:
            print("Error: Cliente o producto no encontrado.")

    # Método para sumar los ingresos totales de todos los clientes
    def calcular_total_ventas(self):
        total_ventas = 0.0
        for cliente in self.clientes:
            total_ventas += cliente.calcular_total()
        return total_ventas

    # Método especial para mostrar un resumen del restaurante
    def __str__(self):
        return (
            f"Restaurante: {self.nombre} | "
            f"Productos en menú: {len(self.menu)} | "
            f"Clientes atendidos: {len(self.clientes)}"
        )