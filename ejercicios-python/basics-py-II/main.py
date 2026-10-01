import libreria

# Añade una colección de libros
biblioteca = []
biblioteca.append(libreria.agregar_libro("El quijote", "Miguel de Cervantes"))
biblioteca.append(libreria.agregar_libro("Fahrenheit 451", "Ray Bradbury"))
# Muestra la colección de libros creada
print(libreria.listar_libros(biblioteca))
# Busca un libro por el autor
print(libreria.libros_por_autor(biblioteca, "Miguel de Cervantes"))
# Verifica si un libro está disponible
print(libreria.existe_libro, "El quijote")