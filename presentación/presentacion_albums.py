"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from prettytable import PrettyTable, HRuleStyle

from negocio import get_albums, get_album_by_id, post_albums, update_album, delete_album
from negocio.negocio_albums import fila_album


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


def _solicitar_id_album():
    """Solicita un ID dentro del rango disponible."""
    return _solicitar_entero_rango('Ingrese ID [1-100]: ', 1, 100)


def _solicitar_datos_album():
    """Solicita los campos requeridos."""
    user_id = _solicitar_entero_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    title = _solicitar_texto('Título: ')
    return user_id, title


def obtener_albums():
    """Consulta los álbumes en negocio y los muestra en una tabla."""
    tabla_albums = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_albums = get_albums(tabla_albums)

    if len(tabla_albums.rows) > 0:
        print(tabla_albums)


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    id_album = _solicitar_id_album()
    album = get_album_by_id(id_album)
    if album is None:
        return

    tabla_album = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_album.field_names = ['Id', 'Id Usuario', 'Título']
    tabla_album.add_row(fila_album(album))
    print(tabla_album)


def crear_album():
    """Solicita los datos requeridos y crea un álbum."""
    post_albums(*_solicitar_datos_album())


def actualizar_album():
    """Solicita los datos y actualiza un álbum."""
    id_album = _solicitar_id_album()
    update_album(id_album, *_solicitar_datos_album())


def eliminar_album():
    """Solicita el ID y elimina un álbum."""
    id_album = _solicitar_id_album()
    delete_album(id_album)
