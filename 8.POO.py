class Perro: 
    def __init__(self, nombre):
        self.nombre = nombre
        
    def ladrar(self):
        return f"{self.nombre} dice ¡Guau!"
    
# Creo objetos (instancias) a partir del molde:
mi_perro = Perro("Rex")
tu_perro = Perro("Luna")

print(mi_perro.ladrar())    # "Rex dice ¡Guau!"
print(tu_perro.ladrar())    # "Luna dice ¡Guau!"
print(mi_perro.nombre)  # "Rex"