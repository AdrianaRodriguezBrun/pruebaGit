matriz = [[1, 5, 1], # indice 0
          [2, 1, 2], # indice 1
          [3, 0, 1], # indice 2
          [1, 4, 4]] # indice 3

matriz[0].append(sum(matriz[0]))
matriz[1].append(sum(matriz[1])) 
matriz[2].append(sum(matriz[2]))                   
matriz[3].append(sum(matriz[3])) 
print(matriz)

'''''
#ejercicio de listas
lista = [29, -5, -12, 17, 5, 24, 5, 12, 23, 16, 12, 5, -12, 17]
#Borrar elementos duplicados
#Ordenar la lista de mayor a menor
#realizar la suma de todos los numeros que quedan
#anadir como primer elemento de la lista la suma realizada
#comprobar q la suma de todos los numeros a partir del segundo concuerda con el primer numero de la lista
'''''

lista = [29, -5, -12, 17, 5, 24, 5, 12, 23, 16, 12, 5, -12, 17]

lista1 = lista[ : ]
print (lista1)
sin_duplicados = list(set(lista1))
print(sin_duplicados) 

ordenada = sorted(lista1, reverse=True)
print("ordenada de mayor a menor:",ordenada)

total= sum(lista)
print(sum(lista))

total_sin_duplicados = sum(sin_duplicados)
print(total_sin_duplicados)

total = sum(sin_duplicados)     
lista1.insert(0, total)
print("lista con la suma el inicio", lista1)


resultado = 20 % 3
print (resultado)