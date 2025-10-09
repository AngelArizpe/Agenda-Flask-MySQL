from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

"""Usamos SQLAlchemy para hacer uso de ORM y mapear objetos con la base de datos"""
db = SQLAlchemy()

# Modelo para la tabla usuarios
class Usuario(db.Model):
    __tablename__ = "usuarios"
    
    id_usuario = db.Column(db.Integer, primary_key = True)
    nombre = db.Column(db.String(100), nullable = False)
    correo = db.Column(db.String(150), unique = True, nullable = False)
    contrasena_hash = db.Column(db.String(255), nullable = False)
    fecha_creacion = db.Column(db.DateTime, default = datetime.utcnow)
    activo = db.Column(db.Boolean, default = True)
    
    # La id del usuario será lo que relacione a los usuarios con todos sus contactos
    contactos = db.relationship('Contacto', backref = "usuario", cascade= "all, delete-orphan")

# Modelo para la tabla contactos
class Contacto(db.Model):
    __tablename__ = "contactos"
    
    id_contacto = db.Column(db.Integer, primary_key = True)
    id_usuario = db.Column(db.Integer, db.ForeignKey('usuarios.id_usuario'), nullable = False)
    nombre = db.Column(db.String(100), nullable = False)
    telefono = db.Column(db.String(20), nullable = False)
    correo = db.Column(db.String(150))
    direccion = db.Column(db.String(255))
    fecha_creacion = db.Column(db.DateTime, default = datetime.utcnow)
    favorito = db.Column(db.Boolean, nullable = False)

# Función para obtener todos los contactos de un usuario. Se usa en routes.py para desplegarlos 
def obtener_contactos_usuario(id_usuario_verificado):
    contactos = Contacto.query.filter_by(id_usuario = id_usuario_verificado).all()
    return [
        {
            "id": c.id_contacto,
            "nombre": c.nombre,
            "telefono": c.telefono,
            "correo": c.correo,
            "direccion": c.direccion,
            "fecha_creacion": c.fecha_creacion,
            "favorito": c.favorito
        }
        for c in contactos
    ]