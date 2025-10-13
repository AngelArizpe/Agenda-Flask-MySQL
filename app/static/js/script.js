let favoritos_activado = false; // Variable para rastrear el estado de favoritos

document.addEventListener('DOMContentLoaded', function () {
    cargarContactos()

    const modalVerContacto = document.getElementById('modal-ver-contacto');
    if (modalVerContacto) {
        // Usa eventos de formulario para recargar después de Guardar o Eliminar
        const form = modalVerContacto.querySelector('form');
        if (form) {
            form.addEventListener('submit', function () {
                // Espera un momento para que Flask procese el redirect y la DB se actualice
                setTimeout(cargarContactos, 100);
            });
        }
    }
});


// Alterna el estado del filtro de favoritos, actualiza el texto del botón y recarga los contactos.
function toggleFavoritos() {
    favoritos_activado = !favoritos_activado;
    const btn = document.getElementById('favorite-filter-btn');

    // Actualiza el texto del botón
    if (favoritos_activado) {
        btn.textContent = 'Mostrar todos';
        btn.classList.add('active-filter');
    } else {
        btn.textContent = 'Mostrar favoritos';
        btn.classList.remove('active-filter');
    }

    // Recarga los contactos con el nuevo filtro
    cargarContactos();
}

// Función para cargar en pantalla todos los contactos de un usuario de la base de datos
function cargarContactos() {
    // Obtiene el valor del campo de búsqueda
    const searchInput = document.getElementById('search-input');
    const query = searchInput ? searchInput.value.trim() : "";

    // Construye la URL con los parámetros de búsqueda y filtro
    let url = `/obtener_contactos?query=${encodeURIComponent(query)}`;
    if (favoritos_activado) {
        url += '&favoritos=true';
    }

    fetch(url)
        .then(response => {
            if (response.status === 401) {
                window.location.href = '/';
                return;
            }
            return response.json();
        })
        .then(contactos => {
            if (!contactos) return; // Si la sesión caducó, puede ser null

            const contenedor = document.getElementById('contacts-list');
            contenedor.innerHTML = '';

            if (contactos.length === 0) {
                contenedor.innerHTML = '<p class="no-contacts">No se encontraron contactos que coincidan con los filtros.</p>';
                return;
            }

            // Por cada contacto creamos un objeto card
            contactos.forEach(contacto => {
                const card = document.createElement('div');
                card.classList.add('contact-card');

                // Si es favorito
                if (contacto.favorito == 1) {
                    card.classList.add('is-favorite');
                }

                const estrella = contacto.favorito == 1 ? ' &#11088;' : '';

                card.innerHTML = `
                    <div class="contact-icon"></div>
                    <h3>${contacto.nombre} ${estrella}</h3>
                    <p>${contacto.telefono}</p>
                    <button onclick='mostrarModalVerContacto(${JSON.stringify(contacto)})'>Ver contacto</button>
                `;

                contenedor.appendChild(card);
            });
        })
        .catch(err => console.error('Error al cargar contactos:', err));
}

function mostrarModalVerContacto(contacto) {
    // Llena los campos del modal con los datos del contacto
    document.querySelector('#modal-ver-contacto input[name="nombre"]').value = contacto.nombre;
    document.querySelector('#modal-ver-contacto input[name="telefono"]').value = contacto.telefono;
    document.querySelector('#modal-ver-contacto input[name="correo"]').value = contacto.correo || '';
    document.querySelector('#modal-ver-contacto input[name="direccion"]').value = contacto.direccion || '';
    document.getElementById('modal-id-contacto').value = contacto.id;

    // Cambia el texto del botón de favorito y el valor del input
    const btnFavorito = document.querySelector('#modal-ver-contacto button.favorito-btn');
    const inputFavorito = document.getElementById('modal-favorito');

    const esFavorito = contacto.favorito == 1;
    inputFavorito.value = esFavorito ? 1 : 0;
    btnFavorito.textContent = esFavorito ? 'Quitar de favoritos' : 'Marcar como favorito';

    // Asigna la función al botón para alternar el estado
    btnFavorito.onclick = function (e) {
        e.preventDefault();
        // Alterna el valor y el texto
        const newValue = inputFavorito.value == 1 ? 0 : 1;
        inputFavorito.value = newValue;
        btnFavorito.textContent = newValue == 1 ? 'Quitar de favoritos' : 'Marcar como favorito';
    };

    // Muestra el modal
    mostrarModal('modal-ver-contacto');
}



// Funciones para abrir y cerrar los modales
function mostrarModal(id) {
    document.getElementById(id).style.display = 'block'
}

function cerrarModal(id) {
    document.getElementById(id).style.display = 'none'

    if (id === 'modal-ver-contacto') {
        cargarContactos(); // Recarga los contactos al cerrar el modal de ver contacto
    }
}