class Producto:
    # Constructor con los atributos básicos de un producto del menú
    def __init__(self, codigo, nombre, precio, categoria, disponible=True):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.disponible = disponible

    # Método para actualizar si el producto está disponible o agotado
    def cambiar_disponibilidad(self, estado):
        self.disponible = estado

    # Método especial para mostrar el producto como texto
    def __str__(self):
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} | {estado}"