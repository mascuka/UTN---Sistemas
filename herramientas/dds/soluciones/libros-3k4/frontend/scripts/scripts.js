document.addEventListener('DOMContentLoaded', () => {

    const API_URL = 'http://localhost:3000/api/libros';

    // Elementos del HTML (con los IDs que agregamos)
    const searchInput = document.getElementById('searchInput');
    const searchButton = document.getElementById('searchButton');
    const tableBody = document.getElementById('booksTableBody');
    const noBooksMessage = document.getElementById('noBooksMessage');
    const statusMessage = document.getElementById('statusMessage');

    // Trae los libros (todos, o filtrados por título) y los muestra
    async function fetchLibros(searchTerm = '') {
        statusMessage.textContent = 'Cargando...';
        try {
            const url = searchTerm
                ? `${API_URL}?search=${encodeURIComponent(searchTerm)}`
                : API_URL;
            const respuesta = await fetch(url);
            if (!respuesta.ok) throw new Error('Error ' + respuesta.status);
            const libros = await respuesta.json();
            renderLibros(libros);
            statusMessage.textContent = '';
        } catch (error) {
            tableBody.innerHTML = '';
            statusMessage.textContent = 'No se pudo conectar con el servidor.';
        }
    }

    // Arma una fila por libro, con su botón Eliminar
    function renderLibros(libros) {
        tableBody.innerHTML = '';
        noBooksMessage.style.display = libros.length === 0 ? 'block' : 'none';
        libros.forEach(libro => {
            const fila = document.createElement('tr');
            fila.innerHTML = `
                <td>${libro.IdLibro}</td>
                <td>${libro.Titulo}</td>
                <td>${libro.Autor}</td>
                <td>${libro.AnioPublicacion ?? ''}</td>
                <td><button class="btn btn-danger btn-sm">Eliminar</button></td>`;
            fila.querySelector('button').addEventListener('click', () => eliminarLibro(libro));
            tableBody.appendChild(fila);
        });
    }

    // Pide confirmación, envía el DELETE y vuelve a cargar la tabla
    async function eliminarLibro(libro) {
        if (!confirm(`¿Eliminar "${libro.Titulo}"?`)) return;
        try {
            const respuesta = await fetch(`${API_URL}/${libro.IdLibro}`, { method: 'DELETE' });
            if (!respuesta.ok) throw new Error('Error ' + respuesta.status);
            await fetchLibros(searchInput.value.trim());
        } catch (error) {
            alert('No se pudo eliminar el libro.');
        }
    }

    // Buscar con el botón o con Enter (vacío = todos)
    searchButton.addEventListener('click', () => fetchLibros(searchInput.value.trim()));
    searchInput.addEventListener('keyup', e => {
        if (e.key === 'Enter') fetchLibros(searchInput.value.trim());
    });

    fetchLibros(); // Carga inicial sin término de búsqueda

});
