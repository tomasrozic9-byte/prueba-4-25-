
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================================")

def solicitar_opcion():
    try:
        opcion = int(input("Seleccione una opción (1-6): "))
        return opcion
    except ValueError:
        return 0

def validar_nombre(nombre):
    return bool(nombre and nombre.strip())

def validar_edad(edad_str):
    try:
        edad = int(edad_str)
        return edad > 0
    except ValueError:
        return False

def validar_nota(nota_str):
    try:
        nota = float(nota_str)
        return 1.0 <= nota <= 7.0
    except ValueError:
        return False

def agregar_estudiante(lista_estudiantes):
    nombre = input("Ingrese el nombre completo del estudiante: ")
    edad_input = input("Ingrese la edad del estudiante: ")
    nota_input = input("Ingrese la nota de la asignatura (1.0 - 7.0): ")

    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacío ni ser solo espacios en blanco.")
        return

    if not validar_edad(edad_input):
        print("Error: La edad debe ser un número entero mayor que cero.")
        return

    if not validar_nota(nota_input):
        print("Error: La nota debe ser un número decimal entre 1.0 y 7.0.")
        return

    nuevo_estudiante = {
        "nombre": nombre.strip(),
        "edad": int(edad_input),
        "nota": float(nota_input),
        "aprobado": False
    }
    lista_estudiantes.append(nuevo_estudiante)
    print(f"Estudiante '{nombre}' agregado exitosamente.")

def buscar_estudiante(lista_estudiantes, nombre_buscar):
    for i, estudiante in enumerate(lista_estudiantes):
        if estudiante["nombre"].lower() == nombre_buscar.strip().lower():
            return i
    return -1

def eliminar_estudiante(lista_estudiantes):
    nombre_eliminar = input("Ingrese el nombre del estudiante que desea eliminar: ")
    posicion = buscar_estudiante(lista_estudiantes, nombre_eliminar)

    if posicion != -1:
        lista_estudiantes.pop(posicion)
        print(f"El estudiante '{nombre_eliminar}' ha sido eliminado correctamente.")
    else:
        print(f"El estudiante '{nombre_eliminar}' no se encuentra registrado.")

def actualizar_estados(lista_estudiantes):
    for estudiante in lista_estudiantes:
        if estudiante["nota"] >= 4.0:
            estudiante["aprobado"] = True
        else:
            estudiante["aprobado"] = False

def mostrar_estudiantes(lista_estudiantes):
    if not lista_estudiantes:
        print("No hay estudiantes registrados en el sistema.")
        return

    actualizar_estados(lista_estudiantes)

    print("\n=== LISTA DE ESTUDIANTES ===")
    for estudiante in lista_estudiantes:
        estado_texto = "APROBADO" if estudiante["aprobado"] else "REPROBADO"
        print(f"Nombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Nota: {estudiante['nota']:.1f}")
        print(f"Estado: {estado_texto}")
        print("*" * 44)

def main():
    coleccion_estudiantes = []

    while True:
        mostrar_menu()
        opcion = solicitar_opcion()

        if opcion == 1:
            agregar_estudiante(coleccion_estudiantes)
        elif opcion == 2:
            nombre_b = input("Ingrese el nombre del estudiante a buscar: ")
            posicion = buscar_estudiante(coleccion_estudiantes, nombre_b)
            
            if posicion != -1:
                est = coleccion_estudiantes[posicion]
                estado_txt = "APROBADO" if est["aprobado"] else "REPROBADO"
                print(f"\n[Estudiante Encontrado en la posición {posicion}]")
                print(f"Nombre: {est['nombre']} | Edad: {est['edad']} | Nota: {est['nota']} | Estado: {estado_txt}")
            else:
                print("Estudiante no encontrado.")
        elif opcion == 3:
            eliminar_estudiante(coleccion_estudiantes)
        elif opcion == 4:
            actualizar_estados(coleccion_estudiantes)
            print("Estados actualizados para todos los estudiantes.")
        elif opcion == 5:
            mostrar_estudiantes(coleccion_estudiantes)
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break
        else:
            print("Opción inválida. Por favor, intente nuevamente.")

if __name__ == "__main__":
    main()