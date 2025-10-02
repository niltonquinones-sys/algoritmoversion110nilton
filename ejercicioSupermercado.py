# crear una lista que represente un carrito de compras con varios products

carrito2 =[]
carritoJuan = []
carritoMiguel =[]
carritoPedro=[]

cantidades_carrito2 =[]
cantidades_carritoJuan =[]
cantidades_carritoMiguel =[]
cantidades_carritoPedro=[]


# ingresar arroz , fideos , aceite , azucar , fideos , fideos cabello de angel, 1 kl de papa

def agregar_producto_alcarrito(carrito,producto,cantidades):
    cantidadelemento = carrito.__len__()
    i = 0
    indiceActual =0
    banderaProductoRepetido = False
    # si hay valores , busca y si lo encuetras el producto repetido
    # extrae el indice en donde se encuentra el producto 
    # y con ese indice andate a la estrucutra de cantidades y sumale uno a ese valor
    while i < cantidadelemento:
        if carrito[i] == producto:
            #elemento repetido
            indiceActual = i
            banderaProductoRepetido = True
            break
        i = i + 1
    # si hay conhincidencia no necesito ejecutar la linea 31 y 32
    if banderaProductoRepetido :
        #y con ese indice andate a la estructura de cantidades y sumale uno a ese valor
        valor = cantidades[indiceActual]
        valor = valor + 1
        cantidades[indiceActual] = valor
    else:    
        carrito.append(producto)
        cantidades.append(1)
    

agregar_producto_alcarrito(carrito2,"fideos",cantidades_carrito2)
agregar_producto_alcarrito(carrito2,"arroz",cantidades_carrito2)
agregar_producto_alcarrito(carrito2,"fideos",cantidades_carrito2)
agregar_producto_alcarrito(carrito2,"aceite",cantidades_carrito2)
agregar_producto_alcarrito(carrito2,"azucar",cantidades_carrito2)


def listar_carrito(carrito,cantidad):
    cantidadelemento = carrito.__len__()
    i = 0
    while i < cantidadelemento:
        enunciado = carrito[i] + " tiene como cantidad :" + str(cantidad[i])
        print(enunciado)
        i = i + 1


listar_carrito(carrito2,cantidades_carrito2)



'''
agregar_producto_alcarrito(carritoJuan,"cafe ")
agregar_producto_alcarrito(carritoMiguel,"cafe instantaneo")
agregar_producto_alcarrito(carritoPedro,"cocoa ")
agregar_producto_alcarrito(carritoMiguel,"cafe para pasar")
 


listar_carrito(carritoMiguel)
listar_carrito(carritoPedro)
'''  

# dar caracteristicas a un producto