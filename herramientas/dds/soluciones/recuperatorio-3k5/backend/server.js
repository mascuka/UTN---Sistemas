const express = require('express');
const cors = require('cors');

const PORT = 3001;

// Middlewares de Express.js
const app = express();
app.use(express.json());
app.use(cors());

const db = require('./app/db/setup');
db.iniciar();

// Rutas (con Express Router)
app.use('/api/autos', require('./app/routes/autos.routes'));
app.use('/api/categorias', require('./app/routes/categorias.routes'));

app.listen(PORT, () => {
    console.log(`
    El servidor está corriendo en el puerto ${PORT} 
    `)
});
