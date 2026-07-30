def mostrar_menu():
    """Muestra el menú con las opciones a elegir."""

    print("=" * 15, "GESTOR DE TAREAS", "=" * 15, "\n")

    for clave, valor in opciones_menu.items():
        print(f"{clave}.- {valor}.")
    return 

def validar_entrada_menu():
    """Valida que el número ingresado sea el correcto."""
    while True:
        try: 
            opcion = int(input("\nSelecciona una opción del menú: "))
            return opcion
            
        except ValueError:
            print("Debes ingresar un número válido.")

def validar_salida(mensaje):
    """Valida el valor de la pregunta de salida de las funciones."""

    while True:
        
        try:
            respuesta = input(f"Deseas {mensaje} otra tarea? s/n: ").strip().lower()
            str(respuesta)
            if len(respuesta) > 1:
                print("\nDebes ingresar 's' o 'n'\n")
            else:
                return respuesta
        except ValueError:
            print("\nDebes ingresar 's' o 'n'.\n")

def cargar_tareas():
    """Carga el contenido del archivo tareas.txt"""

    with open("tareas.txt", "r") as tareas:
        lista_tareas = tareas.read().strip().split("\n")
        if "" in lista_tareas:
            lista_tareas.remove("")
        return lista_tareas

def agregar_tarea():
    """Agrega tareas nuevas a la lista de tareas del archivo tareas.txt"""
    print("=" * 15, "Agregando tareas", "=" *15)
    while True:
        lista_tareas = cargar_tareas()
        nueva_tarea = input("\nEscribe la tarea que deseas agregar: ").strip()

        if not nueva_tarea:
            print("\nEscribe una tarea válida.")
        elif nueva_tarea not in lista_tareas:
            with open("tareas.txt", "a") as tareas: 
                tareas.write(f"\n{nueva_tarea}")
                print("Tarea agregada con éxito.\n")        
                respuesta = validar_salida("agregar")
                if respuesta == "n":
                    break
        else:
            print(f"\nLa tarea {nueva_tarea} ya está registrada")
            respuesta = validar_salida("agregar")
            if respuesta == "n":
                break
            
def mostrar_tarea(lista_tareas):
    """Muestra en pantalla las tareas guardadas en el archivo tareas.txt"""

    print("=" * 15, "Tareas por realizar.", "=" * 15)

    if not lista_tareas:
        print("\nNo existen tareas por realizar")
        return 
    
    for index, tarea in enumerate(lista_tareas):
        print(f"{index + 1}.- {tarea}")
    return

def eliminar_tarea(lista_tareas):
    """Elimina una tarea del archivo tareas.txt"""
    
    while True:
        print()
        print("=" * 15, "Eliminar Tarea", "=" * 15)
        print()
        if not lista_tareas:
            print("\nNo hay ninguna tarea por realizar.")
            return
        
        for index, tarea in enumerate(lista_tareas):
            print(f"{index + 1}.- {tarea}")
    
        try:
            index_tarea = int(input("\nEscribe el número de tarea a eliminar: "))
            if index_tarea > len(lista_tareas):
                print("\nNo existe ese número de tarea.")
            else:
                lista_tareas.pop(index_tarea-1)
                lista_tareas = "\n".join(lista_tareas)
                with open("tareas.txt", "w") as tareas:
                    tareas.write(lista_tareas)
                    print("\nLa tarea se elimino con éxito.")
                    lista_tareas = lista_tareas.split("\n")
                respuesta = validar_salida("eliminar")
                if respuesta == "n":
                    break    
                
  
        except ValueError:
            print("\nDebes escribir el número de la tarea.")


opciones_menu = {
                1 : "Agregar tarea",
                2 : "Mostrar tareas",
                3 : "Eliminar tarea",
                4 : "Salir"
}

def main():
    """Función que inicia el programa de gestor de proyectos."""

    while True:

        lista_tareas = cargar_tareas()
        mostrar_menu()
        opcion = validar_entrada_menu()

        if opciones_menu[opcion] == "Agregar tarea":
            agregar_tarea()
        
        elif opciones_menu[opcion] == "Mostrar tareas":
            mostrar_tarea(lista_tareas)
        
        elif opciones_menu[opcion] == "Eliminar tarea":
            eliminar_tarea(lista_tareas)
        
        elif opciones_menu[opcion] == "Salir":
            print("\nSaliendo del programa.\n")
            break

if __name__ == "__main__":
    main()
