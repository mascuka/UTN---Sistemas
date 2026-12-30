const { DataTypes } = require('sequelize');

const AutoModel = (sequelize) => {
    return sequelize.define(
        'auto',
        {
            id: { type: DataTypes.INTEGER, autoIncrement: true, primaryKey: true },
            anio: { type: DataTypes.INTEGER, allowNull: false },
            fabricante: { type: DataTypes.STRING, allowNull: false },
            modelo: { type: DataTypes.STRING, allowNull: false },
            categoria: { type: DataTypes.STRING, allowNull: false }
        },
        {
            timestamps: false,
            tableName: 'autos'
        }
    );
};

module.exports = AutoModel;
