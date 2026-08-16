def saludo(nombre):
    return f"Hola, {nombre}"

def suma(a, b):
    return a+b

nombre = input().strip()
a, b = map(int, input(). split())
print(saludo(nombre))
print(suma(a, b))
