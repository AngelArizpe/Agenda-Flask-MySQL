document.addEventListener('DOMContentLoaded', function () {
    cargarContactos()
});

// Función para cargar en pantalla todos los contactos de un usuario de la base de datos
function cargarContactos() {
    fetch('/obtener_contactos')
        .then(response => response.json())
        .then(contactos => {
            const contenedor = document.getElementById('contacts-list') // Contenedor del HTML (contactos.html)
            contenedor.innerHTML = '' // Limpia el contenedor

            // Por cada contacto creamos un objeto card
            contactos.forEach(contacto => {
                const card = document.createElement('div')
                card.classList.add('contact-card')


                const estrella = contacto.favorito == 1 ? ' &#11088;' : '';// verifica si es favorito, si lo es, añade una estrella
                // Contenido de la tarjeta
                
                    card.innerHTML = `
                    <div class="contact-icon"></div>
                    <h3>${contacto.nombre} 	${estrella}</h3>
                    <p>${contacto.telefono}</p>
                    <button onclick='mostrarModalVerContacto(${JSON.stringify(contacto)})'>Ver contacto</button>
                `

                // Se añade cada tarjeta al contenedor
                contenedor.appendChild(card)
            });
        })
        .catch(err => console.error('Error al cargar contactos:', err))
}
function mostrarModalVerContacto(contacto) {
    // Llena los campos del modal con los datos del contacto
    document.querySelector('#modal-ver-contacto input[name="nombre"]').value = contacto.nombre
    document.querySelector('#modal-ver-contacto input[name="telefono"]').value = contacto.telefono
    document.querySelector('#modal-ver-contacto input[name="correo"]').value = contacto.correo || ''
    document.querySelector('#modal-ver-contacto input[name="direccion"]').value = contacto.direccion || ''
    document.getElementById('modal-id-contacto').value = contacto.id

    // Cambia el texto del botón de favorito
    const btnFavorito = document.querySelector('#modal-ver-contacto button.favorito-btn')
    const inputFavorito = document.getElementById('modal-favorito')
    btnFavorito.textContent = contacto.favorito == 1 ? 'Quitar de favoritos' : 'Agregar a favoritos'
    inputFavorito.value = contacto.favorito == 1 ? 1 : 0 

    btnFavorito.onclick = function(e) {
        e.preventDefault()
        if (inputFavorito.value == 1) {
            inputFavorito.value = 0
            btnFavorito.textContent = 'Agregar a favoritos'
        } else {
            inputFavorito.value = 1
            btnFavorito.textContent = 'Quitar de favoritos'
        }
    }

    // Muestra el modal
    mostrarModal('modal-ver-contacto')
}

// Funciones para abrir y cerrar los modales
function mostrarModal(id) {
    document.getElementById(id).style.display = 'block'
}

function cerrarModal(id) {
    document.getElementById(id).style.display = 'none'
}

