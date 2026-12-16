"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import photos_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def fila_photo(photo):
    """Convierte una foto en una fila de la tabla."""
    return [
        photo['id'],
        photo['albumId'],
        photo['title'],
        photo['url'],
        photo['thumbnailUrl']
    ]


def get_photos(tabla:PrettyTable):
    """Carga las fotos en la tabla recibida y la devuelve."""
    respuesta = requests.get(photos_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']
        tabla.max_width = {
            'Id':6,
            'Id Álbum':10,
            'Título':30,
            'URL':45,
            'Miniatura':45
        }

        for photo in respuesta.json():
            tabla.add_row(fila_photo(photo))
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió fotos.')
    else:
        print('No se pudieron obtener las fotos.')

    return tabla


def get_photo_by_id(photo_id):
    """Obtiene y devuelve una foto por su ID."""
    respuesta = requests.get(f'{photos_url}/{photo_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió la foto {photo_id}.')
    else:
        print(f'No se pudo obtener la foto {photo_id}.')

    return None


def post_photos(album_id, title, url, thumbnail_url):
    """Crea una foto."""
    photo = {
        'albumId':album_id,
        'title':title,
        'url':url,
        'thumbnailUrl':thumbnail_url
    }
    respuesta = requests.post(photos_url,json=photo)

    if _respuesta_exitosa(respuesta):
        print('Foto creada con éxito:')
        if respuesta.content:
            print(respuesta.json())
    else:
        print('No se pudo crear la foto.')


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza los datos de una foto."""
    photo = {
        'albumId':album_id,
        'title':title,
        'url':url,
        'thumbnailUrl':thumbnail_url
    }
    respuesta = requests.put(f'{photos_url}/{photo_id}', json=photo)

    if _respuesta_exitosa(respuesta):
        print('Foto actualizada con éxito:')
        if respuesta.content:
            print(respuesta.json())
    else:
        print('No se pudo actualizar la foto.')


def delete_photo(photo_id):
    """Elimina la foto por su ID."""
    respuesta = requests.delete(f'{photos_url}/{photo_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Foto {photo_id} eliminada con éxito.')
    else:
        print('No se pudo eliminar la foto.')
