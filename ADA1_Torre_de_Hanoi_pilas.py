class Pila:
    def __init__(self, nombre):
        self.items = []
        self.nombre = nombre
    
    def esta_vacia(self):
        return len(self.items) == 0
    
    def apilar(self, item):
        self.items.append(item)
    
    def desapilar(self):
        if not self.esta_vacia():
            return self.items.pop()
    
    def __str__(self):
        return f"{self.nombre}: {self.items}"

def mover_discos(n, origen, destino, auxiliar):
    if n == 1:
        disco = origen.desapilar()
        destino.apilar(disco)
        print(f"Mover disco {disco} de {origen.nombre} a {destino.nombre}")
        mostrar_pilas(origen, auxiliar, destino)
    else:
        mover_discos(n-1, origen, auxiliar, destino)
        mover_discos(1, origen, destino, auxiliar)
        mover_discos(n-1, auxiliar, destino, origen)

def mostrar_pilas(origen, auxiliar, destino):
    print(origen)
    print(auxiliar)
    print(destino)
    print("-"*30)

origen = Pila("Origen")
auxiliar = Pila("Auxiliar")
destino = Pila("Destino")

for disco in [3, 2, 1]:
    origen.apilar(disco)

print("Estado inicial:")
mostrar_pilas(origen, auxiliar, destino)

# Resolver las Torres de Hanoi
mover_discos(3, origen, destino, auxiliar)

print("Estado final:")
mostrar_pilas(origen, auxiliar, destino)
