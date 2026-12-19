from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante

def main():
    # 1. Crear el objeto principal del servicio Restaurante
    restaurante = Restaurante("Sabores de mi Tierra")

    # 2. Instanciar productos y registrarlos en el menú
    producto1 = Producto("P01", "Seco de pollo", 4.50, "Plato fuerte")
    producto2 = Producto("P02", "Encebollado", 3.50, "Plato fuerte")
    producto3 = Producto("B01", "Jugo natural", 1.25, "Bebida")

    restaurante.agregar_producto_menu(producto1)
    restaurante.agregar_producto_menu(producto2)
    restaurante.agregar_producto_menu(producto3)

    # 3. Instanciar clientes y registrarlos en el restaurante
    cliente1 = Cliente("1309876543", "Lucía Mendoza", 2)
    cliente2 = Cliente("1301234567", "Diego Zambrano", 5)

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # 4. Registrar consumos para cada cliente
    restaurante.registrar_consumo("1309876543", "P01")
    restaurante.registrar_consumo("1309876543", "B01")
    restaurante.registrar_consumo("1301234567", "P02")
    restaurante.registrar_consumo("1301234567", "B01")

    # 5. Mostrar toda la información organizada en consola
    print("==============================================")
    print(restaurante)
    print("==============================================")

    print("\n--- MENÚ REGISTRADO ---")
    for producto in restaurante.menu:
        print(producto)

    print("\n--- CLIENTES Y CONSUMOS ---")
    for cliente in restaurante.clientes:
        print(cliente)

    print("\n----------------------------------------------")
    print(f"Total recaudado en el día: ${restaurante.calcular_total_ventas():.2f}")
    print("----------------------------------------------")

if  __name__ == "__main__":
    main()