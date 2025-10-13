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
                    <button onclick="mostrarModal('modal-ver-contacto')">Ver contacto</button>
                `

                // Se añade cada tarjeta al contenedor
                contenedor.appendChild(card)
            });
        })
        .catch(err => console.error('Error al cargar contactos:', err))
}

// Funciones para abrir y cerrar los modales
function mostrarModal(id) {
    document.getElementById(id).style.display = 'block'
}

function cerrarModal(id) {
    document.getElementById(id).style.display = 'none'
}

