"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def fila_user(user):
    """Convierte un usuario en una fila de la tabla."""
    return [
        user['id'],
        user['name'],
        user['username'],
        user['email'],
        f"{user['address']['street']}, {user['address']['suite']}, {user['address']['city']}, {user['address']['zipcode']} (Geo: {user['address']['geo']['lat']}, {user['address']['geo']['lng']})",
        user['phone'],
        user['website'],
        f"{user['company']['name']} - {user['company']['catchPhrase']} - {user['company']['bs']}"
    ]


def get_users(tabla:PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(users_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Dirección', 'Teléfono', 'Sitio web', 'Empresa']
        tabla.max_width = {
            'Id':6,
            'Nombre':18,
            'Usuario':15,
            'Email':25,
            'Dirección':30,
            'Teléfono':22,
            'Sitio web':18,
            'Empresa':30
        }

        for user in respuesta.json():
            tabla.add_row(fila_user(user))
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = requests.get(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id}.')

    return None


def post_users(name, username, email, address, phone, website, company):
    """Crea un usuario."""
    user = {
        'name':name,
        'username':username,
        'email':email,
        'address':address,
        'phone':phone,
        'website':website,
        'company':company
    }
    respuesta = requests.post(users_url,json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(respuesta.json())
    else:
        print('No se pudo crear el usuario.')


def update_user(user_id, name, username, email, address, phone, website, company):
    """Actualiza los datos de un usuario."""
    user = {
        'name':name,
        'username':username,
        'email':email,
        'address':address,
        'phone':phone,
        'website':website,
        'company':company
    }
    respuesta = requests.put(f'{users_url}/{user_id}', json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(respuesta.json())
    else:
        print('No se pudo actualizar el usuario.')


def delete_user(user_id):
    """Elimina el usuario por su ID."""
    respuesta = requests.delete(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el usuario.')
