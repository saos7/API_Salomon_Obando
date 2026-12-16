"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import todos_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def fila_todo(todo):
    """Convierte una tarea en una fila de la tabla."""
    return [
        todo['id'],
        todo['userId'],
        todo['title'],
        'Sí' if todo['completed'] else 'No'
    ]


def get_todos(tabla:PrettyTable):
    """Carga las tareas en la tabla recibida y la devuelve."""
    respuesta = requests.get(todos_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
        tabla.max_width = {
            'Id':6,
            'Id Usuario':10,
            'Título':60,
            'Completada':10
        }

        for todo in respuesta.json():
            tabla.add_row(fila_todo(todo))
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió tareas.')
    else:
        print('No se pudieron obtener las tareas.')

    return tabla


def get_todo_by_id(todo_id):
    """Obtiene y devuelve una tarea por su ID."""
    respuesta = requests.get(f'{todos_url}/{todo_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la tarea {todo_id}.')
    else:
        print(f'No se pudo obtener la tarea {todo_id}.')

    return None


def post_todos(user_id, title, completed):
    """Crea una tarea."""
    todo = {
        'userId':user_id,
        'title':title,
        'completed':completed
    }
    respuesta = requests.post(todos_url,json=todo)

    if _respuesta_exitosa(respuesta):
        print('Tarea creada con éxito:')
        if respuesta.content:
            print(respuesta.json())
    else:
        print('No se pudo crear la tarea.')


def update_todo(todo_id, user_id, title, completed):
    """Actualiza los datos de una tarea."""
    todo = {
        'userId':user_id,
        'title':title,
        'completed':completed
    }
    respuesta = requests.put(f'{todos_url}/{todo_id}', json=todo)

    if _respuesta_exitosa(respuesta):
        print('Tarea actualizada con éxito:')
        if respuesta.content:
            print(respuesta.json())
    else:
        print('No se pudo actualizar la tarea.')


def delete_todo(todo_id):
    """Elimina la tarea por su ID."""
    respuesta = requests.delete(f'{todos_url}/{todo_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Tarea {todo_id} eliminada con éxito.')
    else:
        print('No se pudo eliminar la tarea.')
