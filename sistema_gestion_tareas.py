import json
import os
from datetime import datetime

# Seleccionar archivo JSON
def seleccionar_archivo():

    nombre = input("Ingrese el nombre del archivo para guardar las tareas: ")

    if not nombre.endswith(".json"):
        nombre += ".json"

    return nombre


# Cargar tareas desde archivo
def cargar_tareas(archivo_json):

    try:

        if os.path.exists(archivo_json):

            print("Cargando tareas desde ", archivo_json)

            with open(archivo_json, "r") as archivo:
                return json.load(archivo)

    except json.JSONDecodeError:
        print("Error: el archivo JSON está dañado.")

    except Exception as e:
        print("Error al cargar el archivo:", e)

    return []


# Guardar tareas en archivo
def guardar_tareas(tareas, archivo_json):

    try:

        with open(archivo_json, "w") as archivo:
            json.dump(tareas, archivo, indent=4)

    except Exception as e:
        print("Error al guardar las tareas:", e)


# Validar prioridad
def validar_prioridad(prioridad):

    prioridades_validas = ["Alta", "Media", "Baja"]

    prioridad = prioridad.capitalize()

    if prioridad in prioridades_validas:
        return prioridad

    else:
        print("Prioridad inválida. Use Alta, Media o Baja.")
        return None


# Generar ID
def generar_id(tareas):

    if not tareas:
        return 1

    return max(t["id"] for t in tareas) + 1


# Validar fecha
def validar_fecha(fecha):

    try:

        fecha_ingresada = datetime.strptime(fecha, "%Y-%m-%d").date()

        if fecha_ingresada < datetime.now().date():
            print("Solo se permiten fechas actuales o futuras.")
            return None

        return fecha_ingresada.strftime("%Y-%m-%d")

    except ValueError:
        print("Formato inválido. Ingrese YYYY-MM-DD.")
        return None


# Crear tarea
def crear_tarea(tareas, archivo_json):

    descripcion = input("Descripción: ")
    responsable = input("Responsable: ")

    while True:

        fecha = input("Fecha límite (YYYY-MM-DD): ")
        fecha_validada = validar_fecha(fecha)

        if fecha_validada:
            break

    while True:

        prioridad = input("Prioridad (Alta/Media/Baja): ")
        prioridad_validada = validar_prioridad(prioridad)

        if prioridad_validada:
            break

    tarea = {

        "id": generar_id(tareas),
        "descripcion": descripcion,
        "fecha_limite": fecha_validada,
        "responsable": responsable,
        "prioridad": prioridad_validada,
        "estado": "Pendiente"

    }

    tareas.append(tarea)

    guardar_tareas(tareas, archivo_json)

    print("Tarea creada exitosamente.")


# Visualizar tareas
def visualizar_tareas(tareas):

    if not tareas:
        print("No hay tareas registradas.")
        return

    try:

        fecha_actual = datetime.now().date()

        for tarea in tareas:

            fecha_tarea = datetime.strptime(
                tarea["fecha_limite"], "%Y-%m-%d"
            ).date()

            dias_restantes = (fecha_tarea - fecha_actual).days

            estado_auto = ""

            if dias_restantes < 0:
                estado_auto = " (Tarea vencida)"

            elif dias_restantes <= 3:
                estado_auto = " (Próxima a vencer)"

            print("-----------------------------")
            print(f"ID: {tarea['id']}")
            print(f"Descripción: {tarea['descripcion']}")
            print(f"Fecha límite: {tarea['fecha_limite']} ({dias_restantes} días){estado_auto}")
            print(f"Responsable: {tarea['responsable']}")
            print(f"Prioridad: {tarea['prioridad']}")
            print(f"Estado: {tarea['estado']}")
            print("-----------------------------")

    except KeyError:
        print("Error en la estructura de las tareas.")


# Actualizar tarea
def actualizar_tarea(tareas, archivo_json):

    try:
        id_tarea = int(input("Ingrese el ID de la tarea: "))

    except ValueError:
        print("ID inválido.")
        return

    for tarea in tareas:

        if tarea["id"] == id_tarea:

            tarea["descripcion"] = input("Nueva descripción: ")
            tarea["responsable"] = input("Nuevo responsable: ")

            while True:

                nueva_fecha = input("Nueva fecha límite (YYYY-MM-DD): ")

                fecha_validada = validar_fecha(nueva_fecha)

                if fecha_validada:
                    tarea["fecha_limite"] = fecha_validada
                    break

            while True:

                nueva_prioridad = input("Nueva prioridad (Alta/Media/Baja) : ")

                prioridad_validada = validar_prioridad(nueva_prioridad)

                if prioridad_validada:
                    tarea["prioridad"] = prioridad_validada
                    break

            estado = input("Estado (Pendiente/Completo): ").capitalize()

            if estado in ["Pendiente", "Completo"]:
                tarea["estado"] = estado
            else:
                print("Estado inválido. Se mantiene el estado anterior.")

            guardar_tareas(tareas, archivo_json)

            print("Tarea actualizada.")
            return

    print("Tarea no encontrada.")


# Eliminar tarea
def eliminar_tarea(tareas, archivo_json):

    try:
        id_tarea = int(input("Ingrese el ID a eliminar: "))

    except ValueError:
        print("ID inválido.")
        return

    for tarea in tareas:

        if tarea["id"] == id_tarea:

            tareas.remove(tarea)

            guardar_tareas(tareas, archivo_json)

            print("Tarea eliminada.")
            return

    print("Tarea no encontrada.")


# Menú principal
def menu():

    archivo_json = seleccionar_archivo()

    tareas = cargar_tareas(archivo_json)

    while True:

        print("\n----- Gestor de Tareas -----")
        print("1. Crear tarea")
        print("2. Mostrar tareas")
        print("3. Actualizar tarea")
        print("4. Eliminar tarea")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_tarea(tareas, archivo_json)

        elif opcion == "2":
            visualizar_tareas(tareas)

        elif opcion == "3":
            actualizar_tarea(tareas, archivo_json)

        elif opcion == "4":
            eliminar_tarea(tareas, archivo_json)

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


# Ejecutar programa
if __name__ == "__main__":
    menu()