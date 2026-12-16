"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from negocio import get_users, get_user_by_id, post_users, update_user, delete_user
from negocio.negocio_users import fila_user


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


def _solicitar_email():
    """Solicita un correo con un formato básico válido."""
    while True:
        email = _solicitar_texto('Email: ')
        if '@' in email and '.' in email.split('@')[-1]:
            return email
        print('Ingrese un correo válido.')


def _solicitar_direccion():
    """Solicita los datos del objeto anidado address."""
    return {
        'street': _solicitar_texto('Calle: '),
        'suite': _solicitar_texto('Departamento/Oficina: '),
        'city': _solicitar_texto('Ciudad: '),
        'zipcode': _solicitar_texto('Código postal: '),
        'geo': {
            'lat': _solicitar_texto('Latitud: '),
            'lng': _solicitar_texto('Longitud: ')
        }
    }


def _solicitar_empresa():
    """Solicita los datos del objeto anidado company."""
    return {
        'name': _solicitar_texto('Nombre de la empresa: '),
        'catchPhrase': _solicitar_texto('Eslogan: '),
        'bs': _solicitar_texto('Rubro: ')
    }


def _solicitar_id_user():
    """Solicita un ID dentro del rango disponible."""
    return _solicitar_entero_rango('Ingrese ID [1-10]: ', 1, 10)


def _solicitar_datos_user():
    """Solicita los campos requeridos."""
    name = _solicitar_texto('Nombre: ')
    username = _solicitar_texto('Nombre de usuario: ')
    email = _solicitar_email()
    address = _solicitar_direccion()
    phone = _solicitar_texto('Teléfono: ')
    website = _solicitar_texto('Sitio web: ')
    company = _solicitar_empresa()
    return name, username, email, address, phone, website, company


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    id_user = _solicitar_id_user()
    user = get_user_by_id(id_user)
    if user is None:
        return

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Dirección', 'Teléfono', 'Sitio web', 'Empresa']
    tabla_user.add_row(fila_user(user))
    print(tabla_user)


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    post_users(*_solicitar_datos_user())


def actualizar_user():
    """Solicita los datos y actualiza un usuario."""
    id_user = _solicitar_id_user()
    update_user(id_user, *_solicitar_datos_user())


def eliminar_user():
    """Solicita el ID y elimina un usuario."""
    id_user = _solicitar_id_user()
    delete_user(id_user)
