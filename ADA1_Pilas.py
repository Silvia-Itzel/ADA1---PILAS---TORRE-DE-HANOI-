class Pila:
    def __init__(self):
        self.items = []
    
    def esta_vacia(self):
        return len(self.items) == 0
    
    def apilar(self, item):
        self.items.append(item)
    
    def desapilar(self):
        if not self.esta_vacia():
            return self.items.pop()
    
    def __str__(self):
        return str(self.items)

def evaluar_posfija(expresion):
    pila = Pila()
    print(f"\nEvaluando expresión POSFIJA: {expresion}")
    for token in expresion.split():
        if token.isdigit():
            pila.apilar(int(token))
            print(f"Se apila {token} Pila: {pila}")
        else:
            b = pila.desapilar()
            a = pila.desapilar()
            if token == '+': pila.apilar(a + b)
            elif token == '-': pila.apilar(a - b)
            elif token == '*': pila.apilar(a * b)
            elif token == '/': pila.apilar(a / b)
            print(f"Se aplica {a} {token} {b} Pila: {pila}")
    return pila.desapilar()

def evaluar_prefija(expresion):
    pila = Pila()
    print(f"\nEvaluando expresión PREFIJA: {expresion}")
    for token in expresion.split()[::-1]:  
        if token.isdigit():
            pila.apilar(int(token))
            print(f"Se apila {token} Pila: {pila}")
        else:
            a = pila.desapilar()
            b = pila.desapilar()
            if token == '+': pila.apilar(a + b)
            elif token == '-': pila.apilar(a - b)
            elif token == '*': pila.apilar(a * b)
            elif token == '/': pila.apilar(a / b)
            print(f"Se aplica {token} {a} {b} Pila: {pila}")
    return pila.desapilar()

#Ejemplos
print("Resultado POSFIJA:", evaluar_posfija("5 3 + 2 *"))   
print("Resultado PREFIJA:", evaluar_prefija("* + 5 3 2"))  
