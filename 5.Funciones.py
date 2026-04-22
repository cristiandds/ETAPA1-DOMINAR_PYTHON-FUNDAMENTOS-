def saludar(nombre):    # Defino la función
    return f"Hola {nombre}"

mensaje = saludar("Ana")    # Llamo a la función
print(mensaje)  # "Hola Ana"

# Puedo llamalara muchas veces:
print(saludar("Luis"))  # Hola Luis
print(saludar("Carlos")) # Hola Carlos


