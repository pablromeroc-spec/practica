def MostrarMenu():
    print("\n==== MENU PRINCIPAL ====")
    print("1. Unidades por tipo de arreglo")
    print("2. Búsqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arreglo")
    print("6. Salir")
def LeerOpcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion del (1-6): "))
            if opcion >= 1 and opcion <=6:
                return opcion 
            else:
                print("Debe ingresar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")

def unidades_tipo(tipo_buscado, dict_arreglos, dict_bodega): 
    total_unidades = 0 
    

    for codigo in dict_arreglos: 
        tipo_actual = dict_arreglos[codigo][1] 
        

        if tipo_actual.lower() == tipo_buscado.lower(): 
            unidades_en_bodega = dict_bodega[codigo][1] 
            total_unidades += unidades_en_bodega 
            
    print(f"\nEl total de unidades disponibles es: {total_unidades}") 


arreglos = { 
    'FLO1': ['Ramo Primavera', 'ramo', 'rosado', 'M', True, 'primaveral'], 
    'FLO2': ['Caja Elegante', 'caja', 'blanco', 'L', True, 'todo año'], 
    'FLO3': ['Ramo Solar', 'ramo', 'amarillo', 'S', False, 'verano'], 
    'FLO4': ['Centro Mesa', 'centro', 'rojo', 'M', True, 'todo año'],
    'FLO5': ['Ramo Bosque', 'ramo', 'verde', 'L', False, 'otoño'], 
    'FLO6': ['Caja Noche', 'caja', 'morado', 'M', True, 'invierno'] 
} 

bodega = { 
    'FLO1': [15990, 81],
    'FLO2': [29990, 31],
    'FLO3': [9990, 12],
    'FLO4': [24990, 5], 
    'FLO5': [19990, 0], 
    'FLO6': [22990, 6] 
}


while True:
    MostrarMenu()
    escogida = LeerOpcion()
    if escogida == 1:
        nombre = input("Ingresa el tipo de arreglo que quieres buscar: ")
        unidades_tipo(nombre, arreglos, bodega)