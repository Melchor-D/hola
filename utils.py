def input_non_empty(message):
    value = ""
    while value.strip() == "":
        value = input(message)
    return value

def input_rating():
    while True:
        try:
            rating = float(input("Valoración (0-10): "))
            if 0 <= rating <= 10:
                return rating
            else:
                print("Debe estar entre 0 y 10")
        except ValueError:
            print("Ingrese un número válido")