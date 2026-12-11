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

def unidades_area(equipos, mantenimiento, area):
    total=0
    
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
    while opcion:
        mostrar_menu()
        opcion = leer_opcion()
        try:
            opcion= int(input("ingrese una opcion. "))
            if opcion == 1:
                print("1")
        except ValueError:
            print(" ingrese un numero entero. ")

menu()