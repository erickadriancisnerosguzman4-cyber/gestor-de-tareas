import tareas
def menu():
    while True:
        try:
            print("=== GESTOR DE TAREAS ===")
            print("1. Guardar tareas. ")
            print("2. Mostrar tareas. ")
            print("3, Buscar tareas. ")
            print("4. Completar tareas. ")
            print("5. Salir. ")
            opcion = int(input("Elige la opción a continuación: "))
            if opcion in [1, 2, 3, 4, 5]: 
                return opcion 
            else: 
                print("Opcion no valida")
        except ValueError: 
            print("Opcion invalida, vuelve a escribir. ")
while True: 
    opcion = menu()
    if opcion == 1: 
        tareas.guardar_tareas()
    elif opcion == 2: 
        tareas.mostrar_tareas()
    elif opcion == 3:
        tareas.buscar_tareas()
    elif opcion == 4: 
        tareas.completar_tareas()
    elif opcion == 5:
        print("Has salido, Adiós!!!")
        break