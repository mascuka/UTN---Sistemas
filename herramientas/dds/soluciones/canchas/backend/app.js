import express from 'express';
import cors from 'cors';
import sequelize from './db/db.js';
import Reserva from './models/reserva.js';
import reservasRouter from './routes/reservas.routes.js';

const app = express();
const PORT = 3000;

app.use(cors());
app.use(express.json());
app.use('/api/reservas', reservasRouter);

// La base es en memoria: hay que crear la tabla y cargar los datos al arrancar
async function iniciarBase() {
    await sequelize.sync({ force: true });
    await Reserva.bulkCreate([
        { fechaReserva: '2025-04-28 13:00', nombreJugador: 'Lucía Torres', numeroCancha: 1, cantidadHoras: 1, pagada: false },
        { fechaReserva: '2025-04-28 14:00', nombreJugador: 'Marcos Díaz', numeroCancha: 2, cantidadHoras: 1, pagada: false },
        { fechaReserva: '2025-04-28 15:00', nombreJugador: 'Martina Sosa', numeroCancha: 1, cantidadHoras: 1, pagada: false },
        { fechaReserva: '2025-04-28 16:00', nombreJugador: 'Pablo Ríos', numeroCancha: 2, cantidadHoras: 2, pagada: false },
        { fechaReserva: '2025-04-28 17:00', nombreJugador: 'Mateo Vega', numeroCancha: 1, cantidadHoras: 1, pagada: true, importe: 18000 },
        { fechaReserva: '2025-04-28 18:00', nombreJugador: 'Sofía Luna', numeroCancha: 2, cantidadHoras: 1, pagada: true, importe: 18000 },
        { fechaReserva: '2025-04-28 19:00', nombreJugador: 'Andrés Paz', numeroCancha: 1, cantidadHoras: 2, pagada: true, importe: 35000 },
        { fechaReserva: '2025-04-28 20:00', nombreJugador: 'Olga Ortiz', numeroCancha: 2, cantidadHoras: 3, pagada: false }
    ]);
}

iniciarBase().then(() => {
    app.listen(PORT, () => console.log(`Servidor escuchando en http://localhost:${PORT}`));
});
