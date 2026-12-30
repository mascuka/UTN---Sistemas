document.addEventListener('DOMContentLoaded', () => {

    const API_URL = 'http://localhost:3000/api/pacientes'; // URL de la API de pacientes

    // Elementos del HTML
    const tableBody = document.getElementById('patientsTableBody');
    const noPatients = document.getElementById('no-patients-message');
    const statusMessage = document.getElementById('statusMessage');
    const searchInput = document.getElementById('searchInput');
    const searchButton = document.getElementById('searchButton');
    const addButton = document.getElementById('addButton');
    const formContainer = document.getElementById('formContainer');
    const formTitle = document.getElementById('formTitle');
    const form = document.getElementById('patientForm');
    const formError = document.getElementById('formError');
    const cancelButton = document.getElementById('cancelButton');
    const campoId = document.getElementById('patientId');
    const campoMascota = document.getElementById('nombreMascota');
    const campoPropietario = document.getElementById('propietario');
    const campoTelefono = document.getElementById('telefono');

    // Obtener todos los pacientes (o los filtrados por propietario)
    async function fetchPacientes(propietario = '') {
        statusMessage.textContent = 'Cargando...';
        try {
            const url = propietario ? `${API_URL}?propietario=${encodeURIComponent(propietario)}` : API_URL;
            const respuesta = await fetch(url);
            if (!respuesta.ok) throw new Error('Error ' + respuesta.status);
            renderPacientes(await respuesta.json());
            statusMessage.textContent = '';
        } catch (error) {
            statusMessage.textContent = 'No se pudo conectar con el servidor.';
        }
    }

    function renderPacientes(pacientes) {
        tableBody.innerHTML = '';
        noPatients.style.display = pacientes.length ? 'none' : 'block';
        pacientes.forEach(p => {
            const fila = document.createElement('tr');
            fila.innerHTML = `
                <td>${p.IdPaciente}</td>
                <td>${p.NombreMascota}</td>
                <td>${p.Propietario}</td>
                <td>${p.Telefono ?? ''}</td>
                <td>
                    <button class="btn btn-warning btn-sm me-1 btn-modificar">Modificar</button>
                    <button class="btn btn-danger btn-sm btn-eliminar">Eliminar</button>
                </td>`;
            fila.querySelector('.btn-modificar').addEventListener('click', () => editarPaciente(p.IdPaciente));
            fila.querySelector('.btn-eliminar').addEventListener('click', () => eliminarPaciente(p));
            tableBody.appendChild(fila);
        });
    }

    // Modificar: trae el paciente por id y lo carga en el formulario
    async function editarPaciente(id) {
        const respuesta = await fetch(`${API_URL}/${id}`);
        if (!respuesta.ok) return alert('No se encontró el paciente.');
        const p = await respuesta.json();
        abrirFormulario('Modificar paciente', p);
    }

    function abrirFormulario(titulo, p = {}) {
        formTitle.textContent = titulo;
        campoId.value = p.IdPaciente ?? '';
        campoMascota.value = p.NombreMascota ?? '';
        campoPropietario.value = p.Propietario ?? '';
        campoTelefono.value = p.Telefono ?? '';
        formError.textContent = '';
        formContainer.style.display = 'block';
    }

    function cerrarFormulario() {
        form.reset();
        formContainer.style.display = 'none';
    }

    // Guardar: valida, y hace PUT (modificar) o POST (agregar)
    form.addEventListener('submit', async e => {
        e.preventDefault();
        const datos = {
            NombreMascota: campoMascota.value.trim(),
            Propietario: campoPropietario.value.trim(),
            Telefono: campoTelefono.value.trim() || null
        };
        if (!datos.NombreMascota || !datos.Propietario) {
            formError.textContent = 'Mascota y Propietario son obligatorios.';
            return;
        }
        const id = campoId.value;
        const respuesta = await fetch(id ? `${API_URL}/${id}` : API_URL, {
            method: id ? 'PUT' : 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(datos)
        });
        if (!respuesta.ok) {
            formError.textContent = 'No se pudo guardar.';
            return;
        }
        cerrarFormulario();
        fetchPacientes(searchInput.value.trim());
    });

    // Eliminar con confirmación
    async function eliminarPaciente(p) {
        if (!confirm(`¿Eliminar a ${p.NombreMascota}?`)) return;
        const respuesta = await fetch(`${API_URL}/${p.IdPaciente}`, { method: 'DELETE' });
        if (!respuesta.ok) return alert('No se pudo eliminar.');
        fetchPacientes(searchInput.value.trim());
    }

    searchButton.addEventListener('click', () => fetchPacientes(searchInput.value.trim()));
    searchInput.addEventListener('keyup', e => { if (e.key === 'Enter') fetchPacientes(searchInput.value.trim()); });
    addButton.addEventListener('click', () => abrirFormulario('Agregar paciente'));
    cancelButton.addEventListener('click', cerrarFormulario);

    // Cargar la lista inicial de pacientes cuando el DOM esté listo
    fetchPacientes();

}); // Fin DOMContentLoaded
