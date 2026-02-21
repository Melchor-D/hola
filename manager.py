from utils import input_non_empty, input_rating

def add_item(data, tipo):
    print(f"\n--- Añadir {tipo} ---")
    title = input_non_empty("Título: ")
    author = input_non_empty("Autor / Director / Artista: ")
    genre = input_non_empty("Género: ")
    rating = input_rating()

    item = {
        "tipo": tipo,
        "titulo": title,
        "autor": author,
        "genero": genre,
        "rating": rating
    }

    data["items"].append(item)
    print("Elemento agregado correctamente")

def list_items(data):
    if not data["items"]:
        print("No hay elementos registrados")
        return

    for i, item in enumerate(data["items"], start=1):
        print(f"{i}. [{item['tipo']}] {item['titulo']} - {item['autor']} ({item['genero']}) | {item['rating']}")

def search_item(data):
    keyword = input("Buscar por título, autor o género: ").lower()
    found = False

    for item in data["items"]:
        if (keyword in item["titulo"].lower()
            or keyword in item["autor"].lower()
            or keyword in item["genero"].lower()):
            print(item)
            found = True

    if not found:
        print("No se encontraron resultados")

def edit_item(data):
    title = input("Título del elemento a editar: ").lower()

    for item in data["items"]:
        if item["titulo"].lower() == title:
            print("1. Editar Título")
            print("2. Editar Autor / Director / Artista")
            print("3. Editar Género")
            print("4. Editar Valoración")
            option = input("Seleccione opción: ")

            if option == "1":
                item["titulo"] = input_non_empty("Nuevo título: ")
            elif option == "2":
                item["autor"] = input_non_empty("Nuevo autor: ")
            elif option == "3":
                item["genero"] = input_non_empty("Nuevo género: ")
            elif option == "4":
                item["rating"] = input_rating()

            print("Elemento actualizado")
            return

    print("Elemento no encontrado")

def delete_item(data):
    title = input("Título a eliminar: ").lower()
    original_len = len(data["items"])

    data["items"] = [
        item for item in data["items"]
        if item["titulo"].lower() != title
    ]

    if len(data["items"]) < original_len:
        print("Elemento eliminado")
    else:
        print("Elemento no encontrado")