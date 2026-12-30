const API = 'http://localhost:3000/api/reservas';
const tbody = document.getElementById('tbodyReservas');

// 2025/4/28 - 15 (año/mes/día - hora).
// Sequelize guarda las fechas en UTC: se leen con getUTC... para ver la hora cargada.
function formatearFecha(texto) {
    const f = new Date(texto);
    return `${f.getUTCFullYear()}/${f.getUTCMonth() + 1}/${f.getUTCDate()} - ${f.getUTCHours()}`;
}

async function recuperarReservas(jugador = '') {
    const url = jugador ? `${API}?jugador=${encodeURIComponent(jugador)}` : API;
    const respuesta = await fetch(url);
    const reservas = await respuesta.json();
    tbody.innerHTML = '';
    reservas.forEach(r => {
        const importe = r.importe
            ? Number(r.importe).toLocaleString('es-AR', { style: 'currency', currency: 'ARS' })
            : '';
        tbody.innerHTML += `
            <tr>
                <td>${r.idReserva}</td>
                <td>${formatearFecha(r.fechaReserva)}</td>
                <td>${r.nombreJugador}</td>
                <td>${r.numeroCancha}</td>
                <td>${r.cantidadHoras}</td>
                <td>${r.pagada ? 'SI' : 'NO'}</td>
                <td>${importe}</td>
            </tr>`;
    });
}

document.getElementById('formBuscar').addEventListener('submit', e => {
    e.preventDefault();
    recuperarReservas(document.getElementById('txtJugador').value.trim());
});

recuperarReservas();
