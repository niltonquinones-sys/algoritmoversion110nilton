x = 3
y = 8

def prendertelevision():
    print("se prendio el televisor")
    restablecercanal()
    audiotv()
    print("ya se esta viendo la imagen")

z = x + y     
def audiotv():
    print("se restablece audio")
    print("se emite audio")
    
def cambiarcanales():
    print("se cambia de canal")
    
def restablecercanal():
    print("se restablece el canal que se estuvo viendo")
    print("se restablecio")
    
print("fin de algoritmo")
prendertelevision() 

def sumarTresNumeros(x,y,num3):
    resultado2 = sumarDosNumeros(x,y)
    resultado = resultado2 + num3
    print("el resultado es ",resultado)



def sumarDosNumeros(num1,num2):
    resultado = num1 + num2
    print("el resultado es ",resultado)
    return resultado
    


#sumarDosNumeros(5,10)
sumarTresNumeros(14,5,6)
print("fin de programa")