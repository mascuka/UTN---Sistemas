import { Sequelize } from 'sequelize';

// 2. Sequelize conectado a la base que viene en data/
const sequelize = new Sequelize({
    dialect: 'sqlite',
    storage: './data/db.sqlite',
    logging: false
});

export default sequelize;
