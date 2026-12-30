const API = '/api/locales';

const tbody = document.getElementById('bodyTablaLocales');
const form = document.getElementById('formFiltro');
const txtTexto = document.getElementById('texto');
const selHemisferio = document.getElementById('hemisferio');

// Trae los locales (con o sin filtros) y reemplaza las filas de la tabla
async function cargarLocales(texto = '', hemisferio = '') {
    const params = new URLSearchParams();
    if (texto) params.append('texto', texto);
    if (hemisferio) params.append('hemisferio', hemisferio);
    const url = params.toString() ? `${API}?${params}` : API;

    const respuesta = await fetch(url);
    const locales = await respuesta.json();

    tbody.innerHTML = '';
    locales.forEach(l => {
        const fila = document.createElement('tr');
        fila.innerHTML = `
            <td>${l.nombre}</td>
            <td>${l.direccion}</td>
            <td>${l.ciudad}</td>
            <td>${l.pais}</td>
            <td>${l.semiHemisferio}</td>`;
        tbody.appendChild(fila);
    });
}

// Botón Filtrar: no recarga la página, usa los dos filtros
form.addEventListener('submit', e => {
    e.preventDefault();
    cargarLocales(txtTexto.value.trim(), selHemisferio.value);
});

// Carga inicial: los primeros 15
cargarLocales();
