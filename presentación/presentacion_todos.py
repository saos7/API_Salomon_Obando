"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from prettytable import PrettyTable, HRuleStyle

from negocio import get_todos, get_todo_by_id, post_todos, update_todo, delete_todo
from negocio.negocio_todos import fila_todo


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_entero_rango(mensaje, minimo, maximo):
    """Solicita un entero dentro del rango indicado."""
    while True:
        numero = _solicitar_entero(mensaje)
        if minimo <= numero <= maximo:
            return numero
        print(f'El número debe estar entre {minimo} y {maximo}.')


def _solicitar_texto(mensaje):
    """Solicita un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('Este campo no puede quedar vacío.')


def _solicitar_booleano(mensaje):
    """Solicita s/n y devuelve un valor booleano."""
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in ('s', 'n'):
            return respuesta == 's'
        print("Responda con 's' o 'n'.")


def _solicitar_id_todo():
    """Solicita un ID dentro del rango disponible."""
    return _solicitar_entero_rango('Ingrese ID [1-200]: ', 1, 200)


def _solicitar_datos_todo():
    """Solicita los campos requeridos."""
    user_id = _solicitar_entero_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    title = _solicitar_texto('Título: ')
    completed = _solicitar_booleano('¿Está completada? [s/n]: ')
    return user_id, title, completed


def obtener_todos():
    """Consulta las tareas en negocio y los muestra en una tabla."""
    tabla_todos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todos = get_todos(tabla_todos)

    if len(tabla_todos.rows) > 0:
        print(tabla_todos)


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    id_todo = _solicitar_id_todo()
    todo = get_todo_by_id(id_todo)
    if todo is None:
        return

    tabla_todo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todo.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    tabla_todo.add_row(fila_todo(todo))
    print(tabla_todo)


def crear_todo():
    """Solicita los datos requeridos y crea una tarea."""
    post_todos(*_solicitar_datos_todo())


def actualizar_todo():
    """Solicita los datos y actualiza una tarea."""
    id_todo = _solicitar_id_todo()
    update_todo(id_todo, *_solicitar_datos_todo())


def eliminar_todo():
    """Solicita el ID y elimina una tarea."""
    id_todo = _solicitar_id_todo()
    delete_todo(id_todo)
