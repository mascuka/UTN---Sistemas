import { DataTypes } from 'sequelize';
import sequelize from '../db/db.js';

const Reserva = sequelize.define('Reserva', {
    idReserva: { type: DataTypes.INTEGER, autoIncrement: true, primaryKey: true },
    fechaReserva: { type: DataTypes.DATE, allowNull: false },
    nombreJugador: { type: DataTypes.STRING(30), allowNull: false, validate: { len: [1, 30] } },
    numeroCancha: { type: DataTypes.INTEGER, allowNull: false },
    cantidadHoras: { type: DataTypes.INTEGER, allowNull: false },
    pagada: { type: DataTypes.BOOLEAN, allowNull: false },
    importe: { type: DataTypes.DECIMAL(10, 2) }
}, {
    tableName: 'Reservas',
    timestamps: false
});

export default Reserva;
