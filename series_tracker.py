
# Esta es la estructura de almacenamiento principal de mi proyecto
# Cada serie es un diccionario con 4 claves: titulo, genero, estado y nota
series = []


# A partir de aquí voy a definir las funciones para insertar, buscar, modificar, borrar y listar.

# Esta función pide los datos por teclado y los añade a la lista
def insertar_elemento(datos):

    print("\n**** AÑADIR NUEVA SERIE ****")

    titulo = input("Título de la serie: ").strip()
    while titulo == "":
        print("Error: El título no puede estar vacío.")
        titulo = input("Título de la serie: ").strip()
    
    genero = input("Género (Ej: Anime, Comedia, Fantasía, Terror): ").strip()
    if genero == "":
        genero = "Sin especificar"

    estado = input("Estado (Pendiente / Viendo / Completada): ").strip()
    if estado == "":
        estado = "Pendiente"

    while True:
        try:
            nota = int(input("Nota del 1 al 10 (0 si aún no la has visto): "))
            if nota >= 0 and nota <= 10:
                break
            else:
                print("Error: Debes introducir un número entero entre 0 y 10.")
        except ValueError:
            print("Error: Debes introducir un número entero válido.")
        
    nueva_serie = {
        "titulo": titulo,
        "genero": genero,
        "estado": estado,
        "nota": nota
    }
    datos.append(nueva_serie)
    print(f"Serie '{titulo}' añadida con éxito.")


# Esta función busca una serie por su título, la devuelve en caso de que exista
def buscar_elemento(datos):

    print("\n**** BUSCAR SERIE ****")
    criterio = input("Introduce el título de la serie a buscar: ").strip().lower() # Lo pongo a minúscula para que las mayus no afecten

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


# Esta función busca una serie por su título y permite modificar estado y nota
def modificar_elemento(datos):

    print("\n**** MODIFICAR SERIE ****")
    titulo_modificacion = input("Título de la serie que quieres modificar: ").strip().lower()

    # Este for recorre las series y cuando encuentra el título que coincide procede con las modificaciones
    # Si la serie no existe, devuelve un mensaje y no entra en el if
    for serie in datos:
        if serie["titulo"].lower() == titulo_modificacion:
            print(f"Datos actuales -> Estado: {serie['estado']} | Nota: {serie['nota']}/10")

            nuevo_estado = input("Nuevo estado (Pendiente / Viendo / Completada): ").strip()
            if nuevo_estado != "":
                serie["estado"] = nuevo_estado
            
            # Ahora hago otro try except para controlar errores con la nota
            try:
                nueva_nota = int(input("Nueva nota (0 a 10): "))
                if nueva_nota >= 0 and nueva_nota <= 10:
                    serie["nota"] = nueva_nota
                else:
                    print("Aviso: Nota fuera de rango (0-10). Se mantiene la anterior.")
            except ValueError:
                print("Error: No has introducido un número entero. Se mantiene la nota anterior.")

            print("Serie actualizada correctamente.")
            return

    print("No existe ninguna serie con ese título.")


# Esta función busca la serie que queramos por su título y la elimina de la lista, si no existe devuelve un mensaje
def eliminar_elemento(datos):

    print("\n**** ELIMINAR SERIE ****")
    titulo_borrar = input("Título de la serie a eliminar: ").strip().lower()

    for serie in datos:
        if serie["titulo"].lower() == titulo_borrar:
            datos.remove(serie)
            print(f"Serie '{serie['titulo']}' eliminada correctamente.")
            return
            
    print("Error: No se puede eliminar porque esa serie no existe en la lista.")


def mostrar_todos(datos):

    print("\n**** LISTADO DE TODAS LAS SERIES ****")
    if len(datos) == 0:
        print("Todavía no hay series guardadas.")
        return
    
    i = 1
    for serie in datos:
        print(
            f"{i}. {serie['titulo']} | Género: {serie['genero']} | "
            f"Estado: {serie['estado']} | Nota: {serie['nota']}/10"
        )
        i += 1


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
        elif opcion == "2":
            buscar_elemento(series)
        elif opcion == "3":
            modificar_elemento(series) 
        elif opcion == "4":
            eliminar_elemento(series) 
        elif opcion == "5":
            mostrar_todos(series)
        elif opcion == "6":
            print("Saliendo del programa. :D ")
            break
        else:
            print("Opción no válida. Escribe un número del 1 al 6.")

if __name__ == "__main__":
    ejecutar_menu()
