#examen
equipos = {
    "ME001": ["ecografo digital", "imagenologia", "siemens", "avanzado", True, "medtech"],
    "ME002": ["Monitor ecg", "cardiologia","philips", "intermedio", False, "cardiosup"],
    "ME003": ["Ventilador uci", "neumologia", "drager", "avanzando", True,"clinicpro"],
    "ME004": ["Tensiomentro digital", "medicina general", "omron", "basico",False,"Medbasic"],
    "ME005": ["Lampara quirurgica", "cirugia","trumpf", "avanzado", True, "SurgEquip"],
    "ME006": ["oximentro portatil", "medicina_general", "masimo","basico",False,"MEdbasic"]
}
mantenimiento ={
    "ME001": [250000,3],
    "ME002": [120000, 0],
    "ME003": [380000, 2],
    "ME004": [45000,8],
    "ME005": [290000,1],
    "ME006": [35000, 10]
}

def validar_nombre(nombre):
    if nombre.strip() != "":
        return True
    else:
        return False

def validar_area(area):
    if area.strip() != "":
        return True
    else:
        return False

def validar_marca(marca):
    if marca.strip() != "":
        return True
    else:
        return False

def validar_clasificacion(clasificacion):
    return clasificacion.lower().strip() == "basico" or clasificacion.lower().strip() =="intermedio" or clasificacion.lower().strip() =="avanzado"

def validar_requiere_calibracion(calibracion):
    return calibracion.lower().strip() =="s" or calibracion.lower().strip() =="n"

def validar_proveedor(proveedor):
    if proveedor.strip() != "":
        return True
    else:
        return False
    
def validar_costo_revision(costo_revision):
    if costo_revision >0:
        return True
    else:
        return False
    
def validar_unidades_disponibles(unidades_disponibles):
    if unidades_disponibles>=0:
        return True
    else:
        return False
def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        clave == codigo
        return True
    return False
def unidades_area(equipos, mantenimiento, area,):
    total=0
    for codigo in equipos:
        if equipos [codigo][1].lower() == area.lower():
            total+= mantenimiento[codigo][1]

    
def buscar_precio(equipos, mantenimiento, p_min, p_max):
    r=[]
    for codigo in mantenimiento:
        p_min =int(input("ingrese el rango de precio minimo. "))
        p_max= int(input("ingrese el rango de precio max. "))
        if p_min <=mantenimiento[codigo][0]<= p_max and mantenimiento [codigo][1]>0:
            r.append(mantenimiento[codigo][0]+"--"+codigo)
            r.sort()
    if len (r)== 0:
        print("no encontrado")
    for r in r:
        print(r)

def actualizar_precio(equipo):
    codigo = str(input("ingrese el codigo del equipo "))
    buscar_codigo(equipo)

def agregar_equipo(equipo):
    buscar_codigo(equipo)



def mostrar_menu():
    print("==== MENU PRINCIPAL ====")
    print("1. Unidades por area")
    print("2. Busqueda de equipos por rango de precio")
    print("3. Actualizar precio de equipo ")
    print("4. Agregar equipo")
    print("5. Eliminar equipo")
    print("6. Salir")
    print("========================")

def leer_opcion():
    numero = 0
    while numero:
        try:
            numero = int(input("Seleccione una opcion. "))
            if numero < 1 or numero >6:
                print("ingrege un numero del 1 al 6. ")
        except ValueError:
            print(" ingrese un numero entero. ")
    

def menu():
    opcion =0
    while opcion !=6 :
        mostrar_menu()
        opcion = leer_opcion()
        try:
            opcion= int(input("ingrese una opcion. "))
            if opcion == 1:
                print("1")
            elif opcion ==2:
                buscar_precio()
            elif opcion ==3:
                actualizar_precio()
            elif opcion ==4:
                agregar_equipo()
            elif opcion ==5:
                eliminar_equipo()
            
        except ValueError:
            print(" ingrese un numero entero. ")
    print (" Programa finalizado. ")

menu()