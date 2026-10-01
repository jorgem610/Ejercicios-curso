"""
--------------------------- FUNCIONES ---------------------------
En este taller aprenderás a crear funciones en Python, desde las básicas hasta las que retornan valores, manejo de errores y excepciones, y su uso en clases.
"""


"""
--- Ejercicio 1: Función para Agregar Libros ---
Crea una función llamada `agregar_libro` que acepte dos parámetros, `titulo` y `autor`,
y que retorne un diccionario con el título y el autor del libro.
"""

# Escribe tu código aquí
def agregar_libro(titulo, autor):
    return {"titulo": titulo, "autor": autor}
# Prueba la función con algunos valores
libro1 = agregar_libro("Cien años de soledad", "Gabriel García Márquez")
libro2 = agregar_libro("Robinson Crusoe", "Daniel Defoe")
print(libro1)
print(libro2)
"""
--- Ejercicio 2: Función para Listar Libros ---
Crea una función llamada `listar_libros` que acepte una lista de diccionarios `libros` y 
que retorne una lista con los títulos de los libros.
"""

# Escribe tu código aquí
def listar_libros(libros):
    titulos= [];
    for libro in libros:
        titulos.append(libro["titulo"])
    return titulos

# Prueba la función con algunos valores
libros = [libro1, libro2]
print(listar_libros(libros))

"""
--- Ejercicio 3: Función para Buscar Libros ---
Crea una función llamada `buscar_libro` que acepte una lista de diccionarios `libros` y un `titulo` y 
que retorne el diccionario del libro que coincida con el título, o `None` si no se encuentra.
"""

# Escribe tu código aquí
def buscar_libro(libros, titulo):
    for libro in libros:
        if libro["titulo"] == titulo:
            return libro
    return None
# Prueba la función con algunos valores
print(buscar_libro(libros, "Robinson Crusoe"))
print(buscar_libro(libros, "adsadsads"))
"""
--- Ejercicio 4: Manejo de Errores ---
Crea una función llamada `quitar_libro` que acepte una lista de diccionarios `libros` y un `titulo` y 
que intente quitar el libro con el título especificado. Si no se encuentra el libro, maneja el error adecuadamente.
"""

# Escribe tu código aquí
def quitar_libro(libros, titulo):
    libro = buscar_libro(libros, titulo)
    try:
        libros.remove(libro)
        print(f"Libro '{titulo}' eliminado")
    except ValueError:
        print(f"El libro '{tiulo}' no existe en la lista")
# Prueba la función con algunos valores
quitar_libro(libros, "Robinson Crusoe")
print(listar_libros(libros))

"""
--- Ejercicio 5: Función que Retorna un Diccionario ---
Crea una función llamada `crear_inventario` que acepte una lista de diccionarios `libros` y 
que retorne un diccionario con la cantidad de libros por autor.
"""

# Escribe tu código aquí
def crear_inventario(libros):
    inventario = {}
    for libro in libros:
        autor = libro["autor"]
        if autor in inventario:
            inventario[autor] += 1
        else:
            inventario[autor] = 1
    return inventario
# Prueba la función con algunos valores
print(crear_inventario([libro1, libro2]))

"""
--- Ejercicio 6: Función que Retorna una Lista ---
Crea una función llamada `libros_por_autor` que acepte una lista de diccionarios `libros` y un `autor` y 
que retorne una lista con los títulos de los libros escritos por el autor especificado.
"""

# Escribe tu código aquí
def libros_por_autor(libros, autor):
    resultado = []
    for libro in libros:
        if libro["autor"] == autor:
            resultado.append(libro["titulo"])
    return resultado
# Prueba la función con algunos valores
print(libros_por_autor([libro1, libro2], "George Orwell"))

"""
--- Ejercicio 7: Función que Retorna un Booleano ---
Crea una función llamada `existe_libro` que acepte una lista de diccionarios `libros` y un `titulo` y 
que retorne `True` si el libro existe en la lista, y `False` en caso contrario.
"""

# Escribe tu código aquí
def existe_libro(libros, titulo):
    return buscar_libro(libros, titulo) is not None
# Prueba la función con algunos valores
print(existe_libro([libro1, libro2], "Robinson Crusoe"))
