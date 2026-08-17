from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


restaurante = Restaurante()

# TUPLA: las opciones del menú son información estable.
OPCIONES_MENU: tuple[str, ...] = (
    "Registrar producto",
    "Buscar producto",
    "Actualizar producto",
    "Eliminar producto",
    "Listar productos",
    "Registrar usuario",
    "Listar usuarios",
    "Mostrar categorías",
    "Salir",
)


def mostrar_menu() -> None:
    print("\n" + "=" * 40)
    print("        SISTEMA DE RESTAURANTE")
    print("=" * 40)

    for numero, opcion in enumerate(OPCIONES_MENU, start=1):
        print(f"{numero}. {opcion}")

    print("=" * 40)


def leer_texto(mensaje: str) -> str:
    """Solicita texto y evita valores vacíos."""
    while True:
        valor = input(mensaje).strip()

        if valor:
            return valor

        print("Error: el dato no puede quedar vacío.")


def leer_precio(mensaje: str) -> float:
    """Solicita un precio mayor que cero."""
    while True:
        try:
            precio = float(input(mensaje))

            if precio <= 0:
                print("Error: el precio debe ser mayor que cero.")
                continue

            return precio

        except ValueError:
            print("Error: ingrese un valor numérico válido.")


def registrar_producto() -> None:
    print("\n--- REGISTRAR PRODUCTO ---")
    codigo = leer_texto("Código: ")
    nombre = leer_texto("Nombre: ")
    categoria = leer_texto("Categoría: ")
    precio = leer_precio("Precio: $")

    producto = Producto(codigo, nombre, categoria, precio)

    if restaurante.registrar_producto(producto):
        print("Producto registrado correctamente.")
    else:
        print("Error: ya existe un producto con ese código.")


def buscar_producto() -> None:
    print("\n--- BUSCAR PRODUCTO ---")
    codigo = leer_texto("Ingrese el código: ")
    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
    else:
        print(producto)


def actualizar_producto() -> None:
    print("\n--- ACTUALIZAR PRODUCTO ---")
    codigo = leer_texto("Código del producto: ")

    if restaurante.buscar_producto(codigo) is None:
        print("Producto no encontrado.")
        return

    nombre = leer_texto("Nuevo nombre: ")
    categoria = leer_texto("Nueva categoría: ")
    precio = leer_precio("Nuevo precio: $")

    if restaurante.actualizar_producto(codigo, nombre, categoria, precio):
        print("Producto actualizado correctamente.")
    else:
        print("No fue posible actualizar el producto.")


def eliminar_producto() -> None:
    print("\n--- ELIMINAR PRODUCTO ---")
    codigo = leer_texto("Código del producto: ")

    if restaurante.eliminar_producto(codigo):
        print("Producto eliminado correctamente.")
    else:
        print("Producto no encontrado.")


def listar_productos() -> None:
    print("\n--- LISTA DE PRODUCTOS ---")
    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for numero, producto in enumerate(productos, start=1):
        print(f"{numero}. {producto}")


def registrar_usuario() -> None:
    print("\n--- REGISTRAR USUARIO ---")
    identificacion = leer_texto("Identificación: ")
    nombre = leer_texto("Nombre: ")
    correo = leer_texto("Correo: ")

    if "@" not in correo or "." not in correo:
        print("Error: el correo ingresado no parece válido.")
        return

    usuario = Usuario(identificacion, nombre, correo)

    if restaurante.registrar_usuario(usuario):
        print("Usuario registrado correctamente.")
    else:
        print("Error: ya existe un usuario con esa identificación.")


def listar_usuarios() -> None:
    print("\n--- LISTA DE USUARIOS ---")
    usuarios = restaurante.listar_usuarios()

    if not usuarios:
        print("No existen usuarios registrados.")
        return

    for numero, usuario in enumerate(usuarios, start=1):
        print(f"{numero}. {usuario}")


def mostrar_categorias() -> None:
    print("\n--- CATEGORÍAS ÚNICAS ---")
    categorias = restaurante.obtener_categorias()

    if not categorias:
        print("No existen categorías para mostrar.")
        return

    for categoria in sorted(categorias):
        print(f"- {categoria}")


def salir() -> None:
    print("\nPrograma finalizado. Gracias por utilizar el sistema.")


# DICCIONARIO: relaciona cada opción del menú con una función.
ACCIONES_MENU: dict[str, callable] = {
    "1": registrar_producto,
    "2": buscar_producto,
    "3": actualizar_producto,
    "4": eliminar_producto,
    "5": listar_productos,
    "6": registrar_usuario,
    "7": listar_usuarios,
    "8": mostrar_categorias,
    "9": salir,
}


def main() -> None:
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        accion = ACCIONES_MENU.get(opcion)

        if accion is None:
            print("Opción inválida. Seleccione un número del 1 al 9.")
            continue

        accion()

        if opcion == "9":
            break


if __name__ == "__main__":
    main()
