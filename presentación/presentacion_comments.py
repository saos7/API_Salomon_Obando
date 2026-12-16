"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import PrettyTable, HRuleStyle

from negocio import get_comments, get_comment_by_id, post_comments, update_comment, delete_comment
from negocio.negocio_comments import fila_comment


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


def _solicitar_id_comment():
    """Solicita un ID dentro del rango disponible."""
    return _solicitar_entero_rango('Ingrese ID [1-500]: ', 1, 500)


def _solicitar_datos_comment():
    """Solicita los campos requeridos."""
    post_id = _solicitar_entero_rango('Ingrese ID de la publicación [1-100]: ', 1, 100)
    name = _solicitar_texto('Nombre: ')
    email = _solicitar_email()
    body = _solicitar_texto('Contenido: ')
    return post_id, name, email, body


def obtener_comments():
    """Consulta los comentarios en negocio y los muestra en una tabla."""
    tabla_comments = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comments = get_comments(tabla_comments)

    if len(tabla_comments.rows) > 0:
        print(tabla_comments)


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    id_comment = _solicitar_id_comment()
    comment = get_comment_by_id(id_comment)
    if comment is None:
        return

    tabla_comment = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comment.field_names = ['Id', 'Id Publicación', 'Nombre', 'Email', 'Contenido']
    tabla_comment.add_row(fila_comment(comment))
    print(tabla_comment)


def crear_comment():
    """Solicita los datos requeridos y crea un comentario."""
    post_comments(*_solicitar_datos_comment())


def actualizar_comment():
    """Solicita los datos y actualiza un comentario."""
    id_comment = _solicitar_id_comment()
    update_comment(id_comment, *_solicitar_datos_comment())


def eliminar_comment():
    """Solicita el ID y elimina un comentario."""
    id_comment = _solicitar_id_comment()
    delete_comment(id_comment)
