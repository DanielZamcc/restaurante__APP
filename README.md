# restaurante_app

**Estudiante:** CRISTOFER DANIEL ZAMBRANO VALDERRAMO  
**Asignatura:** Programación Orientada a Objetos  
**Semana:** 9  

## Descripción

`restaurante_app` es un sistema desarrollado en Python para administrar de manera básica los productos y los usuarios de un restaurante. El proyecto mantiene una organización modular separando las entidades, la lógica del servicio y la interacción por consola.

Durante la Semana 9 se incorporan estructuras de datos de Python para resolver necesidades reales del programa: listas, tuplas, diccionarios y conjuntos.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
├── main.py
└── README.md
```

## Responsabilidad de los componentes

- `modelos/producto.py`: contiene la clase `Producto`, que maneja código, nombre, categoría y precio.
- `modelos/usuario.py`: contiene la clase `Usuario`, que maneja identificación, nombre y correo.
- `servicios/restaurante.py`: contiene la clase `Restaurante`, encargada de registrar, buscar, actualizar, eliminar y listar productos, además de registrar y listar usuarios.
- `main.py`: contiene el menú interactivo y coordina las operaciones por consola.
- `README.md`: documenta el funcionamiento y la organización del proyecto.

## Uso de estructuras de datos

### Listas (`list`)

Se utilizan dos listas dentro de la clase `Restaurante`: una para productos y otra para usuarios. Estas colecciones son dinámicas porque permiten agregar y eliminar objetos durante la ejecución.

### Tupla (`tuple`)

En `main.py` se utiliza la tupla `OPCIONES_MENU` para guardar las opciones del menú principal. Se usa una tupla porque estas opciones deben permanecer estables durante la ejecución del programa.

### Diccionario (`dict`)

Se utiliza el diccionario `ACCIONES_MENU`, donde cada número del menú se relaciona con la función que debe ejecutarse. Esto evita utilizar una cadena extensa de condicionales.

### Conjunto (`set`)

El método `obtener_categorias()` utiliza un conjunto para recuperar las categorías de los productos sin mostrar valores repetidos.

## Funcionalidades

1. Registrar producto.
2. Buscar producto por código.
3. Actualizar producto.
4. Eliminar producto.
5. Listar productos.
6. Registrar usuario.
7. Listar usuarios.
8. Mostrar categorías únicas.
9. Salir del programa.

El sistema también evita códigos de productos duplicados e identificaciones de usuarios repetidas. Además, controla entradas incorrectas para impedir que el programa finalice inesperadamente.

## Ejecución

1. Tener Python 3 instalado.
2. Abrir una terminal en la carpeta `restaurante_app`.
3. Ejecutar:

```bash
python main.py
```

En algunos equipos también se puede utilizar:

```bash
py main.py
```

## Reflexión

Seleccionar correctamente una estructura de datos permite organizar la información de acuerdo con la necesidad del problema. En este proyecto, las listas son adecuadas para colecciones que cambian, la tupla conserva información estable, el diccionario facilita la relación entre una opción y una acción, y el conjunto permite eliminar datos repetidos. Utilizar cada estructura con una finalidad concreta ayuda a mantener el programa más ordenado, entendible y fácil de modificar.
"# restaurante_app9" 
