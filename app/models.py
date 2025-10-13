from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from sqlalchemy import or_

db = SQLAlchemy()


# Modelo para la tabla usuarios
class Usuario(db.Model):
    __tablename__ = "usuarios"

    id_usuario = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    correo = db.Column(db.String(150), unique=True, nullable=False)
    contrasena_hash = db.Column(db.String(255), nullable=False)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    activo = db.Column(db.Boolean, default=True)

    # La id del usuario será lo que relacione a los usuarios con todos sus contactos
    contactos = db.relationship(
        "Contacto", backref="usuario", cascade="all, delete-orphan"
    )


# Modelo para la tabla contactos
class Contacto(db.Model):
    __tablename__ = "contactos"

    id_contacto = db.Column(db.Integer, primary_key=True)
    id_usuario = db.Column(
        db.Integer, db.ForeignKey("usuarios.id_usuario"), nullable=False
    )
    nombre = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)
    correo = db.Column(db.String(150))
    direccion = db.Column(db.String(255))
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    favorito = db.Column(db.Boolean, nullable=False, default=False)


# Función para obtener todos los contactos de un usuario.
def obtener_contactos_usuario(id_usuario_verificado, query="", filtrar_favoritos=False):

    # Inicia la consulta filtrando por el usuario
    consulta = Contacto.query.filter_by(id_usuario=id_usuario_verificado)

    # Aplica el filtro de favoritos si se solicita
    if filtrar_favoritos:
        consulta = consulta.filter_by(favorito=True)

    # Aplica la búsqueda si hay una query
    if query:
        # Se busca en nombre, teléfono y correo (usando case-insensitive ILIKE para PostgreSQL, o LIKE para otros)
        search_pattern = f"%{query}%"
        consulta = consulta.filter(
            or_(
                Contacto.nombre.ilike(search_pattern),
                Contacto.telefono.ilike(search_pattern),
                Contacto.correo.ilike(search_pattern),
            )
        )

    contactos = consulta.order_by(Contacto.nombre).all()  # Ejecuta la consulta

    # Se retorna el formato JSON de la lista de contactos (Sin cambios en el formato)
    return [
        {
            "id": c.id_contacto,
            "nombre": c.nombre,
            "telefono": c.telefono,
            "correo": c.correo,
            "direccion": c.direccion,
            "fecha_creacion": c.fecha_creacion,
            "favorito": c.favorito,
        }
        for c in contactos
    ]
