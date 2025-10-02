
#algoritmo de maquina 
# ingresar la edad 
# evaluamos si es mayor de edad ingresa , si es menor de edad no ingresa 
#  input :: aforoMaximo
# input :: limiteAlertarPersonas
# contando la cantidad de personas 

aforoMaximo = int(input("ingrese aforo maximo establecido"))
limiteAlertarPersonas = int(input("ingrese limite de personas"))
contador = 0
personaIngresadas = 0
while contador < aforoMaximo:
    edad = int(input("ingrese la edad"))
    if personaIngresadas == limiteAlertarPersonas :
        print("emitir la alerta")
        break
    if edad > 18 :
        print("ingreso")
        personaIngresadas = personaIngresadas + 1
    else :
        print("no puede ingresar")
    contador=contador+1

print("Fin del algoritmo")
