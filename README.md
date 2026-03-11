# Gestor de Tareas en Python

## Descripción

Este proyecto es un **sistema simple de gestión de tareas desarrollado en Python** que permite crear, visualizar, actualizar y eliminar tareas desde la terminal.
Las tareas se almacenan en archivos **JSON**, permitiendo mantener la información guardada entre ejecuciones del programa.

El sistema incluye validaciones de datos, manejo de errores y generación automática de identificadores para cada tarea.

---

## Características

- Crear tareas con:
  - Descripción
  - Responsable
  - Fecha límite
  - Prioridad
  - Estado

- Visualizar todas las tareas registradas

- Actualizar información de una tarea

- Eliminar tareas

- Generación automática de **ID**

- Validación de **fechas**

- Validación de **prioridades**

- Manejo de **errores**

- Guardado de datos en **archivos JSON**

- Posibilidad de usar **nombres personalizados para los archivos**

---

## Tecnologías utilizadas

- Python 3
- JSON
- Librerías estándar de Python:
  - `json`
  - `os`
  - `datetime`

---

## Estructura de las tareas

Cada tarea se guarda en formato JSON con la siguiente estructura:

```
{
  "id": 1,
  "descripcion": "Preparar informe",
  "fecha_limite": "2026-03-20",
  "responsable": "Juan",
  "prioridad": "Alta",
  "estado": "Pendiente"
}
```

---

## Cómo ejecutar el proyecto

1. Clonar el repositorio

```
git clone https://github.com/rodrigofonteladev/Trabajo_Final_Sistema_Gestion_Tareas.git
```

2. Entrar al directorio del proyecto

```
cd Trabajo_Final_Sistema_Gestion_Tareas
```

3. Ejecutar el programa

```
python sistema_gestion_tareas.py
```

---

## Uso del sistema

Al iniciar el programa se solicitará el **nombre del archivo JSON** donde se guardarán las tareas.

Ejemplo:

```
Ingrese el nombre del archivo para guardar las tareas:
mis_tareas
```

El sistema creará automáticamente:

```
mis_tareas.json
```

Luego aparecerá el menú principal:

```
1. Crear tarea
2. Mostrar tareas
3. Actualizar tarea
4. Eliminar tarea
5. Salir
```
