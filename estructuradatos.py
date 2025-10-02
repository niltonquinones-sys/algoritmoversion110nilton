# estructura de datos dinamicas ::> Lista

numeros = [10,20,30,30,40,89,36]

x = numeros.pop() #36   [10,30,30,40,89,40]
numeros.append(40)
numeros.remove(20)
numeros.append("jose")
numeros.append(True)

#valor = numeros[7]
cantidadelemento = numeros.__len__()
#print("la cantidad de elementos de la lista es : ",cantidad)

contador = 0

'''
while contador < cantidadelemento :
    #comienza ela lgoritmo
    print(numeros[contador])
    contador = contador + 1

'''

#print(" el valor rescatado del indice 7 es: ",valor)
#numeros.sort()
#print(numeros)
#print("el ultimo numero rescatado es: ",x)

# =============== listas =========

colores = ("rojo","verde",2, "azul", "rojo")

coincidencias = colores.count("rojo") 

#print("el numero de coincidencias es: ", coincidencias)

coordenadas =(-10544545545, -456456456)


# ========= Conjuntos 


A = {1,2,3,3,2,3,3,3,3}
B = {3,4,5}

A.add(6)
A.remove(2)

#print(A)

print("Union ", A.union(B))
print("interseccion ", A.intersection(B))
print(" difierencia ", A.difference(B))





