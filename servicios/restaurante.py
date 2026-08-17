from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    """Administra las colecciones y operaciones del restaurante."""

    def __init__(self) -> None:
        # LISTAS: colecciones dinámicas de objetos.
        self._productos: list[Producto] = []
        self._usuarios: list[Usuario] = []

    # ---------------- PRODUCTOS ----------------

    def registrar_producto(self, producto: Producto) -> bool:
        """Registra un producto si su código no está repetido."""
        if self.buscar_producto(producto.codigo) is not None:
            return False

        self._productos.append(producto)
        return True

    def buscar_producto(self, codigo: str) -> Producto | None:
        """Busca un producto por código."""
        codigo = codigo.strip().lower()

        for producto in self._productos:
            if producto.codigo.lower() == codigo:
                return producto

        return None

    def actualizar_producto(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float
    ) -> bool:
        """Actualiza los datos de un producto existente."""
        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        producto.nombre = nombre.strip()
        producto.categoria = categoria.strip()
        producto.precio = precio
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        """Elimina un producto por su código."""
        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        self._productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        """Devuelve una copia de la lista de productos."""
        return self._productos.copy()

    def obtener_categorias(self) -> set[str]:
        """Obtiene las categorías únicas mediante un conjunto."""
        # SET: evita categorías duplicadas.
        return {
            producto.categoria
            for producto in self._productos
            if producto.categoria
        }

    # ---------------- USUARIOS ----------------

    def registrar_usuario(self, usuario: Usuario) -> bool:
        """Registra un usuario si su identificación no está repetida."""
        if self.buscar_usuario(usuario.identificacion) is not None:
            return False

        self._usuarios.append(usuario)
        return True

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        """Busca un usuario por identificación."""
        identificacion = identificacion.strip()

        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario

        return None

    def listar_usuarios(self) -> list[Usuario]:
        """Devuelve una copia de la lista de usuarios."""
        return self._usuarios.copy()
