# Sistema Básico de Gestión de Restaurante (POO en Python)

*Estudiante:* [TATIANA JACQUELINE MOREIRA ZAMBRANO]  
*Asignatura:* Programación Orientada a Objetos (Semana 4)

## Descripción del Sistema

Este proyecto implementa un sistema básico de gestión para un restaurante utilizando *Programación Orientada a Objetos (POO)* en Python. El programa permite registrar los productos disponibles en el menú (platos y bebidas), registrar clientes con su respectiva mesa, asociar los consumos de cada cliente y calcular tanto el total individual a pagar como los ingresos totales recaudados por el establecimiento.

## Estructura del Proyecto

El código está organizado siguiendo una arquitectura modular que divide los datos, la lógica de negocio y la ejecución:

text
tarea-restaurante-poo/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py      # Define la clase Producto (código, nombre, precio, categoría y disponibilidad).
│   │   └── cliente.py       # Define la clase Cliente (cédula, nombre, mesa y lista de productos consumidos).
│   ├── servicios/
│   │   └── restaurante.py   # Define la clase Restaurante, encargada de gestionar el menú, clientes y ventas.
│   └── main.py              # Punto de entrada donde se instancian los objetos y se demuestra el flujo del sistema.
└── README.md                # Documentación general del repositorio.


## Ejecución del Programa

1. Abre una terminal y ubícate dentro de la carpeta restaurante_app/:
   bash
   cd restaurante_app
   
2. Ejecuta el archivo principal:
   bash
   python main.py
   

## Reflexión sobre la Modularización y Separación de Responsabilidades

Organizar el código en módulos y separar las responsabilidades permite que cada archivo cumpla una función clara y específica dentro del sistema. Al aislar las entidades (modelos) de la lógica que coordina las operaciones (servicios) y del punto de arranque (main.py), el código resulta mucho más fácil de leer, depurar y mantener. Si en el futuro se necesita agregar nuevas reglas (como descuentos o impuestos) o cambiar la forma en que se muestran los datos, se puede modificar un módulo puntual sin afectar el funcionamiento del resto del programa.