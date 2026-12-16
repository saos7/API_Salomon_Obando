"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from negocio import get_photos, get_photo_by_id, post_photos, update_photo, delete_photo
from negocio.negocio_photos import fila_photo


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


def _solicitar_id_photo():
    """Solicita un ID dentro del rango disponible."""
    return _solicitar_entero_rango('Ingrese ID [1-5000]: ', 1, 5000)


def _solicitar_datos_photo():
    """Solicita los campos requeridos."""
    album_id = _solicitar_entero_rango('Ingrese ID de álbum [1-100]: ', 1, 100)
    title = _solicitar_texto('Título: ')
    url = _solicitar_texto('URL: ')
    thumbnail_url = _solicitar_texto('URL de la miniatura: ')
    return album_id, title, url, thumbnail_url


def obtener_photos():
    """Consulta las fotos en negocio y los muestra en una tabla."""
    tabla_photos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photos = get_photos(tabla_photos)

    if len(tabla_photos.rows) > 0:
        print(tabla_photos)


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    id_photo = _solicitar_id_photo()
    photo = get_photo_by_id(id_photo)
    if photo is None:
        return

    tabla_photo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photo.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']
    tabla_photo.add_row(fila_photo(photo))
    print(tabla_photo)


def crear_photo():
    """Solicita los datos requeridos y crea una foto."""
    post_photos(*_solicitar_datos_photo())


def actualizar_photo():
    """Solicita los datos y actualiza una foto."""
    id_photo = _solicitar_id_photo()
    update_photo(id_photo, *_solicitar_datos_photo())


def eliminar_photo():
    """Solicita el ID y elimina una foto."""
    id_photo = _solicitar_id_photo()
    delete_photo(id_photo)
