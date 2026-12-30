import { Op } from 'sequelize';
import Reserva from '../models/reserva.js';

// Todas las reservas, por fecha y cancha
async function getAll() {
    return await Reserva.findAll({ order: [['fechaReserva', 'ASC'], ['numeroCancha', 'ASC']] });
}

// Solo las de jugadores cuyo nombre COMIENZA con el valor recibido
async function getAllByJugador(jugador) {
    return await Reserva.findAll({
        where: { nombreJugador: { [Op.startsWith]: jugador } },
        order: [['fechaReserva', 'ASC'], ['numeroCancha', 'ASC']]
    });
}

export default { getAll, getAllByJugador };
