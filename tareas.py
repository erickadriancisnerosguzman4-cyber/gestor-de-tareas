def guardar_tareas(): 
    while True: 
        tarea = input("Agrega una tarea al Gestor de Tareas: ")
        with open("tareas.txt", "a") as archivo: 
            archivo.write(tarea + "\n")
        opcion = input("Desea seguir agregando tareas? (s/n): ")
        if opcion == "n": 
            print("No se agregaran mas tareas. ")
            break 
def mostrar_tareas():
    try: 
        with open("tareas.txt", "r") as archivo:
            tareas = archivo.readlines()
        for i in range(len(tareas)):
            print(i + 1, tareas[i].strip())
    except FileNotFoundError:
        print("No hay tareas para mostrar.")
def completar_tareas():
    try: 
        with open("tareas.txt", "r") as archivo:
            tareas = archivo.readlines()  
        for i in range(len(tareas)):      
            print(i + 1, tareas[i].strip()) 
        opcion = int(input("Que tarea desea completar? (poner numero inicial para completar): "))
        opcion -= 1
    except FileNotFoundError:
        print("No hay tareas para completar.")
    tareas.pop(opcion)
    with open("tareas.txt", "w") as archivo: 
        for tarea in tareas: 
            archivo.write(tarea)
def buscar_tareas(): 
    with open("tareas.txt", "r") as archivo:
        tareas = archivo.readlines()
    while True:
        encontrado = False
        busqueda = input("¿Qué tarea desea buscar?: ")

        for tarea in tareas:
            if busqueda.lower() in tarea.lower():
                encontrado = True
                print(tarea.strip())

        if not encontrado:
            print("No se ha encontrado ningún resultado")

        opcion = input("¿Quieres seguir buscando? (s/n): ")

        while opcion not in ["n", "s"]:
            opcion = input("Opción inválida. Ingresa s o n: ")

        if opcion == "n":
            break

