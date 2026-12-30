import { Sequelize } from 'sequelize';

// Base de datos en memoria: se crea vacía cada vez que arranca el servidor
const sequelize = new Sequelize({ dialect: 'sqlite', storage: ':memory:', logging: false });

export default sequelize;
