print("Hola mundo")
print("Hola")

una_variable = 5  # = Es el operador ASIGNACION
# int() - Nro enteros
# float() - Nro Flotantes 5.20, 10.50
# str() - "Hola mundo" / 'Hola mundo'
# bool() - False / True
None # NADA null
una_string = "Hola mundo"
otra_string = 'Hola mundo'
print(una_string, otra_string)

# snake_case - Es la forma de escribir los nombres de las variables, funciones, etc.
un_numero = "10"  # La forma de convertir datos a otro tipo es usando int(dato) - float(dato) - etc. bool(dato)
print(type(int(un_numero)))
# int(un_numero) - Convierte un_numero a int (Nro Entero)
# type(un_numero) - Esto devuelve una string diciendonos el TIPO DE DATO.
print(10) # Muestra lo que le paso entre parentesis en la terminal.
dato = input("Ingrese un numero por consola: ") # TODO lo que ingrese por input siempre va hacer STR
# dato = "50"
print("La mitad del numero es: ", int(dato) // 2) # <class 'int'> // 2
# f-strings
print(f"La mitad del numero es: