from manager import add_item, list_items, search_item, edit_item, delete_item
from storage import load_data, save_data

def main_menu():
    print("\n===== Administrador de Colección =====")
    print("1. Añadir un Nuevo Elemento")
    print("2. Ver Todos los Elementos")
    print("3. Buscar un Elemento")
    print("4. Editar un Elemento")
    print("5. Eliminar un Elemento")
    print("6. Salir")

def add_menu(data):
    print("\n--- Añadir un Nuevo Elemento ---")
    print("1. Libro")
    print("2. Película")
    print("3. Música")
    print("4. Volver")

    option = input("Seleccione opción: ")

    if option == "1":
        add_item(data, "Libro")
    elif option == "2":
        add_item(data, "Película")
    elif option == "3":
        add_item(data, "Música")

def main():
    data = load_data()

    while True:
        main_menu()
        option = input("Seleccione opción: ")

        if option == "1":
            add_menu(data)
            save_data(data)
        elif option == "2":
            list_items(data)
        elif option == "3":
            search_item(data)
        elif option == "4":
            edit_item(data)
            save_data(data)
        elif option == "5":
            delete_item(data)
            save_data(data)
        elif option == "6":
            save_data(data)
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    main()