import { DataTypes } from 'sequelize';
import sequelize from '../data/database.js';

// 1. Modelo StarbucksStore mapeado a la tabla STARBUCKS_DIRECTORY
const StarbucksStore = sequelize.define('StarbucksStore', {
    storeNumber: { type: DataTypes.TEXT, primaryKey: true, field: 'STORE_NUMBER' },
    storeName: { type: DataTypes.TEXT, field: 'STORE_NAME' },
    streetAddress: { type: DataTypes.TEXT, field: 'STREET_ADDRESS' },
    city: { type: DataTypes.TEXT, field: 'CITY' },
    province: { type: DataTypes.TEXT, field: 'PROVINCE' },
    country: { type: DataTypes.TEXT, field: 'COUNTRY' },
    postcode: { type: DataTypes.TEXT, field: 'POSTCODE' },
    longitude: { type: DataTypes.REAL, field: 'LONGITUDE' },
    latitude: { type: DataTypes.REAL, field: 'LATITUDE' }
}, {
    tableName: 'STARBUCKS_DIRECTORY',
    timestamps: false
});

export default StarbucksStore;
