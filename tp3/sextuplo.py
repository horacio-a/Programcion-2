import sys

def mostrar(nombre, valor):
    print(f"Nombre:    {nombre}")
    print(f"Dirección: {id(valor)}")
    print(f"Valor:     {valor}")
    print(f"Tipo:      {type(valor).__name__}")
    print(f"Tamaño:    {sys.getsizeof(valor)} bytes")
    print("-" * 40)

dato = 42
mostrar("dato", dato)

dato = "Programación II"
mostrar("dato", dato)

