from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    jsonify,
)
from werkzeug.security import generate_password_hash, check_password_hash
from .models import db, Contacto, Usuario, obtener_contactos_usuario

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    """Página principal"""
    return render_template("login.html")


@bp.route("/procesar_login", methods=["POST"])
def procesar_login():
    # Se rescatan los datos introducidos por el usuario en el formulario
    correo = request.form.get("correo").strip()
    contrasena = request.form.get("contrasena").strip()

    # Buscamos el usuario en la base de datos
    usuario = (
        db.session.query(Usuario)
        .filter(
            Usuario.correo == correo
            and Usuario.contrasena_hash == generate_password_hash(contrasena)
        )
        .first()
    )

    if usuario:
        if usuario.activo:
            # Se guarda el ID del usuario en la sesión
            session["usuario_id_usuario"] = usuario.id_usuario
            session["usuario_nombre"] = usuario.nombre

            return redirect(url_for("main.contactos"))
        else:
            flash("Este usuario se encuentra inactivo", "error")
    else:
        flash("Correo o contraseña incorrectos", "error")

    return redirect(url_for("main.index"))


@bp.route("/registro")
def registro():
    return render_template("registro.html")


@bp.route("/procesar_registro", methods=["POST"])
def procesar_registro():
    # Se rescatan los datos introducidos por el usuario en el formulario para crear un usuario
    nombre = request.form.get("nombre").strip()
    correo = request.form.get("correo").strip()
    contrasena = request.form.get("contrasena").strip()
    confirmar_contrasena = request.form.get("confirmar_contrasena").strip()

    if not nombre or not correo or not contrasena or not confirmar_contrasena:
        flash("Favor de llenar todos los campos.", "error")
        return redirect(url_for("main.registro"))

    # Se crea un objeto de la clase usuario (usando el modelo) si los datos están bien
    # En la creación del objeto se omiten los datos que se asignan por defecto
    if contrasena == confirmar_contrasena:
        contrasena_hash = generate_password_hash(contrasena)
        nuevo_usuario = Usuario(
            nombre=nombre, correo=correo, contrasena_hash=contrasena_hash
        )

        # Se añade el nuevo usuario a la base de datos con el uso de la sesión
        db.session.add(nuevo_usuario)
        db.session.commit()

        flash("Usuario agregado exitosamente.", "success")
        return redirect(url_for("main.index"))
    else:
        flash("Las contraseñas no coinciden.", "error")
        return redirect(url_for("main.registro"))


@bp.route("/contactos")
def contactos():
    # Si el usuario no está en la sesión se redirecciona al inicio
    if "usuario_id_usuario" not in session:
        flash("Debes iniciar sesión primero", "error")
        return redirect(url_for("main.index"))
    return render_template("contactos.html")


@bp.route("/modificar_contacto", methods=["POST"])
def modificar_contacto():
    if "usuario_id_usuario" not in session:
        flash("Debes iniciar sesión primero", "error")
        return redirect(url_for("main.index"))

    # Se rescatan los datos introducidos por el usuario en el formulario para modificar un contacto
    id_contacto = request.form.get("id_contacto")
    nombre = request.form.get("nombre").strip()
    telefono = request.form.get("telefono").strip()
    correo = request.form.get("correo").strip()
    direccion = request.form.get("direccion").strip()
    favorito = request.form.get("favorito")

    if not nombre or not telefono:
        flash("El nombre y el número de teléfono son necesarios", "error")
        return redirect(url_for("main.contactos"))
    else:
        contacto = Contacto.query.filter_by(id_contacto=id_contacto).first()

        if contacto:
            contacto.nombre = nombre
            contacto.telefono = telefono
            contacto.correo = correo
            contacto.direccion = direccion
            contacto.favorito = int(favorito) if favorito is not None else 0

            db.session.commit()

            flash("Contacto modificado exitosamente.", "success")
        else:
            flash("No se encontró el contacto.", "error")

        return redirect(url_for("main.contactos"))


@bp.route("/eliminar_contacto", methods=["POST"])
def eliminar_contacto():
    if "usuario_id_usuario" not in session:
        flash("Debes iniciar sesión primero", "error")
        return redirect(url_for("main.index"))

    id_contacto = request.form.get("id_contacto")
    contacto = Contacto.query.filter_by(id_contacto=id_contacto).first()

    if contacto:
        db.session.delete(contacto)
        db.session.commit()

        flash("Contacto eliminado exitosamente.", "success")
    else:
        flash("No se encontró el contacto.", "error")

    return redirect(url_for("main.contactos"))


@bp.route("/agregar_contacto", methods=["POST"])
def agregar_contacto():
    if "usuario_id_usuario" not in session:
        flash("Debes iniciar sesión primero", "error")
        return redirect(url_for("main.index"))

    # Se rescatan los datos introducidos por el usuario en el formulario para crear un nuevo contacto
    nombre = request.form.get("nombre").strip()
    telefono = request.form.get("telefono").strip()
    correo = request.form.get("correo").strip()
    direccion = request.form.get("direccion").strip()

    if not nombre or not telefono:
        flash("El nombre y el número de teléfono son necesarios", "error")
        return redirect(url_for("main.contactos"))
    # Se crea un nuevo contacto usando el modelo de la clase contacto
    else:
        nuevo_contacto = Contacto(
            id_usuario=session["usuario_id_usuario"],
            nombre=nombre,
            telefono=telefono,
            correo=correo,
            direccion=direccion,
        )

        # Se añade el nuevo contacto a la base de datos
        db.session.add(nuevo_contacto)
        db.session.commit()

        flash("Contacto agregado exitosamente.", "success")
        return redirect(url_for("main.contactos"))


@bp.route("/obtener_contactos")
def obtener_contactos():
    """Obtiene los contactos del usuario, aplicando filtros de búsqueda y favoritos si se proporcionan."""
    if "usuario_id_usuario" not in session:
        return jsonify({"error": "No autenticado"}), 401

    id_usuario = session.get("usuario_id_usuario")

    # Parámetros de consulta
    query = request.args.get("query", "").strip()  # Para la búsqueda por nombre/teléfono/correo
    filtrar_favoritos = (request.args.get("favoritos", "false").lower() == "true")  # Para el filtro de favoritos

    # Se obtienen los contactos del usuario aplicando los filtros
    contactos = obtener_contactos_usuario(id_usuario, query, filtrar_favoritos)
    return jsonify(contactos)


@bp.route("/logout")
def logout():
    # Se limpia la sesión al salir
    session.clear()
    return redirect(url_for("main.index"))
