
# Esta es la estructura de almacenamiento principal de mi proyecto
# Cada serie es un diccionario con 4 claves: titulo, genero, estado y nota
series = []


# A partir de aquí voy a definir las funciones para insertar, buscar, modificar, borrar y listar.

#Esta función pide los datos por teclado y los añade a la lista
def insertar_elemento(datos)

    print("\n**** AÑADIR NUEVA SERIE ****")

    titulo = input("Título de la serie: ").strip()
    while titulo == "":
        print("Error: El título no puede estar vacío.")
        titulo = input("Título de la serie: ").strip()
    
    genero = input("Género (Ej: Anime, Comedia, Fantasía, Terror): ").strip()
    if genero == "":
        genero = "Sin especificar"

    estado = input("Estado (Pendiente / Viendo / Completada): ").strip()
    if estado = ""
        estado = "Pendiente"

    while True
        try:
            nota = int(input("Nota del 1 al 10 (0 si aún no la has visto): "))
            if nota >= 0 and nota <= 10:
                break
            else:
                print("Error: Debes introducir un número entero entre 0 y 10.")

    nueva_serie = {
        "titulo": titulo,
        "genero": genero,
        "estado": estado,
        "nota": nota,
    }
    datos.append(nueva_serie)
    print(f"Serie '{titulo}' añadida con éxito.")

# Esta función busca una serie por su título, la devuelve en caso de que exista
def buscar_elemento(datos):

    print("\n**** BUSCAR SERIE ****")
    criterio = input("Introduce el título de la serie a buscar: ").strip().lower() # Lo pongo a minúsculas para que las mayúsculas no afecten en la búsqueda

    for serie in datos:
        if serie["titulo"].lower() == criterio:
            print(
                f"Encontrada -> Título: {serie['titulo']} | "
                f"Género: {serie['genero']} | Estado: {serie['estado']} | "
                f"Nota: {serie['nota']}/10"
            )
            return serie

    print("No se encontró ninguna serie con ese título.")
    return None



# Este va a ser el menú principal, el cual se mostrará hasta que el usuario elija "Salir"
def ejecutar_menu():

    while True:
        print("\n==============================")
        print("   GESTOR DE SERIES (MENÚ)")
        print("==============================")
        print("1. Añadir elemento")
        print("2. Buscar elemento")
        print("3. Modificar elemento")
        print("4. Eliminar elemento")
        print("5. Mostrar todos")
        print("6. Salir")

        opcion = input("Elige una opción (1-6): ").strip()

        if opcion == "1":
            insertar_elemento(series)
        else:
            print("Opción no válida. Escribe un número del 1 al 6.")

ejecutar_menu()
