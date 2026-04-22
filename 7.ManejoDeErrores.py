try:
    numero = int(input("Dame un número: "))
    resultado = 10 / numero
    print(f"Resultado: {resultado}")
except ValueError:
    print("Eso no era un número" )  # Si el usuario escribe letras
except ZeroDivisionError:
    print("No se puede dividir por cero") # si el usuario pone 0