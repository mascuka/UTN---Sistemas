import express from 'express';
import sequelize from './data/database.js';
import localesRouter from './routes/locales.routes.js';

const app = express();
const PORT = 3000;

app.use(express.static('public'));

// Programar endpoints aquí
app.use('/api/locales', localesRouter);

(async function start() {
    // Validar conexión a la base de datos.
    try {
        await sequelize.authenticate();
        console.log('Conectado a la base de datos');
    } catch (error) {
        console.error('No se pudo conectar a la base de datos:', error.message);
        process.exit(1);
    }

    // Iniciar el servidor
    app.listen(PORT, () => {
        console.log(`Servidor iniciado y escuchando en el puerto ${PORT}`);
    });
})();
