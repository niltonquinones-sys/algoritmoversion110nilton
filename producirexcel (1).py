import pandas as pd
import random
import datetime
import calendar



def fecha_aleatoria(mes):
    
    ultimo_dia = calendar.monthrange(2024, mes)[1]

  #  dias = 28 
  #  if mes != 2 :
   #     dias =30
    inicio = datetime.date(2024, mes, 1)
    fin = datetime.date(2024, mes, ultimo_dia)
    delta = (fin - inicio).days
    return inicio + datetime.timedelta(days=random.randint(0, delta))

def generar_excel(mesabrindar,nombrecarpeta):

    departamentos = ["Lima", "Arequipa", "Cusco", "Trujillo", "Piura", "Iquitos", "Chiclayo", "Tacna", "Puno", "Ayacucho"]
    laboratorios = ["Lab Clínico A", "Lab Clínico B", "Lab Clínico C", "Lab Clínico D", "Lab Clínico E"]
    medicamentos = [
        "Paracetamol", "Ibuprofeno", "Amoxicilina", "Diclofenaco", "Aspirina", "Omeprazol", "Metformina",
        "Losartán", "Atorvastatina", "Loratadina", "Clorfenamina", "Naproxeno", "Salbutamol", "Dexametasona"
    ]
    sucursales = ["Sucursal1", "Sucursal2", "Sucursal3", "Sucursal4"]
    categorias = ["Analgésico", "Antibiótico", "Antihistamínico", "Antiácido", "Hipoglucemiante"]
    presentaciones = ["Tabletas", "Jarabe", "Inyectable", "Cápsulas", "Suspensión"]
    requiere_receta = ["Sí", "No"]
    vendedores = ["Juan Pérez", "María García", "Carlos Fernández", "Ana López"]
    metodos_pago = ["Efectivo", "Tarjeta", "Seguro"]
    clientes = ["Cliente Frecuente", "Nuevo Cliente", "Cliente VIP", "Sin Registro"]

    # Número de registros
    num_registros = 1000

    # Generar datos
    registros = []
    for i in range(num_registros):
        fecha = fecha_aleatoria(mesabrindar)
        departamento = random.choice(departamentos)
        sucursal = random.choice(sucursales)
        medicamento = random.choice(medicamentos)
        laboratorio = random.choice(laboratorios)
        cantidad = random.randint(1, 10)
        precio_unitario = round(random.uniform(5, 100), 2)
        total = round(cantidad * precio_unitario, 2)
        categoria = random.choice(categorias)
        presentacion = random.choice(presentaciones)
        receta = random.choice(requiere_receta)
        vendedor = random.choice(vendedores)
        hora_venta = f"{random.randint(8, 22)}:{random.randint(0, 59):02d}"
        metodo_pago = random.choice(metodos_pago)
        descuento = round(random.uniform(0, 10), 2) if random.random() < 0.3 else 0  # 30% chance de descuento
        cliente = random.choice(clientes)

        registros.append([
            i + 1, fecha.strftime("%Y-%m-%d"), departamento, sucursal, medicamento, laboratorio, cantidad, precio_unitario, total,
            categoria, presentacion, receta, vendedor, hora_venta, metodo_pago, descuento, cliente
        ])

    # Crear DataFrame con las nuevas columnas
    df = pd.DataFrame(registros, columns=[
        "ID", "Fecha Venta", "Departamento", "Sucursal", "Medicamento", "Laboratorio", "Cantidad Vendida", "Precio Unitario", "Total Venta",
        "Categoría", "Presentación", "Requiere Receta", "Vendedor", "Hora Venta", "Método de Pago", "Descuento", "Cliente"
    ])

    # Guardar en un archivo Excel
    nombre_archivo = nombrecarpeta + "/reporte_ventas_medicamentos-resultante_"+str(mesabrindar) +".xlsx"
    df.to_excel(nombre_archivo, index=False)

    print(f"Reporte generado: {nombre_archivo}")


#mes= 2

#generar_excel(mes)


#llamar a la funcion 
'''FUNCIONA:
namefolder = "Carpeta1"
for mesabrindar in range(1,5):
    generar_excel(mesabrindar,namefolder)

namefolder = "Carpeta2"
for mesabrindar in range(5,9):
    generar_excel(mesabrindar,namefolder)


namefolder = "Carpeta3"
for mesabrindar in range(9,13):
    generar_excel(mesabrindar,namefolder)

'''

aux = 1
for i in range(1, 4):  
    namefolder= "Carpeta" + str(i)
    x = i * 4 + 1
    for mesabrindar in range(aux,x):
        generar_excel(mesabrindar,namefolder)
    aux = x

''' FUNCIONA: 

for i, start_month in enumerate(range(1, 13, 4), start=1):
    namefolder = f"Carpeta{i}"
    for mesabrindar in range(start_month, start_month + 4):
        generar_excel(mesabrindar, namefolder)
'''
