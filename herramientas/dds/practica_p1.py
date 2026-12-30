# Práctica por partes del 1º parcial de DDS (backend con Express y Sequelize): arma practica/dds-p1/ejercicios.json.
# Los ejercicios de backend se corren en la página con el Node de práctica (practica/node/node.js) y se les hacen los
# pedidos de "pruebas". Los dominios son los del parcial y los simulacros: Recuperatorio 3K5 (autos), Parcial 3K4
# (libros), Veterinaria, Canchas y Starbucks. Las soluciones son nuestras; las pruebas se revisan con probar_practica.js.
#   python3 herramientas/dds/practica_p1.py && node herramientas/dds/probar_practica.js
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from practica_comun import ejemplo, arch, ro, chk, get, prueba, guardar

RAIZ = os.path.join(os.path.dirname(__file__), "..", "..")
RECU, LIB, VET, CAN, STAR = "Recuperatorio 3K5 · Autos", "Parcial 3K4 · Libros", "Simulacro · Veterinaria", "Simulacro · Canchas", "Simulacro · Starbucks"

# ============ Recuperatorio 3K5: autos (CommonJS, Express Router) ============
AUTO_INI = r"""
const { DataTypes } = require('sequelize');

const AutoModel = (sequelize) => {
    return sequelize.define(
        'auto',
        {
            id: { type: DataTypes.INTEGER, autoIncrement: true, primaryKey: true },
            // Completá con las columnas de la tabla autos (ver el enunciado):
            // anio (int), fabricante (varchar), modelo (varchar), categoria (varchar)
        },
        {
            timestamps: false,
            tableName: 'autos'
        }
    );
};

module.exports = AutoModel;
"""
AUTO_SOL = r"""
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
"""
CAT_INI = r"""
const { DataTypes } = require('sequelize');

const CategoriaModel = (sequelize) => {
    return sequelize.define(
        'categoria',
        {
            id: { type: DataTypes.INTEGER, autoIncrement: true, primaryKey: true },
            // Completá con la columna que falta de la tabla categorias
        },
        {
            timestamps: false,
            tableName: 'categorias'
        }
    );
};

module.exports = CategoriaModel;
"""
CAT_SOL = CAT_INI.replace("            // Completá con la columna que falta de la tabla categorias\n",
                          "            descripcion: { type: DataTypes.STRING, allowNull: false }\n")
SETUP = r"""
// La base del parcial (datos/autos.db) ya trae los datos. Acá se arma con algunos autos para probar.
const { Sequelize } = require('sequelize');
const AutoModel = require('../models/auto.model');
const CategoriaModel = require('../models/categoria.model');

const sequelize = new Sequelize({
    dialect: 'sqlite',
    storage: './datos/autos.db',
    logging: false
});

const Autos = AutoModel(sequelize);
const Categorias = CategoriaModel(sequelize);

const iniciar = async () => {
    await sequelize.sync({ force: true });
    await Categorias.bulkCreate(['SUV', 'Sedan', 'Coupe', 'Pickup', 'Van/Minivan', 'Convertible', 'Hatchback', 'Wagon']
        .map(descripcion => ({ descripcion })));
    await Autos.bulkCreate([
        { anio: 2020, fabricante: 'Audi', modelo: 'Q3', categoria: 'SUV' },
        { anio: 2021, fabricante: 'Toyota', modelo: 'Tacoma Access Cab', categoria: 'Pickup' },
        { anio: 2019, fabricante: 'Toyota', modelo: 'Tundra', categoria: 'Pickup' },
        { anio: 2018, fabricante: 'Ford', modelo: 'Ranger', categoria: 'Pickup' },
        { anio: 2022, fabricante: 'Honda', modelo: 'Civic', categoria: 'Sedan' },
        { anio: 2017, fabricante: 'Volkswagen', modelo: 'Golf', categoria: 'Hatchback' }
    ]);
};

module.exports = { iniciar, Autos, Categorias };
"""
R_CAB = r"""
const express = require('express');
const { Op } = require('sequelize');
const { Autos } = require('../db/setup');

const router = express.Router();
"""
R_41 = r"""
// 4.1 GET /api/autos -> todos los autos
router.get('/', async (req, res) => {
    const autos = await Autos.findAll();
    res.json(autos);
});
"""
R_42 = r"""
// 4.2 GET /api/autos/:categoria?fabricante=...&modelo=...  ("contiene": LIKE %texto%)
router.get('/:categoria', async (req, res) => {
    const where = { categoria: req.params.categoria };
    if (req.query.fabricante) where.fabricante = { [Op.like]: `%${req.query.fabricante}%` };
    if (req.query.modelo) where.modelo = { [Op.like]: `%${req.query.modelo}%` };
    const autos = await Autos.findAll({ where });
    res.json(autos);
});
"""
R_43 = r"""
// 4.3 POST /api/autos -> crea un auto con los datos del body
router.post('/', async (req, res) => {
    try {
        const { anio, fabricante, modelo, categoria } = req.body;
        const auto = await Autos.create({ anio, fabricante, modelo, categoria });
        res.status(201).json(auto);
    } catch (err) {
        res.status(400).json({ error: err.message });
    }
});
"""
R_44 = r"""
// 4.4 PUT /api/autos/:id -> actualiza un auto
router.put('/:id', async (req, res) => {
    const auto = await Autos.findByPk(req.params.id);
    if (!auto) return res.status(404).json({ error: 'Auto no encontrado' });
    try {
        await auto.update(req.body);
        res.json(auto);
    } catch (err) {
        res.status(400).json({ error: err.message });
    }
});
"""
R_45 = r"""
// 4.5 DELETE /api/autos/:id -> elimina un auto
router.delete('/:id', async (req, res) => {
    const borrados = await Autos.destroy({ where: { id: req.params.id } });
    if (!borrados) return res.status(404).json({ error: 'Auto no encontrado' });
    res.sendStatus(204);
});
"""
R_PIE = "\nmodule.exports = router;\n"
TODO = {
    "42": "\n// 4.2 GET /api/autos/:categoria -> los autos de esa categoría.\n//     Con ?fabricante=... y/o ?modelo=..., además los que CONTIENEN ese texto\n",
    "43": "\n// 4.3 POST /api/autos -> crea un auto con los datos del body (201; si faltan datos, 400)\n",
    "44": "\n// 4.4 PUT /api/autos/:id -> actualiza el auto (404 si no existe)\n",
    "45": "\n// 4.5 DELETE /api/autos/:id -> elimina el auto (204; 404 si no existe)\n",
}
def rutas_autos(hechas, falta=None):
    secc = {"41": R_41, "42": R_42, "43": R_43, "44": R_44, "45": R_45}
    t = R_CAB + "".join(secc[k] for k in hechas)
    if falta:
        t += TODO[falta]
    return t + R_PIE
RUTAS_AUTOS = rutas_autos(["41", "42", "43", "44", "45"])
RUTAS_CAT = r"""
const express = require('express');
const { Categorias } = require('../db/setup');

const router = express.Router();

// 4.6 GET /api/categorias -> todas las categorías
router.get('/', async (req, res) => {
    const categorias = await Categorias.findAll();
    res.json(categorias);
});

module.exports = router;
"""
SERVER_INI = r"""
const express = require('express');
const cors = require('cors');

const PORT = 3001;

// Middlewares de Express.js
const app = express();
app.use(express.json());
app.use(cors());

const db = require('./app/db/setup');
db.iniciar();

// Acá van las rutas: /api/autos y /api/categorias (con Express Router)


app.listen(PORT, () => {
    console.log(`El servidor está corriendo en el puerto ${PORT}`);
});
"""
SERVER_SOL = r"""
const express = require('express');
const cors = require('cors');
const autosRouter = require('./app/routes/autos.routes');
const categoriasRouter = require('./app/routes/categorias.routes');

const PORT = 3001;

// Middlewares de Express.js
const app = express();
app.use(express.json());
app.use(cors());

const db = require('./app/db/setup');
db.iniciar();

// Cada router atiende lo que empieza con su prefijo
app.use('/api/autos', autosRouter);
app.use('/api/categorias', categoriasRouter);

app.listen(PORT, () => {
    console.log(`El servidor está corriendo en el puerto ${PORT}`);
});
"""
def autos(editable, inicial, solucion):
    """Los archivos del recuperatorio: el editable primero, los demás para mirar."""
    todos = [("app/routes/autos.routes.js", RUTAS_AUTOS), ("server.js", SERVER_SOL), ("app/models/auto.model.js", AUTO_SOL),
             ("app/models/categoria.model.js", CAT_SOL), ("app/routes/categorias.routes.js", RUTAS_CAT), ("app/db/setup.js", SETUP)]
    return [arch(editable, inicial, solucion)] + [ro(n, t) for n, t in todos if n != editable]

# ============ Parcial 3K4: libros (todo en index.js, como el proyecto inicial) ============
LIB_DB = r"""
// El modelo y los datos iniciales, como en el index.js del proyecto inicial (acá aparte, para que index.js quede corto)
const { Sequelize, DataTypes } = require('sequelize');

const sequelize = new Sequelize({ dialect: 'sqlite', storage: './libros.sqlite', logging: false });

const Libro = sequelize.define('Libro', {
    IdLibro: { type: DataTypes.INTEGER, primaryKey: true, autoIncrement: true, allowNull: false },
    Titulo: { type: DataTypes.STRING, allowNull: false },
    Autor: { type: DataTypes.STRING, allowNull: false },
    AnioPublicacion: { type: DataTypes.INTEGER }
});

async function iniciar() {
    await sequelize.sync({ force: true });
    await Libro.bulkCreate([
        { Titulo: 'Cien años de soledad', Autor: 'Gabriel García Márquez', AnioPublicacion: 1967 },
        { Titulo: 'Don Quijote de la Mancha', Autor: 'Miguel de Cervantes', AnioPublicacion: 1605 },
        { Titulo: '1984', Autor: 'George Orwell', AnioPublicacion: 1949 },
        { Titulo: 'Orgullo y prejuicio', Autor: 'Jane Austen', AnioPublicacion: 1813 },
        { Titulo: 'El gran Gatsby', Autor: 'F. Scott Fitzgerald', AnioPublicacion: 1925 },
        { Titulo: 'El principito', Autor: 'Antoine de Saint-Exupéry', AnioPublicacion: 1943 },
        { Titulo: 'El hobbit', Autor: 'J.R.R. Tolkien', AnioPublicacion: 1937 },
        { Titulo: 'Rayuela', Autor: 'Julio Cortázar', AnioPublicacion: 1963 }
    ]);
}

module.exports = { Libro, iniciar };
"""
L_CAB = r"""
const express = require('express');
const cors = require('cors');
const { Op } = require('sequelize');   // para la búsqueda
const { Libro, iniciar } = require('./db');

const app = express();
const port = 3000;

app.use(cors());
app.use(express.json());

app.get('/', (req, res) => {
    res.send('¡Backend de libros funcionando!');
});
"""
L_GET = r"""
// GET /api/libros            -> todos los libros, ordenados por IdLibro
// GET /api/libros?search=... -> los que tienen ese texto en el Titulo
app.get('/api/libros', async (req, res) => {
    try {
        const { search } = req.query;
        const where = search ? { Titulo: { [Op.like]: `%${search}%` } } : {};
        const libros = await Libro.findAll({ where, order: [['IdLibro', 'ASC']] });
        res.json(libros);
    } catch (error) {
        res.status(500).json({ error: 'Error al obtener los libros' });
    }
});
"""
L_DEL = r"""
// DELETE /api/libros/:id -> elimina un libro por su IdLibro
app.delete('/api/libros/:id', async (req, res) => {
    try {
        const borrados = await Libro.destroy({ where: { IdLibro: req.params.id } });
        if (borrados === 0) {
            return res.status(404).json({ error: 'Libro no encontrado' });
        }
        res.json({ mensaje: 'Libro eliminado' });
    } catch (error) {
        res.status(500).json({ error: 'Error al eliminar el libro' });
    }
});
"""
L_PIE = r"""
iniciar().then(() => {
    app.listen(port, () => console.log(`Backend de libros en http://localhost:${port}`));
});
"""

# ============ Veterinaria (index.js con las rutas; modelo aparte) ============
VET_DB = r"""
const { Sequelize } = require('sequelize');

// Configuración de Sequelize con SQLite
const sequelize = new Sequelize({ dialect: 'sqlite', storage: './veterinaria.sqlite', logging: false });

module.exports = sequelize;
"""
VET_MOD_INI = r"""
const { DataTypes } = require('sequelize');
const sequelize = require('../db');

// El modelo Paciente: IdPaciente (clave autoincremental), NombreMascota y Propietario (obligatorios)
// y Telefono (opcional)
const Paciente = sequelize.define('Paciente', {

});

module.exports = Paciente;
"""
VET_MOD = r"""
const { DataTypes } = require('sequelize');
const sequelize = require('../db');

// El modelo Paciente: IdPaciente (clave autoincremental), NombreMascota y Propietario (obligatorios)
// y Telefono (opcional)
const Paciente = sequelize.define('Paciente', {
    IdPaciente: { type: DataTypes.INTEGER, primaryKey: true, autoIncrement: true, allowNull: false },
    NombreMascota: { type: DataTypes.STRING, allowNull: false },
    Propietario: { type: DataTypes.STRING, allowNull: false },
    Telefono: { type: DataTypes.STRING }
});

module.exports = Paciente;
"""
VET_DATOS = r"""
// Crea la tabla y carga los pacientes de ejemplo (como seedDatabase en el proyecto inicial)
const sequelize = require('./db');
const Paciente = require('./models/paciente');

async function iniciar() {
    await sequelize.sync({ force: true });
    await Paciente.bulkCreate([
        { NombreMascota: 'Firulais', Propietario: 'Ana Gómez', Telefono: '3511234567' },
        { NombreMascota: 'Michi', Propietario: 'Carlos Pérez', Telefono: '3517654321' },
        { NombreMascota: 'Luna', Propietario: 'Mariana López' },
        { NombreMascota: 'Rocky', Propietario: 'Jorge Díaz', Telefono: '3415550000' }
    ]);
}

module.exports = iniciar;
"""
V_CAB = r"""
const express = require('express');
const cors = require('cors');
const { Op } = require('sequelize');
const Paciente = require('./models/paciente');
const iniciar = require('./datos');

const app = express();
const port = 3000;

app.use(cors());
app.use(express.json());
"""
V_GET = r"""
// GET /api/pacientes                 -> todos
// GET /api/pacientes?propietario=... -> los que tienen ese texto en Propietario
app.get('/api/pacientes', async (req, res) => {
    try {
        const { propietario } = req.query;
        const where = propietario ? { Propietario: { [Op.like]: `%${propietario}%` } } : {};
        const pacientes = await Paciente.findAll({ where, order: [['IdPaciente', 'ASC']] });
        res.json(pacientes);
    } catch (error) {
        res.status(500).json({ error: 'Error al obtener los pacientes' });
    }
});
"""
V_ID = r"""
// GET /api/pacientes/:id -> uno solo (404 si no existe)
app.get('/api/pacientes/:id', async (req, res) => {
    try {
        const paciente = await Paciente.findByPk(req.params.id);
        if (!paciente) return res.status(404).json({ error: 'Paciente no encontrado' });
        res.json(paciente);
    } catch (error) {
        res.status(500).json({ error: 'Error al obtener el paciente' });
    }
});
"""
V_POST = r"""
// POST /api/pacientes -> alta (201; 400 si faltan datos obligatorios)
app.post('/api/pacientes', async (req, res) => {
    try {
        const { NombreMascota, Propietario, Telefono } = req.body;
        const nuevo = await Paciente.create({ NombreMascota, Propietario, Telefono });
        res.status(201).json(nuevo);
    } catch (error) {
        res.status(400).json({ error: 'Datos inválidos: NombreMascota y Propietario son obligatorios' });
    }
});
"""
V_PUT = r"""
// PUT /api/pacientes/:id -> modifica con los datos del body (404 si no existe)
app.put('/api/pacientes/:id', async (req, res) => {
    try {
        const paciente = await Paciente.findByPk(req.params.id);
        if (!paciente) return res.status(404).json({ error: 'Paciente no encontrado' });
        const { NombreMascota, Propietario, Telefono } = req.body;
        await paciente.update({ NombreMascota, Propietario, Telefono });
        res.json(paciente);
    } catch (error) {
        res.status(400).json({ error: 'Datos inválidos' });
    }
});
"""
V_PIE = r"""
iniciar().then(() => {
    app.listen(port, () => console.log(`Backend de la veterinaria en http://localhost:${port}`));
});
"""
V_TODO = {
    "id": "\n// GET /api/pacientes/:id -> un paciente por su IdPaciente (404 si no existe)\n",
    "post": "\n// POST /api/pacientes -> da de alta un paciente con los datos del body (201; 400 si faltan datos)\n",
    "put": "\n// PUT /api/pacientes/:id -> modifica el paciente con los datos del body (404 si no existe)\n",
}
def vete(hechas, falta=None):
    secc = {"get": V_GET, "id": V_ID, "post": V_POST, "put": V_PUT}
    return V_CAB + "".join(secc[k] for k in hechas) + (V_TODO[falta] if falta else "") + V_PIE
VET_INDEX = vete(["get", "id", "post", "put"])
def vet_archivos(editable, inicial, solucion):
    todos = [("index.js", VET_INDEX), ("models/paciente.js", VET_MOD), ("datos.js", VET_DATOS), ("db.js", VET_DB)]
    return [arch(editable, inicial, solucion)] + [ro(n, t) for n, t in todos if n != editable]

# ============ Canchas (ES modules, con un service) ============
CAN_DB = r"""
import { Sequelize } from 'sequelize';

// Base de datos en memoria: se crea vacía cada vez que arranca el servidor
const sequelize = new Sequelize({ dialect: 'sqlite', storage: ':memory:', logging: false });

export default sequelize;
"""
CAN_MOD_INI = r"""
import { DataTypes } from 'sequelize';
import sequelize from '../db/db.js';

// Tabla Reservas (sin createdAt ni updatedAt):
//   idReserva      entero, clave primaria autoincremental
//   fechaReserva   fecha y hora, obligatoria
//   nombreJugador  texto de hasta 30 caracteres, obligatorio
//   numeroCancha   entero, obligatorio
//   cantidadHoras  entero, obligatorio
//   pagada         sí / no, obligatorio
//   importe        decimal (10, 2), opcional
const Reserva = sequelize.define('Reserva', {

});

export default Reserva;
"""
CAN_MOD = r"""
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
"""
CAN_SERV_INI = r"""
import { Op } from 'sequelize';
import Reserva from '../models/reserva.js';

// Todas las reservas, por fecha y cancha
async function getAll() {
    return await Reserva.findAll({ order: [['fechaReserva', 'ASC'], ['numeroCancha', 'ASC']] });
}

// Solo las de jugadores cuyo nombre COMIENZA con el valor recibido (mismo orden)
async function getAllByJugador(jugador) {

}

export default { getAll, getAllByJugador };
"""
CAN_SERV = r"""
import { Op } from 'sequelize';
import Reserva from '../models/reserva.js';

// Todas las reservas, por fecha y cancha
async function getAll() {
    return await Reserva.findAll({ order: [['fechaReserva', 'ASC'], ['numeroCancha', 'ASC']] });
}

// Solo las de jugadores cuyo nombre COMIENZA con el valor recibido (mismo orden)
async function getAllByJugador(jugador) {
    return await Reserva.findAll({
        where: { nombreJugador: { [Op.startsWith]: jugador } },
        order: [['fechaReserva', 'ASC'], ['numeroCancha', 'ASC']]
    });
}

export default { getAll, getAllByJugador };
"""
CAN_RUTAS = r"""
import express from 'express';
import reservasService from '../services/reservas.service.js';

const router = express.Router();

// GET /api/reservas            -> todas
// GET /api/reservas?jugador=.. -> las de jugadores que empiezan con ese texto
router.get('/', async (req, res) => {
    try {
        const { jugador } = req.query;
        const reservas = jugador
            ? await reservasService.getAllByJugador(jugador)
            : await reservasService.getAll();
        res.json(reservas);
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

export default router;
"""
CAN_APP = r"""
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
"""
def can_archivos(editable, inicial, solucion):
    todos = [("services/reservas.service.js", CAN_SERV), ("models/reserva.js", CAN_MOD), ("routes/reservas.routes.js", CAN_RUTAS), ("app.js", CAN_APP), ("db/db.js", CAN_DB)]
    return [arch(editable, inicial, solucion)] + [ro(n, t) for n, t in todos if n != editable]

# ============ Starbucks (ES modules; la tabla grande de la cátedra, acá con 19 locales) ============
STAR_DB = r"""
import { Sequelize } from 'sequelize';

// En el simulacro: storage: './data/db.sqlite' (la base ya trae la tabla STARBUCKS_DIRECTORY)
const sequelize = new Sequelize({ dialect: 'sqlite', storage: './data/db.sqlite', logging: false });

export default sequelize;
"""
STAR_MOD = r"""
import { DataTypes } from 'sequelize';
import sequelize from '../data/database.js';

// El modelo StarbucksStore mapeado a la tabla STARBUCKS_DIRECTORY (field: el nombre de la columna)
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
"""
STAR_PAISES = r"""
// El diccionario de la cátedra tiene todos los países; acá, los de los datos de prueba
const countries = { AR: 'Argentina', CL: 'Chile', ES: 'España', US: 'Estados Unidos', MX: 'México', JP: 'Japón', AU: 'Australia', CN: 'China' };

export default countries;
"""
STAR_APP = r"""
import express from 'express';
import sequelize from './data/database.js';
import StarbucksStore from './models/starbucksStore.js';
import localesRouter from './routes/locales.routes.js';

const app = express();
app.use(express.json());
app.use(express.static('public'));
app.use('/api/locales', localesRouter);

// La base del simulacro tiene más de 25.000 locales; para probar alcanza con estos
const L = (n, nombre, dir, ciudad, pais, lat, lon) => ({ storeNumber: String(n), storeName: nombre, streetAddress: dir, city: ciudad, country: pais, latitude: lat, longitude: lon });
async function iniciar() {
    await sequelize.sync({ force: true });
    await StarbucksStore.bulkCreate([
        L(1, 'Patio Olmos', 'Vélez Sarsfield 361', 'Cordoba', 'AR', -31.42, -64.19),
        L(2, 'Nuevocentro', 'Duarte Quirós 1400', 'Cordoba', 'AR', -31.41, -64.21),
        L(3, 'Dino Mall', 'Rancagua 2250', 'Cordoba', 'AR', -31.36, -64.15),
        L(4, 'Alto Palermo', 'Santa Fe 3253', 'Buenos Aires', 'AR', -34.59, -58.41),
        L(5, 'Plaza de Mayo', 'Bolívar 1', 'Buenos Aires', 'AR', -34.61, -58.37),
        L(6, 'Costanera Center', 'Andrés Bello 2425', 'Santiago', 'CL', -33.42, -70.61),
        L(7, 'Plaza Cordoba', 'Av. 1 y Calle 5', 'Cordoba', 'MX', 18.89, -96.93),
        L(8, 'Pike Place', '1912 Pike Pl', 'Seattle', 'US', 47.61, -122.34),
        L(9, 'Times Square', '1585 Broadway', 'New York', 'US', 40.76, -73.98),
        L(10, 'Gran Vía', 'Gran Vía 28', 'Madrid', 'ES', 40.42, -3.70),
        L(11, 'Plaza Catalunya', 'Plaça de Catalunya 3', 'Barcelona', 'ES', 41.39, 2.17),
        L(12, 'Rambla Alicante', 'Rambla de Méndez Núñez 5', 'Alicante', 'ES', 38.35, -0.48),
        L(13, 'Shibuya Tsutaya', '21-6 Udagawacho', 'Tokyo', 'JP', 35.66, 139.70),
        L(14, 'Ginza', '6-10-1 Ginza', 'Tokyo', 'JP', 35.67, 139.76),
        L(15, 'Pitt Street', '200 Pitt St', 'Sydney', 'AU', -33.87, 151.21),
        L(16, 'Melbourne Central', '211 La Trobe St', 'Melbourne', 'AU', -37.81, 144.96),
        L(17, 'Shanghai Roastery', '789 Nanjing Rd', 'Shanghai', 'CN', 31.23, 121.47),
        L(18, 'Obelisco', 'Corrientes 1000', 'Buenos Aires', 'AR', -34.60, -58.38),
        L(19, 'Buen Pastor', 'Hipólito Yrigoyen 325', 'Cordoba', 'AR', -31.42, -64.18)
    ]);
}

iniciar().then(() => app.listen(3000, () => console.log('Servidor en http://localhost:3000')));
"""
STAR_RUTAS_INI = r"""
import express from 'express';
import { Op } from 'sequelize';
import StarbucksStore from '../models/starbucksStore.js';
import countries from '../data/countries.js';

const router = express.Router();

const NOMBRES = { NE: 'Noreste', NO: 'Noroeste', SE: 'Sudeste', SO: 'Sudoeste' };

// Latitud positiva = Norte, negativa = Sur; longitud positiva = Este, negativa = Oeste.
// Devuelve el texto del semihemisferio, por ejemplo 'Sudoeste (SO)'
function semiHemisferio(lat, lon) {

}

// GET /api/locales                              -> los primeros 15 locales
// GET /api/locales?texto=...&hemisferio=NE|NO|SE|SO -> los primeros 15 que cumplan los filtros
//   texto: que el nombre (storeName) o la ciudad (city) lo contengan
// Cada local se devuelve como { nombre, direccion, ciudad, pais (nombre completo), semiHemisferio }
router.get('/', async (req, res) => {

});

export default router;
"""
STAR_RUTAS = r"""
import express from 'express';
import { Op } from 'sequelize';
import StarbucksStore from '../models/starbucksStore.js';
import countries from '../data/countries.js';

const router = express.Router();

const NOMBRES = { NE: 'Noreste', NO: 'Noroeste', SE: 'Sudeste', SO: 'Sudoeste' };

// Latitud positiva = Norte, negativa = Sur; longitud positiva = Este, negativa = Oeste.
// Devuelve el texto del semihemisferio, por ejemplo 'Sudoeste (SO)'
function semiHemisferio(lat, lon) {
    const sigla = (lat >= 0 ? 'N' : 'S') + (lon >= 0 ? 'E' : 'O');
    return `${NOMBRES[sigla]} (${sigla})`;
}

// GET /api/locales                              -> los primeros 15 locales
// GET /api/locales?texto=...&hemisferio=NE|NO|SE|SO -> los primeros 15 que cumplan los filtros
//   texto: que el nombre (storeName) o la ciudad (city) lo contengan
// Cada local se devuelve como { nombre, direccion, ciudad, pais (nombre completo), semiHemisferio }
router.get('/', async (req, res) => {
    try {
        const { texto, hemisferio } = req.query;
        const where = {};
        if (texto) {
            where[Op.or] = [
                { storeName: { [Op.like]: `%${texto}%` } },
                { city: { [Op.like]: `%${texto}%` } }
            ];
        }
        if (hemisferio && NOMBRES[hemisferio]) {
            where.latitude = hemisferio[0] === 'N' ? { [Op.gte]: 0 } : { [Op.lt]: 0 };
            where.longitude = hemisferio[1] === 'E' ? { [Op.gte]: 0 } : { [Op.lt]: 0 };
        }
        const locales = await StarbucksStore.findAll({ where, limit: 15 });
        res.json(locales.map(l => ({
            nombre: l.storeName,
            direccion: l.streetAddress,
            ciudad: l.city,
            pais: countries[l.country] ?? l.country,
            semiHemisferio: semiHemisferio(l.latitude, l.longitude)
        })));
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

export default router;
"""

# ============ Frontend con fetch (se revisa el código, no se corre) ============
LIBFRONT_INI = r"""
document.addEventListener('DOMContentLoaded', () => {

    const API_URL = 'http://localhost:3000/api/libros';

    const searchInput = document.getElementById('searchInput');
    const searchButton = document.getElementById('searchButton');
    const tableBody = document.getElementById('booksTableBody');
    const noBooksMessage = document.getElementById('noBooksMessage');

    // 1. Trae los libros (todos, o los que tienen searchTerm en el título) y llama a renderLibros
    async function fetchLibros(searchTerm = '') {

    }

    // 2. Una fila <tr> por libro en tableBody (IdLibro, Titulo, Autor, AnioPublicacion).
    //    Si no hay ninguno, se muestra noBooksMessage
    function renderLibros(libros) {

    }

    // 3. El botón Buscar


    fetchLibros(); // Carga inicial sin término de búsqueda

});
"""
LIBFRONT_SOL = r"""
document.addEventListener('DOMContentLoaded', () => {

    const API_URL = 'http://localhost:3000/api/libros';

    const searchInput = document.getElementById('searchInput');
    const searchButton = document.getElementById('searchButton');
    const tableBody = document.getElementById('booksTableBody');
    const noBooksMessage = document.getElementById('noBooksMessage');

    // 1. Trae los libros (todos, o los que tienen searchTerm en el título) y llama a renderLibros
    async function fetchLibros(searchTerm = '') {
        const url = searchTerm ? `${API_URL}?search=${encodeURIComponent(searchTerm)}` : API_URL;
        const respuesta = await fetch(url);
        const libros = await respuesta.json();
        renderLibros(libros);
    }

    // 2. Una fila <tr> por libro en tableBody (IdLibro, Titulo, Autor, AnioPublicacion).
    //    Si no hay ninguno, se muestra noBooksMessage
    function renderLibros(libros) {
        tableBody.innerHTML = '';
        noBooksMessage.style.display = libros.length === 0 ? 'block' : 'none';
        libros.forEach(libro => {
            const fila = document.createElement('tr');
            fila.innerHTML = `
                <td>${libro.IdLibro}</td>
                <td>${libro.Titulo}</td>
                <td>${libro.Autor}</td>
                <td>${libro.AnioPublicacion ?? ''}</td>`;
            tableBody.appendChild(fila);
        });
    }

    // 3. El botón Buscar
    searchButton.addEventListener('click', () => fetchLibros(searchInput.value.trim()));

    fetchLibros(); // Carga inicial sin término de búsqueda

});
"""
LIBDEL_INI = LIBFRONT_SOL.replace("""                <td>${libro.AnioPublicacion ?? ''}</td>`;
            tableBody.appendChild(fila);""", """                <td>${libro.AnioPublicacion ?? ''}</td>
                <td><button class="btn btn-danger btn-sm">Eliminar</button></td>`;
            // 4. Que el botón llame a eliminarLibro(libro)

            tableBody.appendChild(fila);""").replace("""    // 3. El botón Buscar""", """    // 5. Pide confirmación, manda el DELETE a /api/libros/:id y vuelve a cargar la tabla
    async function eliminarLibro(libro) {

    }

    // 3. El botón Buscar""")
LIBDEL_SOL = LIBDEL_INI.replace("""            // 4. Que el botón llame a eliminarLibro(libro)
""", """            // 4. Que el botón llame a eliminarLibro(libro)
            fila.querySelector('button').addEventListener('click', () => eliminarLibro(libro));""").replace("""    async function eliminarLibro(libro) {

    }""", """    async function eliminarLibro(libro) {
        if (!confirm(`¿Eliminar "${libro.Titulo}"?`)) return;
        const respuesta = await fetch(`${API_URL}/${libro.IdLibro}`, { method: 'DELETE' });
        if (!respuesta.ok) return alert('No se pudo eliminar el libro.');
        await fetchLibros(searchInput.value.trim());
    }""")
VETFRONT_INI = r"""
const API = 'http://localhost:3000/api/pacientes';

// Lee el formulario y guarda: si patientId tiene un id, modifica (PUT /api/pacientes/:id);
// si está vacío, da de alta (POST /api/pacientes). Después oculta el formulario y recarga la tabla.
// Si el backend responde con error (400), muestra el mensaje en formError.
async function guardarPaciente(e) {
    e.preventDefault();
    const id = document.getElementById('patientId').value;
    const paciente = {
        NombreMascota: document.getElementById('nombreMascota').value.trim(),
        Propietario: document.getElementById('propietario').value.trim(),
        Telefono: document.getElementById('telefono').value.trim()
    };

}

document.getElementById('formPaciente').addEventListener('submit', guardarPaciente);
"""
VETFRONT_SOL = VETFRONT_INI.replace("""        Telefono: document.getElementById('telefono').value.trim()
    };

}""", """        Telefono: document.getElementById('telefono').value.trim()
    };
    const respuesta = await fetch(id ? `${API}/${id}` : API, {
        method: id ? 'PUT' : 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(paciente)
    });
    if (!respuesta.ok) {
        const datos = await respuesta.json();
        document.getElementById('formError').textContent = datos.error;
        return;
    }
    ocultarFormulario();
    await cargarPacientes();
}""")
VETFRONT_RO = r"""
// (lo que ya está hecho en veterinaria.js)
const tbody = document.getElementById('patientsTableBody');

async function cargarPacientes() {
    const respuesta = await fetch(API);
    const pacientes = await respuesta.json();
    tbody.innerHTML = pacientes.map(p => `
        <tr><td>${p.IdPaciente}</td><td>${p.NombreMascota}</td><td>${p.Propietario}</td><td>${p.Telefono ?? ''}</td></tr>`).join('');
}

function ocultarFormulario() {
    document.getElementById('formCard').hidden = true;
    document.getElementById('formError').textContent = '';
}
"""
CANFRONT_INI = r"""
const API = 'http://localhost:3000/api/reservas';
const tbody = document.getElementById('tbodyReservas');

// 1. La fecha como pide el enunciado: 2025/4/28 - 15 (año/mes/día - hora)
function formatearFecha(texto) {

}

// 2. Trae las reservas (todas, o las del jugador que empieza con ese texto: ?jugador=...)
//    y arma una fila por reserva: id, fecha, jugador, cancha, horas, pagada (SI / NO) e importe
async function recuperarReservas(jugador = '') {

}

// 3. El formulario de búsqueda: al enviarlo, busca sin recargar la página
document.getElementById('formBuscar').addEventListener('submit', e => {

});

recuperarReservas();
"""
CANFRONT_SOL = r"""
const API = 'http://localhost:3000/api/reservas';
const tbody = document.getElementById('tbodyReservas');

// 1. La fecha como pide el enunciado: 2025/4/28 - 15 (año/mes/día - hora)
//    Sequelize guarda las fechas en UTC: se leen con getUTC... para ver la hora cargada
function formatearFecha(texto) {
    const f = new Date(texto);
    return `${f.getUTCFullYear()}/${f.getUTCMonth() + 1}/${f.getUTCDate()} - ${f.getUTCHours()}`;
}

// 2. Trae las reservas (todas, o las del jugador que empieza con ese texto: ?jugador=...)
//    y arma una fila por reserva: id, fecha, jugador, cancha, horas, pagada (SI / NO) e importe
async function recuperarReservas(jugador = '') {
    const url = jugador ? `${API}?jugador=${encodeURIComponent(jugador)}` : API;
    const respuesta = await fetch(url);
    const reservas = await respuesta.json();
    tbody.innerHTML = reservas.map(r => `
        <tr>
            <td>${r.idReserva}</td>
            <td>${formatearFecha(r.fechaReserva)}</td>
            <td>${r.nombreJugador}</td>
            <td>${r.numeroCancha}</td>
            <td>${r.cantidadHoras}</td>
            <td>${r.pagada ? 'SI' : 'NO'}</td>
            <td>${r.importe ?? ''}</td>
        </tr>`).join('');
}

// 3. El formulario de búsqueda: al enviarlo, busca sin recargar la página
document.getElementById('formBuscar').addEventListener('submit', e => {
    e.preventDefault();
    recuperarReservas(document.getElementById('txtJugador').value.trim());
});

recuperarReservas();
"""

# ================================ Las partes ================================
P = []

# ---- 1. El modelo ----
P.append({"id": "modelo", "titulo": "El modelo con Sequelize", "corto": "El modelo", "pestana": "Modelo",
  "explicacion": "Cada tabla de la base es un modelo: `sequelize.define` con una columna por campo (`DataTypes.INTEGER`, `STRING`…), `allowNull: false` en lo obligatorio, y las opciones `tableName` y `timestamps: false`.",
  "leccion": {
    "que": "Un **modelo** de Sequelize describe una tabla: su nombre, cada columna con su tipo y las opciones. Con el modelo ya no se escribe SQL: `Autos.findAll()` hace el `SELECT` y `Autos.create({...})` el `INSERT`.\nEn el parcial, el proyecto inicial trae el modelo a medio hacer (solo el `id`) y el enunciado dice qué columnas faltan. Vale 10 puntos.",
    "consta": [
      ["sequelize.define", "`sequelize.define('auto', { columnas }, { opciones })`. El proyecto inicial lo envuelve en una función que recibe `sequelize`; `setup.js` la llama: `const Autos = AutoModel(sequelize)`."],
      ["La clave primaria", "`id: { type: DataTypes.INTEGER, autoIncrement: true, primaryKey: true }`."],
      ["Las columnas", "Una por campo de la tabla. int → `INTEGER`; varchar → `STRING`; decimal → `DECIMAL` o `FLOAT`; fecha → `DATE` (o `DATEONLY`); sí/no → `BOOLEAN`."],
      ["allowNull: false", "El dato es obligatorio: si falta, `create` tira `SequelizeValidationError` y la ruta responde 400."],
      ["Las opciones", "`tableName: 'autos'`: la tabla que ya está en la base. `timestamps: false`: sin `createdAt` ni `updatedAt`, que esa tabla no tiene."],
      ["La exportación", "`module.exports = AutoModel;` (o `export default` si el proyecto usa `import`)."]
    ],
    "ejemplo": ejemplo("app/models/auto.model.js", "Recuperatorio 3K5", r"""
const { DataTypes } = require('sequelize');

const AutoModel = (sequelize) => {  ⟦1⟧
    return sequelize.define(  ⟦1⟧
        'auto',  ⟦1⟧
        {
            id: { type: DataTypes.INTEGER, autoIncrement: true, primaryKey: true },  ⟦2⟧
            anio: { type: DataTypes.INTEGER, allowNull: false },  ⟦3⟧
            fabricante: { type: DataTypes.STRING, allowNull: false },  ⟦4⟧
            modelo: { type: DataTypes.STRING, allowNull: false },  ⟦3⟧
            categoria: { type: DataTypes.STRING, allowNull: false }  ⟦3⟧
        },
        {
            timestamps: false,  ⟦5⟧
            tableName: 'autos'  ⟦5⟧
        }
    );
};

module.exports = AutoModel;  ⟦6⟧
"""),
    "ojo": [
      "Sin `timestamps: false`, Sequelize pide `createdAt` y `updatedAt` en cada consulta, y con la base del parcial (que no los tiene) falla con «no such column».",
      "Sin `tableName`, Sequelize arma el nombre de la tabla pluralizando en inglés el del modelo; con nombres en castellano puede no coincidir con la tabla que ya está. Ponelo siempre.",
      "`DataTypes` se importa de `sequelize`: `const { DataTypes } = require('sequelize');`.",
      "El nombre de cada columna tiene que ser **igual** al de la tabla (mayúsculas incluidas): `fabricante` no es `Fabricante`. Si querés otro nombre en el código, `field: 'NOMBRE_COLUMNA'` (como en Starbucks)."
    ],
    "parcial": "Recuperatorio 3K5: `auto` (id, anio, fabricante, modelo, categoria) y `categoria` (id, descripcion), 10 puntos. Simulacro Starbucks: `StarbucksStore` con `field:` para cada columna en mayúsculas. En el 3K4 (libros) y la veterinaria el modelo ya viene hecho en `index.js`."
  },
  "ejercicios": [
    {"id": "d1.1", "tema": RECU, "titulo": "el modelo `auto`", "tipo": "codigo", "principal": "server.js",
     "donde": "`app/models/auto.model.js` → las columnas que faltan",
     "consigna": "Completá el modelo `auto` con las columnas de la tabla `autos` del enunciado:\n- `id`: entero, clave primaria autoincremental (ya está).\n- `anio`: int.\n- `fabricante`, `modelo` y `categoria`: varchar.\n\nTodas obligatorias. Las demás pestañas (el `server.js` y las rutas ya resueltas) son para probarlo: tocá **Ejecutar** y mirá lo que devuelve cada pedido.",
     "datos": "La base arranca con 6 autos, por ejemplo `{ anio: 2019, fabricante: 'Toyota', modelo: 'Tundra', categoria: 'Pickup' }`.",
     "pasos": ["Una línea por columna, adentro del primer objeto y después del `id`.", "`anio: { type: DataTypes.INTEGER, allowNull: false }`", "`fabricante`, `modelo` y `categoria` igual, con `DataTypes.STRING`.", "Comas entre columnas (la última puede no llevar)."],
     "pistas": ["varchar → `DataTypes.STRING`; int → `DataTypes.INTEGER`.", "Sin `allowNull: false`, el `POST` sin fabricante crea igual el auto (con `null`) en vez de responder 400."],
     "archivos": autos("app/models/auto.model.js", AUTO_INI, AUTO_SOL),
     "pruebas": [
       get("/api/autos", "`GET /api/autos` devuelve los 6 autos con todos sus datos", status=200, cantidad=6, incluye={"fabricante": "Toyota", "modelo": "Tundra", "anio": 2019, "categoria": "Pickup"}),
       prueba("POST", "/api/autos", {"anio": 2023, "fabricante": "Fiat", "modelo": "Cronos", "categoria": "Sedan"}, "Un auto con todos los datos se crea (201)", status=201, igual={"fabricante": "Fiat", "modelo": "Cronos", "anio": 2023}),
       prueba("POST", "/api/autos", {"anio": 2023, "modelo": "Pulse", "categoria": "SUV"}, "Sin fabricante no se crea (400)", "Sin fabricante el auto no se tiene que crear: falta `allowNull: false`", status=400),
       prueba("POST", "/api/autos", {"fabricante": "Fiat", "modelo": "Pulse", "categoria": "SUV"}, "Sin año tampoco (400)", "Sin anio el auto no se tiene que crear: falta `allowNull: false`", status=400)
     ],
     "checks": [chk(r"anio\s*:\s*\{[^}]*DataTypes\.INTEGER", "`anio` es INTEGER", "`anio` tiene que ser `DataTypes.INTEGER`"),
                chk(r"timestamps\s*:\s*false", "Sin timestamps", "Falta `timestamps: false` en las opciones"),
                chk(r"tableName\s*:\s*['\"]autos['\"]", "Tabla `autos`", "Falta `tableName: 'autos'`")]},
    {"id": "d1.2", "tema": RECU, "titulo": "el modelo `categoria`", "tipo": "codigo", "principal": "server.js",
     "donde": "`app/models/categoria.model.js` → la columna que falta",
     "consigna": "Completá el modelo `categoria` con la columna que falta de la tabla `categorias`: `descripcion`, obligatoria.\n\nEl enunciado dice que `descripcion` es «int», pero en la base es texto (`'SUV'`, `'Pickup'`…): va como varchar.",
     "pasos": ["Después del `id`: `descripcion: { type: DataTypes.STRING, allowNull: false }`."],
     "pistas": ["Los datos mandan: `'SUV'` es un texto, así que es `STRING` aunque la tabla del enunciado diga int."],
     "archivos": autos("app/models/categoria.model.js", CAT_INI, CAT_SOL),
     "pruebas": [get("/api/categorias", "`GET /api/categorias` devuelve las 8 categorías con su descripción", status=200, cantidad=8, incluye={"descripcion": "SUV"})],
     "checks": [chk(r"descripcion\s*:\s*\{[^}]*DataTypes\.STRING", "`descripcion` es STRING", "`descripcion` tiene que ser `DataTypes.STRING` (los datos son textos)"),
                chk(r"descripcion\s*:\s*\{[^}]*allowNull\s*:\s*false", "`descripcion` obligatoria", "Falta `allowNull: false` en `descripcion`")]},
    {"id": "d1.3", "tema": VET, "titulo": "el modelo `Paciente`", "tipo": "codigo", "principal": "index.js",
     "donde": "`models/paciente.js` → las columnas",
     "consigna": "Escribí el modelo `Paciente` (en el proyecto inicial está en `index.js`; acá, en su archivo):\n- `IdPaciente`: entero, clave primaria autoincremental.\n- `NombreMascota` y `Propietario`: texto, obligatorios.\n- `Telefono`: texto, **opcional**.\n\nEste lleva `createdAt` y `updatedAt` (la tabla se crea con `sync`), así que no hace falta ninguna opción.",
     "pasos": ["`IdPaciente: { type: DataTypes.INTEGER, primaryKey: true, autoIncrement: true, allowNull: false }`", "`NombreMascota` y `Propietario` con `DataTypes.STRING` y `allowNull: false`.", "`Telefono: { type: DataTypes.STRING }`: sin `allowNull`, se puede dejar vacío."],
     "pistas": ["Si la clave no se llama `id`, hay que declararla: si no, Sequelize agrega una columna `id` aparte.", "Opcional = sin `allowNull: false` (por defecto acepta `null`)."],
     "archivos": vet_archivos("models/paciente.js", VET_MOD_INI, VET_MOD),
     "pruebas": [
       get("/api/pacientes", "Devuelve los 4 pacientes con sus datos", status=200, cantidad=4, incluye={"IdPaciente": 2, "NombreMascota": "Michi", "Propietario": "Carlos Pérez"}),
       prueba("POST", "/api/pacientes", {"NombreMascota": "Toby"}, "Sin propietario no se crea (400)", "Sin Propietario el paciente no se tiene que crear: falta `allowNull: false`", status=400),
       prueba("POST", "/api/pacientes", {"NombreMascota": "Toby", "Propietario": "Laura Ruiz"}, "Sin teléfono sí se crea (201)", "Sin Telefono el paciente se tiene que crear: el teléfono es opcional", status=201, igual={"IdPaciente": 5, "NombreMascota": "Toby"})
     ],
     "checks": [chk(r"IdPaciente\s*:\s*\{[^}]*primaryKey\s*:\s*true", "`IdPaciente` es la clave", "`IdPaciente` tiene que tener `primaryKey: true`"),
                chk(r"Telefono\s*:\s*\{[^}]*allowNull\s*:\s*false", "`Telefono` opcional", "`Telefono` es opcional: sacale `allowNull: false`", tipo="noContiene")]},
    {"id": "d1.4", "tema": CAN, "titulo": "el modelo `Reserva`, con más tipos", "tipo": "codigo", "principal": "app.js",
     "donde": "`models/reserva.js` → las columnas y las opciones",
     "consigna": "Escribí el modelo `Reserva` del simulacro de canchas con la tabla del comentario: fecha y hora, un texto de hasta 30 caracteres, enteros, un sí/no y un decimal (10, 2). La tabla se llama `Reservas` y no tiene `createdAt` ni `updatedAt`.\n\nEste proyecto usa `import` / `export` (ES modules).",
     "pasos": ["`idReserva`: `INTEGER`, `autoIncrement` y `primaryKey`.", "`fechaReserva`: `DataTypes.DATE`, obligatoria.", "`nombreJugador`: `DataTypes.STRING(30)`, obligatorio, y `validate: { len: [1, 30] }`.", "`numeroCancha` y `cantidadHoras`: `INTEGER`; `pagada`: `BOOLEAN`; los tres obligatorios.", "`importe`: `DataTypes.DECIMAL(10, 2)`, opcional.", "Opciones: `{ tableName: 'Reservas', timestamps: false }`."],
     "pistas": ["`STRING(30)` limita el largo en la base; `validate: { len: [1, 30] }` lo controla antes de guardar.", "Las opciones van en un **tercer** dato de `define`, después del objeto de columnas."],
     "archivos": can_archivos("models/reserva.js", CAN_MOD_INI, CAN_MOD),
     "pruebas": [get("/api/reservas", "Devuelve las 8 reservas con todos sus datos", status=200, cantidad=8, incluye={"nombreJugador": "Mateo Vega", "numeroCancha": 1, "cantidadHoras": 1, "pagada": True})],
     "checks": [chk(r"fechaReserva\s*:\s*\{[^}]*DataTypes\.DATE\b", "`fechaReserva` es DATE", "`fechaReserva` tiene que ser `DataTypes.DATE` (fecha y hora)"),
                chk(r"STRING\s*\(\s*30\s*\)", "Texto de hasta 30", "`nombreJugador` es `DataTypes.STRING(30)`"),
                chk(r"pagada\s*:\s*\{[^}]*DataTypes\.BOOLEAN", "`pagada` es BOOLEAN", "`pagada` tiene que ser `DataTypes.BOOLEAN`"),
                chk(r"DECIMAL\s*\(\s*10\s*,\s*2\s*\)", "Importe DECIMAL(10, 2)", "`importe` es `DataTypes.DECIMAL(10, 2)`"),
                chk(r"tableName\s*:\s*['\"]Reservas['\"]", "Tabla `Reservas`", "Falta `tableName: 'Reservas'`"),
                chk(r"timestamps\s*:\s*false", "Sin timestamps", "Falta `timestamps: false`")]},
    {"id": "d1.5", "tema": "Los tipos de datos", "titulo": "¿qué `DataTypes` va?", "tipo": "clasificacion",
     "pregunta": "¿Qué tipo de Sequelize le corresponde?",
     "consigna": "Para cada columna de una tabla, elegí el `DataTypes` que va en el modelo.",
     "opciones": ["INTEGER", "STRING", "DECIMAL", "DATE", "BOOLEAN"],
     "resumen": "int → **INTEGER**, varchar → **STRING**, decimal → **DECIMAL**, fecha → **DATE**, sí/no → **BOOLEAN**.",
     "items": [
       {"texto": "anio (int)", "respuesta": "INTEGER", "motivo": "Un número entero"},
       {"texto": "fabricante (varchar)", "respuesta": "STRING", "motivo": "varchar es texto"},
       {"texto": "importe (decimal 10, 2)", "respuesta": "DECIMAL", "motivo": "Con decimales fijos: `DECIMAL(10, 2)`"},
       {"texto": "fechaReserva (fecha y hora)", "respuesta": "DATE", "motivo": "`DATE` guarda fecha y hora; `DATEONLY`, solo la fecha"},
       {"texto": "pagada (sí / no)", "respuesta": "BOOLEAN", "motivo": "true o false"},
       {"texto": "IdLibro (clave autoincremental)", "respuesta": "INTEGER", "motivo": "Con `primaryKey: true` y `autoIncrement: true`"},
       {"texto": "Telefono ('3511234567')", "respuesta": "STRING", "motivo": "Aunque tenga números, no se hacen cuentas con él (y puede empezar con 0)"},
       {"texto": "descripcion de categoría ('SUV')", "respuesta": "STRING", "motivo": "Es texto, aunque el enunciado diga int"}
     ]}
  ]})

# ---- 2. El servidor con Express ----
P.append({"id": "express", "titulo": "El servidor con Express", "corto": "Express", "pestana": "Express",
  "explicacion": "`const app = express()`, los middlewares (`express.json()`, `cors()`), las rutas con `app.get(ruta, (req, res) => …)` y `app.listen(PUERTO)`. Las rutas de cada recurso van en un `express.Router()` que se monta con `app.use('/api/autos', router)`.",
  "leccion": {
    "que": "**Express** arma el servidor: recibe cada pedido HTTP (método + ruta), busca la función que lo atiende y esa función responde. Cada función recibe `req` (lo que llegó) y `res` (para responder).\nEn el parcial el `server.js` ya viene con lo básico; lo que falta es **montar las rutas**, y el enunciado pide que sea con **Express Router**.",
    "consta": [
      ["La app", "`const app = express();` crea el servidor."],
      ["Los middlewares", "`app.use(express.json())`: sin esto, `req.body` llega `undefined` en los POST y PUT. `app.use(cors())`: deja que el frontend (otro puerto) le pida datos."],
      ["Una ruta", "`app.get('/api/estado', (req, res) => { … })`: método, ruta y la función que responde."],
      ["La respuesta", "`res.json(datos)` (200 por defecto), `res.status(201).json(datos)`, `res.sendStatus(204)` (sin cuerpo)."],
      ["Los routers", "`app.use('/api/autos', autosRouter)`: todo lo que empieza con `/api/autos` lo atiende ese router; adentro, `router.get('/')` es `/api/autos`."],
      ["listen", "`app.listen(PORT, () => …)` deja el servidor escuchando. Va al final."]
    ],
    "ejemplo": ejemplo("server.js", "Recuperatorio 3K5", r"""
const express = require('express');
const cors = require('cors');
const autosRouter = require('./app/routes/autos.routes');  ⟦5⟧
const categoriasRouter = require('./app/routes/categorias.routes');  ⟦5⟧

const PORT = 3001;

const app = express();  ⟦1⟧
app.use(express.json());  ⟦2⟧
app.use(cors());  ⟦2⟧

const db = require('./app/db/setup');
db.iniciar();

app.use('/api/autos', autosRouter);  ⟦5⟧
app.use('/api/categorias', categoriasRouter);  ⟦5⟧

app.listen(PORT, () => {  ⟦6⟧
    console.log(`El servidor está corriendo en el puerto ${PORT}`);  ⟦6⟧
});  ⟦6⟧
"""),
    "ojo": [
      "Sin `app.use(express.json())` (o puesto **después** de las rutas), `req.body` es `undefined` y el `POST` explota con «Cannot destructure property…».",
      "Responder dos veces en el mismo pedido da «Cannot set headers after they are sent»: después de `res.status(404).json(...)` va un `return`.",
      "`router.get('/:categoria')` atrapa **cualquier** cosa después de `/api/autos/`: una ruta fija como `router.get('/buscar')` tiene que ir **antes**.",
      "El router se exporta (`module.exports = router;`) y en `server.js` se importa con la ruta relativa: `require('./app/routes/autos.routes')`."
    ],
    "parcial": "Recuperatorio 3K5: pide Express Router (`/api/autos` y `/api/categorias`) y suma 15 puntos de estructura. En el 3K4 y la veterinaria todo está en `index.js` y las rutas van con `app.get`, `app.post`…"
  },
  "ejercicios": [
    {"id": "d2.1", "tema": "Para arrancar", "titulo": "un servidor desde cero", "tipo": "codigo", "principal": "server.js",
     "donde": "`server.js` → el archivo entero",
     "consigna": "Escribí un servidor con Express que:\n- Lea JSON en el cuerpo de los pedidos y acepte CORS.\n- `GET /api/estado` responda `{ \"status\": \"OK\" }`.\n- `POST /api/eco` devuelva lo mismo que le mandaron en el cuerpo.\n- Quede escuchando en el puerto 3000.",
     "pasos": ["`const express = require('express');` y `const cors = require('cors');`", "`const app = express();`", "`app.use(express.json());` y `app.use(cors());`", "`app.get('/api/estado', (req, res) => res.json({ status: 'OK' }));`", "`app.post('/api/eco', (req, res) => res.json(req.body));`", "`app.listen(3000, () => console.log('Escuchando en el 3000'));`"],
     "pistas": ["Si `POST /api/eco` responde vacío, falta `express.json()`.", "La función de cada ruta recibe `(req, res)`, en ese orden."],
     "archivos": [arch("server.js", "// Un servidor con Express: GET /api/estado y POST /api/eco, en el puerto 3000\n\n", r"""
const express = require('express');
const cors = require('cors');

const app = express();
app.use(express.json());
app.use(cors());

app.get('/api/estado', (req, res) => {
    res.json({ status: 'OK' });
});

app.post('/api/eco', (req, res) => {
    res.json(req.body);
});

app.listen(3000, () => {
    console.log('Servidor escuchando en el puerto 3000');
});
""")],
     "pruebas": [
       get("/api/estado", "`GET /api/estado` responde `{ status: 'OK' }`", status=200, igual={"status": "OK"}),
       prueba("POST", "/api/eco", {"nombre": "Ana", "edad": 30}, "`POST /api/eco` devuelve lo que le mandaron", "`POST /api/eco` no devolvió lo que se le mandó: ¿falta `app.use(express.json())`?", status=200, igual={"nombre": "Ana", "edad": 30}),
       get("/api/otra", "Una ruta que no existe da 404", status=404)
     ],
     "checks": [chk(r"\.listen\s*\(\s*3000", "Escucha en el 3000", "Falta `app.listen(3000, ...)`"),
                chk(r"app\.use\s*\(\s*cors\s*\(\s*\)\s*\)", "Con CORS", "Falta `app.use(cors())`")]},
    {"id": "d2.2", "tema": RECU, "titulo": "montar los routers", "tipo": "codigo", "principal": "server.js",
     "donde": "`server.js` → importar y montar las rutas",
     "consigna": "Las rutas de autos y de categorías ya están escritas, cada una en su router (mirá las otras pestañas). Montalas en `server.js`:\n- Lo que empieza con `/api/autos`, al router de `app/routes/autos.routes.js`.\n- Lo que empieza con `/api/categorias`, al de `app/routes/categorias.routes.js`.",
     "pasos": ["Arriba: `const autosRouter = require('./app/routes/autos.routes');`", "Igual para `categoriasRouter`.", "Antes del `listen`: `app.use('/api/autos', autosRouter);`", "`app.use('/api/categorias', categoriasRouter);`"],
     "pistas": ["En `require` va la ruta relativa desde `server.js` (`./app/...`), sin el `.js`.", "Dentro del router, `router.get('/')` ya es `/api/autos`: el prefijo lo pone `app.use`."],
     "archivos": autos("server.js", SERVER_INI, SERVER_SOL),
     "pruebas": [
       get("/api/autos", "`GET /api/autos` llega al router de autos", "`GET /api/autos` no llegó al router de autos: falta `app.use('/api/autos', autosRouter)`", status=200, cantidad=6),
       get("/api/categorias", "`GET /api/categorias` llega al de categorías", "`GET /api/categorias` no llegó al router de categorías", status=200, cantidad=8),
       get("/api/autos/Pickup", "`GET /api/autos/Pickup` también: el router atiende todo lo que empieza con `/api/autos`", status=200, cantidad=3)
     ],
     "checks": [chk(r"require\s*\(\s*['\"]\./app/routes/autos\.routes(\.js)?['\"]\s*\)", "Importa el router de autos", "Falta `require('./app/routes/autos.routes')`"),
                chk(r"app\.use\s*\(\s*['\"]/api/autos['\"]", "Monta `/api/autos`", "Falta `app.use('/api/autos', ...)`")]},
    {"id": "d2.3", "tema": RECU, "titulo": "¿qué ruta atiende cada pedido?", "tipo": "clasificacion",
     "pregunta": "¿Qué función del router de autos lo atiende?",
     "consigna": "Con `app.use('/api/autos', router)` y, en el router, en este orden: `get('/')`, `get('/:categoria')`, `post('/')`, `put('/:id')` y `delete('/:id')`. ¿Qué función atiende cada pedido?",
     "opciones": ["get('/')", "get('/:categoria')", "post('/')", "put('/:id')", "delete('/:id')", "Ninguna: 404"],
     "resumen": "Express compara **método y ruta**, en el orden en que se definieron; lo que va después de `?` no cuenta para elegir la ruta.",
     "items": [
       {"texto": "GET /api/autos", "respuesta": "get('/')", "motivo": "El prefijo `/api/autos` lo saca `app.use`; queda `/`"},
       {"texto": "GET /api/autos/SUV", "respuesta": "get('/:categoria')", "motivo": "`req.params.categoria` vale `'SUV'`"},
       {"texto": "GET /api/autos/Pickup?fabricante=toyo", "respuesta": "get('/:categoria')", "motivo": "La parte del `?` va a `req.query`, no cambia la ruta"},
       {"texto": "GET /api/autos/3", "respuesta": "get('/:categoria')", "motivo": "Para un GET, el 3 es una categoría (que no tiene autos)"},
       {"texto": "POST /api/autos", "respuesta": "post('/')", "motivo": "Mismo camino que el GET, otro método"},
       {"texto": "PUT /api/autos/3", "respuesta": "put('/:id')", "motivo": "`req.params.id` vale `'3'` (texto)"},
       {"texto": "DELETE /api/autos", "respuesta": "Ninguna: 404", "motivo": "El delete necesita el `/:id`"},
       {"texto": "POST /api/autos/3", "respuesta": "Ninguna: 404", "motivo": "No hay `post('/:id')`"}
     ]}
  ]})

# ---- 3. GET con filtros ----
P.append({"id": "filtros", "titulo": "Listar con filtros: req.query y Op", "corto": "GET con filtros", "pestana": "Filtros",
  "explicacion": "Lo que va después de `?` llega en `req.query`; lo de la ruta (`/:categoria`), en `req.params`. Con eso se arma el `where`: igual, `Op.like` con `%texto%` (contiene) u `Op.startsWith` (empieza con). Y `order`, `limit`.",
  "leccion": {
    "que": "El endpoint que más puntos vale es siempre un **listado con filtros**: `GET /api/autos/Pickup?fabricante=toyo&modelo=taco`. Se arma un objeto `where` con una condición por filtro, y solo si el filtro vino.\nEl recuperatorio le da 30 de 100 puntos.",
    "consta": [
      ["req.params", "Lo que va en la ruta: con `router.get('/:categoria')`, `GET /api/autos/SUV` trae `req.params.categoria === 'SUV'`."],
      ["req.query", "Lo que va después de `?`: `?fabricante=toyo` trae `req.query.fabricante === 'toyo'`. Si no vino, es `undefined`."],
      ["El where", "`const where = { categoria: req.params.categoria };` y después, **si vino** cada filtro, se le agrega su condición."],
      ["Op.like", "«Contiene»: `{ [Op.like]: `%${texto}%` }`. En SQLite no distingue mayúsculas (toyo encuentra Toyota). «Empieza con»: `Op.startsWith` (o `Op.like` con `${texto}%`)."],
      ["La consulta", "`await Autos.findAll({ where })`; se le puede sumar `order: [['IdLibro', 'ASC']]` y `limit: 15`."],
      ["La respuesta", "`res.json(autos)`: una lista, vacía si no hay ninguno (sigue siendo 200)."]
    ],
    "ejemplo": ejemplo("app/routes/autos.routes.js", "Recuperatorio 3K5 · endpoint 4.2", r"""
const { Op } = require('sequelize');

router.get('/:categoria', async (req, res) => {
    const where = { categoria: req.params.categoria };  ⟦1⟧
    if (req.query.fabricante) where.fabricante = { [Op.like]: `%${req.query.fabricante}%` };  ⟦4⟧
    if (req.query.modelo) where.modelo = { [Op.like]: `%${req.query.modelo}%` };  ⟦4⟧
    const autos = await Autos.findAll({ where });  ⟦5⟧
    res.json(autos);  ⟦6⟧
});
"""),
    "ojo": [
      "`Op` se importa de `sequelize`: `const { Op } = require('sequelize');`. Sin eso, «Op is not defined».",
      "`{ [Op.like]: ... }` lleva corchetes: la clave es el símbolo `Op.like`, no el texto «Op.like».",
      "Sin los `%`, `Op.like` busca el texto **exacto**: `toyo` no encuentra `Toyota`.",
      "Un filtro que no vino no se pone en el `where`: `{ fabricante: { [Op.like]: '%undefined%' } }` no encuentra nada.",
      "«Contiene» es `%texto%`; «empieza con» es `texto%` u `Op.startsWith`. Leé bien cuál pide el enunciado (en canchas era «comienza con»)."
    ],
    "parcial": "Recuperatorio 3K5: autos por categoría con `fabricante` y `modelo` que contengan (30 puntos). 3K4: libros con `?search=` en el título. Canchas: reservas de jugadores que **empiezan** con. Starbucks: texto en nombre **o** ciudad (`Op.or`), hemisferio por el signo de latitud y longitud, y los primeros 15."
  },
  "ejercicios": [
    {"id": "d3.1", "tema": RECU, "titulo": "autos por categoría, fabricante y modelo", "tipo": "codigo", "principal": "server.js",
     "donde": "`app/routes/autos.routes.js` → el endpoint 4.2",
     "consigna": "Escribí `GET /api/autos/:categoria`: los autos de esa categoría. Si además vienen `fabricante` y/o `modelo` en la query, solo los que **contienen** ese texto.\n\n`GET /api/autos/Pickup?fabricante=toyo&modelo=taco` → los Pickup cuyo fabricante contiene «toyo» y el modelo contiene «taco».",
     "datos": "Hay 3 Pickup: Toyota Tacoma Access Cab, Toyota Tundra y Ford Ranger.",
     "pasos": ["`router.get('/:categoria', async (req, res) => { ... })`", "`const where = { categoria: req.params.categoria };`", "`if (req.query.fabricante) where.fabricante = { [Op.like]: `%${req.query.fabricante}%` };`", "Lo mismo para `modelo`.", "`const autos = await Autos.findAll({ where });` y `res.json(autos);`"],
     "pistas": ["`Op` ya está importado arriba.", "toyo tiene que encontrar Toyota: `%` adelante y atrás.", "Sin el `if`, cuando no viene el filtro el `where` busca «%undefined%»."],
     "archivos": autos("app/routes/autos.routes.js", rutas_autos(["41"], "42"), rutas_autos(["41", "42"])),
     "pruebas": [
       get("/api/autos/Pickup", "`/api/autos/Pickup` → los 3 Pickup", status=200, cantidad=3, todos={"categoria": "Pickup"}),
       get("/api/autos/SUV", "`/api/autos/SUV` → solo el Audi", status=200, cantidad=1, todos={"categoria": "SUV"}),
       get("/api/autos/Pickup?fabricante=toyo", "`?fabricante=toyo` → los 2 Toyota", status=200, cantidad=2, todos={"fabricante": "~toyo", "categoria": "Pickup"}),
       get("/api/autos/Pickup?fabricante=toyo&modelo=taco", "`?fabricante=toyo&modelo=taco` → solo la Tacoma", status=200, cantidad=1, todos={"modelo": "~taco"}),
       get("/api/autos/Pickup?modelo=r", "`?modelo=r` solo → Tundra y Ranger", status=200, cantidad=2),
       get("/api/autos/Wagon", "Una categoría sin autos → lista vacía", status=200, cantidad=0)
     ],
     "checks": [chk(r"\.get\s*\(\s*['\"]/:categoria['\"]", "Ruta `/:categoria`", "Falta `router.get('/:categoria', ...)`"),
                chk(r"Op\.like", "Usa `Op.like`", "«Contiene» se hace con `Op.like` y `%texto%`")]},
    {"id": "d3.2", "tema": LIB, "titulo": "buscar libros por título", "tipo": "codigo", "principal": "index.js",
     "donde": "`index.js` → `GET /api/libros`",
     "consigna": "Escribí `GET /api/libros`:\n- Sin nada, todos los libros ordenados por `IdLibro`.\n- Con `?search=texto`, solo los que tienen ese texto en el `Titulo`.\n- Si algo falla, 500 con `{ error: 'Error al obtener los libros' }`.\n\nEl modelo y los datos están en `db.js`.",
     "pasos": ["`app.get('/api/libros', async (req, res) => { try { ... } catch (error) { ... } })`", "`const { search } = req.query;`", "`const where = search ? { Titulo: { [Op.like]: `%${search}%` } } : {};`", "`const libros = await Libro.findAll({ where, order: [['IdLibro', 'ASC']] });`", "`res.json(libros);` y en el `catch`, `res.status(500).json({ error: '...' })`."],
     "pistas": ["Con `where: {}` trae todos.", "`order` es una lista de pares: `[['IdLibro', 'ASC']]`."],
     "archivos": [arch("index.js", L_CAB + "\n// GET /api/libros            -> todos los libros, ordenados por IdLibro\n// GET /api/libros?search=... -> los que tienen ese texto en el Titulo\n\n" + L_PIE, L_CAB + L_GET + L_PIE), ro("db.js", LIB_DB)],
     "pruebas": [
       get("/api/libros", "Sin filtro, los 8 libros por IdLibro", status=200, cantidad=8, orden="IdLibro"),
       get("/api/libros?search=el", "`?search=el` → los 4 que tienen «el»", status=200, cantidad=4, todos={"Titulo": "~el"}),
       get("/api/libros?search=EL", "Con mayúsculas, los mismos 4", status=200, cantidad=4),
       get("/api/libros?search=zzz", "`?search=zzz` → lista vacía", status=200, cantidad=0)
     ],
     "checks": [chk(r"req\.query", "Lee `req.query`", "El texto de búsqueda llega en `req.query.search`"),
                chk(r"order\s*:\s*\[\s*\[\s*['\"]IdLibro['\"]", "Ordena por IdLibro", "Falta `order: [['IdLibro', 'ASC']]`")]},
    {"id": "d3.3", "tema": CAN, "titulo": "reservas de jugadores que empiezan con…", "tipo": "codigo", "principal": "app.js",
     "donde": "`services/reservas.service.js` → `getAllByJugador`",
     "consigna": "Completá `getAllByJugador(jugador)` en el service: las reservas de los jugadores cuyo nombre **comienza** con el valor recibido, ordenadas por fecha y cancha (como `getAll`).\n\nLa ruta (`routes/reservas.routes.js`) ya llama al service cuando viene `?jugador=`.",
     "datos": "Jugadores: Lucía Torres, Marcos Díaz, Martina Sosa, Pablo Ríos, Mateo Vega, Sofía Luna, Andrés Paz y Olga Ortiz.",
     "pasos": ["`return await Reserva.findAll({ where: { ... }, order: [...] });`", "`where: { nombreJugador: { [Op.startsWith]: jugador } }`", "El mismo `order` que `getAll`."],
     "pistas": ["«Comienza con» no es «contiene»: `%Ortiz%` encontraría a Olga Ortiz buscando «Ortiz».", "`Op.startsWith` equivale a `LIKE 'texto%'`."],
     "archivos": can_archivos("services/reservas.service.js", CAN_SERV_INI, CAN_SERV),
     "pruebas": [
       get("/api/reservas", "Sin filtro, las 8 reservas por fecha", status=200, cantidad=8, orden="fechaReserva"),
       get("/api/reservas?jugador=Ma", "`?jugador=Ma` → Marcos, Martina y Mateo", status=200, cantidad=3, todos={"nombreJugador": "^Ma"}),
       get("/api/reservas?jugador=ma", "Con minúscula, los mismos 3", status=200, cantidad=3),
       get("/api/reservas?jugador=Ortiz", "`?jugador=Ortiz` → ninguna (Olga Ortiz no **empieza** con «Ortiz»)", "`?jugador=Ortiz` no tiene que traer nada: es «comienza con», no «contiene»", status=200, cantidad=0)
     ],
     "checks": [chk(r"nombreJugador", "Filtra por `nombreJugador`", "El filtro va sobre `nombreJugador`")]},
    {"id": "d3.4", "tema": STAR, "titulo": "locales con texto y semihemisferio", "tipo": "codigo", "principal": "app.js",
     "donde": "`routes/locales.routes.js` → `semiHemisferio` y `GET /api/locales`",
     "consigna": "Del simulacro Starbucks:\n1. `semiHemisferio(lat, lon)`: latitud ≥ 0 es Norte (N), si no Sur (S); longitud ≥ 0 es Este (E), si no Oeste (O). Devuelve, por ejemplo, `'Sudoeste (SO)'`.\n2. `GET /api/locales`: los primeros **15** locales. Con `?texto=`, los que lo tienen en el nombre **o** en la ciudad; con `?hemisferio=NE|NO|SE|SO`, los de ese semihemisferio (por el signo de latitud y longitud).\n3. Cada local va como `{ nombre, direccion, ciudad, pais, semiHemisferio }`, con el nombre completo del país (`countries`).",
     "datos": "19 locales: 4 en Córdoba (AR), 1 en Córdoba (México), 3 en Buenos Aires, Santiago, Seattle, New York, Madrid, Barcelona, Alicante, Tokyo (2), Sydney, Melbourne y Shanghai.",
     "pasos": ["`const sigla = (lat >= 0 ? 'N' : 'S') + (lon >= 0 ? 'E' : 'O');` y `return `${NOMBRES[sigla]} (${sigla})`;`", "`const where = {};` y si vino `texto`: `where[Op.or] = [{ storeName: { [Op.like]: `%${texto}%` } }, { city: { [Op.like]: `%${texto}%` } }];`", "Si vino `hemisferio`: `where.latitude = hemisferio[0] === 'N' ? { [Op.gte]: 0 } : { [Op.lt]: 0 };` y lo mismo con `longitude` y `hemisferio[1] === 'E'`.", "`const locales = await StarbucksStore.findAll({ where, limit: 15 });`", "`res.json(locales.map(l => ({ nombre: l.storeName, direccion: l.streetAddress, ciudad: l.city, pais: countries[l.country] ?? l.country, semiHemisferio: semiHemisferio(l.latitude, l.longitude) })));`"],
     "pistas": ["«Nombre **o** ciudad»: `Op.or` con una lista de condiciones, puesto como clave del `where`: `where[Op.or] = [...]`.", "Córdoba de México está en el Norte y el Oeste: con `?texto=cordoba&hemisferio=SO` no tiene que aparecer.", "El país viene como código (`AR`): `countries['AR']` es `'Argentina'`."],
     "archivos": [arch("routes/locales.routes.js", STAR_RUTAS_INI, STAR_RUTAS), ro("app.js", STAR_APP), ro("models/starbucksStore.js", STAR_MOD), ro("data/countries.js", STAR_PAISES), ro("data/database.js", STAR_DB)],
     "pruebas": [
       get("/api/locales", "Sin filtros, los primeros 15", status=200, cantidad=15, incluye={"nombre": "Patio Olmos", "ciudad": "Cordoba", "pais": "Argentina", "semiHemisferio": "Sudoeste (SO)"}),
       get("/api/locales?texto=cordoba", "`?texto=cordoba` → los 5 de Córdoba (4 de Argentina y 1 de México)", status=200, cantidad=5),
       get("/api/locales?texto=cordoba&hemisferio=SO", "Con `hemisferio=SO`, sin el de México", status=200, cantidad=4, todos={"semiHemisferio": "Sudoeste (SO)", "pais": "Argentina"}),
       get("/api/locales?hemisferio=NE", "`?hemisferio=NE` → Barcelona, Tokyo y Shanghai", status=200, cantidad=4, todos={"semiHemisferio": "Noreste (NE)"}),
       get("/api/locales?texto=plaza", "`?texto=plaza` busca en el nombre: Plaza de Mayo, Plaza Cordoba y Plaza Catalunya", status=200, cantidad=3, todos={"nombre": "~plaza"})
     ],
     "checks": [chk(r"limit\s*:\s*15", "Los primeros 15", "Falta `limit: 15`"),
                chk(r"Op\.or", "Nombre o ciudad con `Op.or`", "«En el nombre o en la ciudad» se hace con `Op.or`")]}
  ]})

# ---- 4. Uno por id: req.params y 404 / códigos de estado ----
P.append({"id": "porid", "titulo": "Uno por id y los códigos de estado", "corto": "GET /:id y 404", "pestana": "Por id",
  "explicacion": "`GET /api/pacientes/:id` busca con `findByPk(req.params.id)`; si no está, `return res.status(404).json(...)`. Y qué código va en cada caso: 200, 201, 204, 400, 404 y 500.",
  "leccion": {
    "que": "Para traer **uno**, el id va en la ruta (`/api/pacientes/3`) y se busca por clave primaria con `findByPk`. Si no existe, `findByPk` devuelve `null`: hay que responder **404**, no un 200 vacío.\nEl código de estado es parte de la respuesta: los `.http` del parcial y el frontend lo miran.",
    "consta": [
      ["La ruta con :id", "`app.get('/api/pacientes/:id', ...)`: el número llega en `req.params.id` (como texto, `'3'`; `findByPk` lo acepta igual)."],
      ["findByPk", "`await Paciente.findByPk(req.params.id)`: el objeto, o `null` si no está."],
      ["El 404", "`if (!paciente) return res.status(404).json({ error: 'Paciente no encontrado' });` El `return` corta la función."],
      ["El 200", "`res.json(paciente)`: si no se dice otra cosa, es 200."],
      ["El try / catch", "Un error de la base (o de validación) cae en el `catch`: ahí va el 500 (o el 400 si son datos mal mandados)."]
    ],
    "ejemplo": ejemplo("index.js", "Simulacro Veterinaria", r"""
app.get('/api/pacientes/:id', async (req, res) => {  ⟦1⟧
    try {  ⟦5⟧
        const paciente = await Paciente.findByPk(req.params.id);  ⟦2⟧
        if (!paciente) return res.status(404).json({ error: 'Paciente no encontrado' });  ⟦3⟧
        res.json(paciente);  ⟦4⟧
    } catch (error) {  ⟦5⟧
        res.status(500).json({ error: 'Error al obtener el paciente' });  ⟦5⟧
    }  ⟦5⟧
});
"""),
    "ojo": [
      "Sin el `return` antes del 404, sigue y hace `res.json(null)`: «Cannot set headers after they are sent».",
      "`findAll({ where: { IdPaciente: id } })` devuelve una **lista** (`[{…}]`), no el objeto: para uno solo, `findByPk` o `findOne`.",
      "Sin `await`, `paciente` es una promesa (nunca `null`) y `res.json` manda `{}`."
    ],
    "parcial": "Veterinaria: `GET /api/pacientes/:id` para cargar el formulario de edición. Recuperatorio: el `PUT` y el `DELETE` buscan por id y responden 404 si no está."
  },
  "ejercicios": [
    {"id": "d4.1", "tema": VET, "titulo": "un paciente por id", "tipo": "codigo", "principal": "index.js",
     "donde": "`index.js` → `GET /api/pacientes/:id`",
     "consigna": "Escribí `GET /api/pacientes/:id`: el paciente con ese `IdPaciente`, o **404** con `{ error: 'Paciente no encontrado' }` si no existe. Si falla la base, 500.",
     "pasos": ["`app.get('/api/pacientes/:id', async (req, res) => { try { ... } catch (error) { ... } });`", "`const paciente = await Paciente.findByPk(req.params.id);`", "`if (!paciente) return res.status(404).json({ error: 'Paciente no encontrado' });`", "`res.json(paciente);`"],
     "pistas": ["`findByPk` busca por la clave primaria, se llame como se llame (`IdPaciente`).", "El `return` del 404 es lo que evita responder dos veces."],
     "archivos": vet_archivos("index.js", vete(["get"], "id"), vete(["get", "id"])),
     "pruebas": [
       get("/api/pacientes/2", "`/api/pacientes/2` → Michi", status=200, igual={"IdPaciente": 2, "NombreMascota": "Michi"}),
       get("/api/pacientes/4", "`/api/pacientes/4` → Rocky", status=200, igual={"IdPaciente": 4, "NombreMascota": "Rocky"}),
       get("/api/pacientes/99", "`/api/pacientes/99` → 404", "Un id que no existe tiene que dar 404", status=404, igual={"error": "Paciente no encontrado"}),
       get("/api/pacientes?propietario=ana", "El listado sigue andando: `?propietario=ana` → 2", status=200, cantidad=2)
     ],
     "checks": [chk(r"findByPk\s*\(\s*req\.params\.id\s*\)", "`findByPk(req.params.id)`", "Buscá con `Paciente.findByPk(req.params.id)`")]},
    {"id": "d4.2", "tema": "Los códigos de estado", "titulo": "¿qué código responde?", "tipo": "clasificacion",
     "pregunta": "¿Qué código de estado tiene que responder?",
     "consigna": "Para cada caso, el código HTTP que corresponde.",
     "opciones": ["200", "201", "204", "400", "404", "500"],
     "resumen": "**2xx** salió bien (200 con datos, 201 creado, 204 sin cuerpo); **4xx** el pedido está mal (400 datos, 404 no existe); **5xx** falló el servidor.",
     "items": [
       {"texto": "GET /api/autos/Wagon, sin autos de esa categoría", "respuesta": "200", "motivo": "Una lista vacía es una respuesta válida"},
       {"texto": "POST /api/autos con todos los datos", "respuesta": "201", "motivo": "Created: `res.status(201).json(auto)`"},
       {"texto": "DELETE /api/autos/2 que lo borró (sin cuerpo)", "respuesta": "204", "motivo": "No Content: `res.sendStatus(204)`"},
       {"texto": "POST /api/autos sin fabricante", "respuesta": "400", "motivo": "Bad Request: el `create` falla por `allowNull: false`"},
       {"texto": "PUT /api/autos/99 (no existe)", "respuesta": "404", "motivo": "`findByPk` devolvió `null`"},
       {"texto": "GET /api/autoss (ruta mal escrita)", "respuesta": "404", "motivo": "Ninguna ruta coincide: Express responde «Cannot GET»"},
       {"texto": "La base no se pudo abrir y salta el catch del GET", "respuesta": "500", "motivo": "Internal Server Error: el problema es del servidor"},
       {"texto": "PUT /api/pacientes/2 que lo modificó y devuelve el paciente", "respuesta": "200", "motivo": "OK con el dato actualizado"}
     ]},
    {"id": "d4.3", "tema": "Lo que llega en el pedido", "titulo": "¿params, query o body?", "tipo": "clasificacion",
     "pregunta": "¿Dónde llega ese dato?",
     "consigna": "Con rutas como `router.get('/:categoria')` y `router.put('/:id')`, ¿en qué parte de `req` llega cada dato?",
     "opciones": ["req.params", "req.query", "req.body"],
     "resumen": "**params**: lo de la ruta (`/:id`); **query**: lo de después de `?`; **body**: el JSON de un POST o PUT (con `express.json()`).",
     "items": [
       {"texto": "El 3 de PUT /api/autos/3", "respuesta": "req.params", "motivo": "`req.params.id`"},
       {"texto": "SUV de GET /api/autos/SUV", "respuesta": "req.params", "motivo": "`req.params.categoria`"},
       {"texto": "toyo de GET /api/autos/Pickup?fabricante=toyo", "respuesta": "req.query", "motivo": "`req.query.fabricante`"},
       {"texto": "el de GET /api/libros?search=el", "respuesta": "req.query", "motivo": "`req.query.search`"},
       {"texto": "{ \"anio\": 2023, \"fabricante\": \"Fiat\", … } de un POST", "respuesta": "req.body", "motivo": "Lo lee `express.json()`"},
       {"texto": "Los datos nuevos de PUT /api/pacientes/2", "respuesta": "req.body", "motivo": "El id va en params; los datos, en el body"},
       {"texto": "SO de GET /api/locales?hemisferio=SO", "respuesta": "req.query", "motivo": "`req.query.hemisferio`"}
     ]}
  ]})

# ---- 5. Crear: POST ----
P.append({"id": "post", "titulo": "Crear: POST", "corto": "POST", "pestana": "POST",
  "explicacion": "Los datos llegan en `req.body`; `Modelo.create({...})` los guarda y devuelve el objeto con su id. Se responde **201**; si el modelo los rechaza (falta uno obligatorio), el `catch` responde **400**.",
  "leccion": {
    "que": "El alta recibe el objeto en el cuerpo del pedido (JSON) y lo guarda con `create`. Las validaciones las hace el **modelo** (`allowNull: false`, `validate`): si algo no cumple, `create` tira un error y se responde 400.",
    "consta": [
      ["La ruta", "`router.post('/', async (req, res) => …)` (en el router de `/api/autos`)."],
      ["Los datos", "`const { anio, fabricante, modelo, categoria } = req.body;`: tomar solo los campos del modelo (así nadie manda un `id`)."],
      ["create", "`const auto = await Autos.create({ anio, fabricante, modelo, categoria });` devuelve el auto con su `id` nuevo."],
      ["El 201", "`res.status(201).json(auto)`: «creado», con el objeto."],
      ["El 400", "En el `catch`: `res.status(400).json({ error: err.message })`. El mensaje dice qué faltó («auto.fabricante cannot be null»)."]
    ],
    "ejemplo": ejemplo("app/routes/autos.routes.js", "Recuperatorio 3K5 · endpoint 4.3", r"""
router.post('/', async (req, res) => {  ⟦1⟧
    try {
        const { anio, fabricante, modelo, categoria } = req.body;  ⟦2⟧
        const auto = await Autos.create({ anio, fabricante, modelo, categoria });  ⟦3⟧
        res.status(201).json(auto);  ⟦4⟧
    } catch (err) {  ⟦5⟧
        res.status(400).json({ error: err.message });  ⟦5⟧
    }  ⟦5⟧
});
"""),
    "ojo": [
      "Sin `try / catch`, un `create` que falla deja el pedido sin respuesta (o en un 500 de Express) en vez del 400.",
      "Sin `await`, se responde antes de guardar y el error de validación se pierde.",
      "`Autos.create(req.body)` también anda, pero guarda lo que manden (por ejemplo, un `id` elegido por quien hace el pedido)."
    ],
    "parcial": "Recuperatorio 3K5: `POST /api/autos` (15 puntos). Veterinaria: el alta de pacientes, que el frontend llama desde el formulario."
  },
  "ejercicios": [
    {"id": "d5.1", "tema": RECU, "titulo": "crear un auto", "tipo": "codigo", "principal": "server.js",
     "donde": "`app/routes/autos.routes.js` → el endpoint 4.3",
     "consigna": "Escribí `POST /api/autos`: crea un auto con `anio`, `fabricante`, `modelo` y `categoria` del cuerpo y responde **201** con el auto creado. Si el modelo lo rechaza, **400** con `{ error: mensaje }`.",
     "pasos": ["`router.post('/', async (req, res) => { try { ... } catch (err) { ... } });`", "`const { anio, fabricante, modelo, categoria } = req.body;`", "`const auto = await Autos.create({ anio, fabricante, modelo, categoria });`", "`res.status(201).json(auto);`", "En el `catch`: `res.status(400).json({ error: err.message });`"],
     "pistas": ["El modelo ya tiene `allowNull: false` en todo: si falta un dato, `create` tira error solo.", "`router.post('/')` es `/api/autos` (el prefijo lo pone `server.js`)."],
     "archivos": autos("app/routes/autos.routes.js", rutas_autos(["41", "42"], "43"), rutas_autos(["41", "42", "43"])),
     "pruebas": [
       prueba("POST", "/api/autos", {"anio": 2023, "fabricante": "Fiat", "modelo": "Cronos", "categoria": "Sedan"}, "Crea el auto: 201 con su id nuevo", status=201, igual={"id": 7, "fabricante": "Fiat", "modelo": "Cronos"}),
       get("/api/autos", "Ahora hay 7", status=200, cantidad=7),
       get("/api/autos/Sedan", "Y aparece en su categoría", status=200, cantidad=2, incluye={"modelo": "Cronos"}),
       prueba("POST", "/api/autos", {"anio": 2024, "fabricante": "Fiat", "categoria": "SUV"}, "Sin modelo → 400", "Sin modelo tiene que responder 400 (¿falta el `try / catch`?)", status=400),
       get("/api/autos", "El que falló no se guardó: siguen 7", status=200, cantidad=7)
     ],
     "checks": [chk(r"status\s*\(\s*201\s*\)", "Responde 201", "Al crear se responde `res.status(201)`"),
                chk(r"catch", "Con `try / catch`", "Falta el `try / catch` para el 400")]},
    {"id": "d5.2", "tema": VET, "titulo": "alta de un paciente", "tipo": "codigo", "principal": "index.js",
     "donde": "`index.js` → `POST /api/pacientes`",
     "consigna": "Escribí `POST /api/pacientes`: crea el paciente con `NombreMascota`, `Propietario` y `Telefono` del cuerpo y responde 201. Si faltan datos obligatorios, 400 con `{ error: 'Datos inválidos: NombreMascota y Propietario son obligatorios' }`.",
     "pasos": ["`app.post('/api/pacientes', async (req, res) => { try { ... } catch (error) { ... } });`", "`const { NombreMascota, Propietario, Telefono } = req.body;`", "`const nuevo = await Paciente.create({ NombreMascota, Propietario, Telefono });`", "`res.status(201).json(nuevo);` y el 400 en el `catch`."],
     "pistas": ["El teléfono es opcional: si no viene, `Telefono` es `undefined` y se guarda `null`."],
     "archivos": vet_archivos("index.js", vete(["get", "id"], "post"), vete(["get", "id", "post"])),
     "pruebas": [
       prueba("POST", "/api/pacientes", {"NombreMascota": "Toby", "Propietario": "Laura Ruiz", "Telefono": "3516667777"}, "Crea a Toby (201)", status=201, igual={"IdPaciente": 5, "NombreMascota": "Toby", "Telefono": "3516667777"}),
       get("/api/pacientes/5", "Y se puede traer por id", status=200, igual={"Propietario": "Laura Ruiz"}),
       prueba("POST", "/api/pacientes", {"Propietario": "Laura Ruiz"}, "Sin nombre de la mascota → 400", status=400, igual={"error": "Datos inválidos: NombreMascota y Propietario son obligatorios"}),
       get("/api/pacientes", "Quedan 5", status=200, cantidad=5)
     ],
     "checks": [chk(r"status\s*\(\s*201\s*\)", "Responde 201", "Al crear se responde `res.status(201)`")]}
  ]})

# ---- 6. Modificar y borrar ----
P.append({"id": "putdelete", "titulo": "Modificar y borrar: PUT y DELETE", "corto": "PUT y DELETE", "pestana": "PUT / DELETE",
  "explicacion": "`PUT /:id`: `findByPk`, 404 si no está, `await objeto.update(req.body)` y se devuelve. `DELETE /:id`: `destroy({ where: { id } })` devuelve cuántos borró; 0 es 404.",
  "leccion": {
    "que": "Los dos necesitan el id en la ruta. El **PUT** busca el objeto, le aplica los datos nuevos y lo devuelve actualizado. El **DELETE** borra con `destroy` y responde sin datos (204) o con un mensaje.",
    "consta": [
      ["Buscar", "`const auto = await Autos.findByPk(req.params.id);` y `if (!auto) return res.status(404).json(...)`."],
      ["update", "`await auto.update(req.body);` cambia solo lo que vino en el cuerpo y lo guarda."],
      ["Devolver", "`res.json(auto)`: el objeto ya actualizado."],
      ["destroy", "`const borrados = await Autos.destroy({ where: { id: req.params.id } });` devuelve la **cantidad** borrada."],
      ["0 es 404", "`if (!borrados) return res.status(404).json(...)`; si borró, `res.sendStatus(204)` (sin cuerpo) o `res.json({ mensaje: '...' })`."]
    ],
    "ejemplo": ejemplo("app/routes/autos.routes.js", "Recuperatorio 3K5 · endpoints 4.4 y 4.5", r"""
router.put('/:id', async (req, res) => {
    const auto = await Autos.findByPk(req.params.id);  ⟦1⟧
    if (!auto) return res.status(404).json({ error: 'Auto no encontrado' });  ⟦1⟧
    await auto.update(req.body);  ⟦2⟧
    res.json(auto);  ⟦3⟧
});

router.delete('/:id', async (req, res) => {
    const borrados = await Autos.destroy({ where: { id: req.params.id } });  ⟦4⟧
    if (!borrados) return res.status(404).json({ error: 'Auto no encontrado' });  ⟦5⟧
    res.sendStatus(204);  ⟦5⟧
});
"""),
    "ojo": [
      "`destroy()` **sin `where`** borra la tabla entera (Sequelize lo frena y pide `truncate: true`). Siempre con `where`.",
      "`Autos.update(datos, { where })` (el del modelo) devuelve `[cantidad]`, no el objeto: para devolver el auto, el `update` del objeto encontrado.",
      "`res.sendStatus(204)` ya responde: no se le agrega `.json(...)`."
    ],
    "parcial": "Recuperatorio 3K5: `PUT` y `DELETE` (10 puntos cada uno). 3K4: eliminar un libro (el frontend lo llama desde el botón de cada fila). Veterinaria: modificar desde el formulario."
  },
  "ejercicios": [
    {"id": "d6.1", "tema": RECU, "titulo": "actualizar un auto", "tipo": "codigo", "principal": "server.js",
     "donde": "`app/routes/autos.routes.js` → el endpoint 4.4",
     "consigna": "Escribí `PUT /api/autos/:id`: busca el auto, le aplica los datos del cuerpo y lo devuelve actualizado. Si no existe, 404 con `{ error: 'Auto no encontrado' }`; si los datos no son válidos, 400.",
     "pasos": ["`router.put('/:id', async (req, res) => { ... });`", "`const auto = await Autos.findByPk(req.params.id);`", "`if (!auto) return res.status(404).json({ error: 'Auto no encontrado' });`", "En un `try`: `await auto.update(req.body);` y `res.json(auto);`; en el `catch`, el 400."],
     "pistas": ["Con `{ modelo: 'Q5' }` en el cuerpo, solo cambia el modelo: lo demás queda igual."],
     "archivos": autos("app/routes/autos.routes.js", rutas_autos(["41", "42", "43"], "44"), rutas_autos(["41", "42", "43", "44"])),
     "pruebas": [
       prueba("PUT", "/api/autos/1", {"modelo": "Q5"}, "`PUT /api/autos/1` cambia el modelo y devuelve el auto", status=200, igual={"id": 1, "modelo": "Q5", "fabricante": "Audi"}),
       get("/api/autos/SUV", "El cambio quedó guardado", status=200, incluye={"modelo": "Q5"}),
       prueba("PUT", "/api/autos/1", {"anio": 2024, "categoria": "Coupe"}, "Otro cambio, de dos campos", status=200, igual={"anio": 2024, "categoria": "Coupe", "modelo": "Q5"}),
       prueba("PUT", "/api/autos/99", {"modelo": "X"}, "Un id que no existe → 404", status=404)
     ],
     "checks": [chk(r"\.put\s*\(\s*['\"]/:id['\"]", "Ruta `put('/:id')`", "Falta `router.put('/:id', ...)`")]},
    {"id": "d6.2", "tema": RECU, "titulo": "eliminar un auto", "tipo": "codigo", "principal": "server.js",
     "donde": "`app/routes/autos.routes.js` → el endpoint 4.5",
     "consigna": "Escribí `DELETE /api/autos/:id`: borra el auto y responde **204** sin cuerpo; si no existía, 404 con `{ error: 'Auto no encontrado' }`.",
     "pasos": ["`router.delete('/:id', async (req, res) => { ... });`", "`const borrados = await Autos.destroy({ where: { id: req.params.id } });`", "`if (!borrados) return res.status(404).json({ error: 'Auto no encontrado' });`", "`res.sendStatus(204);`"],
     "pistas": ["`destroy` devuelve un número: 1 si lo borró, 0 si no estaba."],
     "archivos": autos("app/routes/autos.routes.js", rutas_autos(["41", "42", "43", "44"], "45"), RUTAS_AUTOS),
     "pruebas": [
       prueba("DELETE", "/api/autos/2", None, "`DELETE /api/autos/2` → 204", status=204, vacio=True),
       get("/api/autos", "Quedan 5 y el 2 ya no está", status=200, cantidad=5, ninguno={"id": 2}),
       prueba("DELETE", "/api/autos/2", None, "Borrarlo de nuevo → 404", "Un auto que ya no existe tiene que dar 404", status=404),
       get("/api/autos/Pickup", "Los otros Pickup siguen", status=200, cantidad=2)
     ],
     "checks": [chk(r"destroy\s*\(\s*\{\s*where", "`destroy` con `where`", "`destroy` va siempre con `where: { id: ... }`")]},
    {"id": "d6.3", "tema": LIB, "titulo": "eliminar un libro", "tipo": "codigo", "principal": "index.js",
     "donde": "`index.js` → `DELETE /api/libros/:id`",
     "consigna": "Escribí `DELETE /api/libros/:id`: borra el libro con ese `IdLibro` y responde `{ mensaje: 'Libro eliminado' }`; si no existe, 404 con `{ error: 'Libro no encontrado' }`. Si falla la base, 500.",
     "pasos": ["`app.delete('/api/libros/:id', async (req, res) => { try { ... } catch (error) { ... } });`", "`const borrados = await Libro.destroy({ where: { IdLibro: req.params.id } });`", "`if (borrados === 0) return res.status(404).json({ error: 'Libro no encontrado' });`", "`res.json({ mensaje: 'Libro eliminado' });`"],
     "pistas": ["La clave se llama `IdLibro`, no `id`: el `where` va con ese nombre."],
     "archivos": [arch("index.js", L_CAB + L_GET + "\n// DELETE /api/libros/:id -> elimina un libro por su IdLibro\n\n" + L_PIE, L_CAB + L_GET + L_DEL + L_PIE), ro("db.js", LIB_DB)],
     "pruebas": [
       prueba("DELETE", "/api/libros/3", None, "Borra el libro 3", status=200, igual={"mensaje": "Libro eliminado"}),
       get("/api/libros", "Quedan 7, sin el 3", status=200, cantidad=7, ninguno={"IdLibro": 3}),
       prueba("DELETE", "/api/libros/3", None, "De nuevo → 404", status=404, igual={"error": "Libro no encontrado"})
     ],
     "checks": [chk(r"IdLibro\s*:\s*req\.params\.id", "Borra por `IdLibro`", "El `where` es `{ IdLibro: req.params.id }`")]},
    {"id": "d6.4", "tema": VET, "titulo": "modificar un paciente", "tipo": "codigo", "principal": "index.js",
     "donde": "`index.js` → `PUT /api/pacientes/:id`",
     "consigna": "Escribí `PUT /api/pacientes/:id`: modifica `NombreMascota`, `Propietario` y `Telefono` con lo que llega en el cuerpo y devuelve el paciente. 404 si no existe; 400 si los datos no son válidos.",
     "pasos": ["`findByPk(req.params.id)` y el 404.", "`const { NombreMascota, Propietario, Telefono } = req.body;`", "`await paciente.update({ NombreMascota, Propietario, Telefono });`", "`res.json(paciente);`"],
     "pistas": ["Si el formulario manda el nombre vacío (`null`), `update` falla por `allowNull: false`: eso es el 400."],
     "archivos": vet_archivos("index.js", vete(["get", "id", "post"], "put"), VET_INDEX),
     "pruebas": [
       prueba("PUT", "/api/pacientes/2", {"NombreMascota": "Michi", "Propietario": "Carlos Pérez", "Telefono": "3510000000"}, "Cambia el teléfono de Michi", status=200, igual={"IdPaciente": 2, "Telefono": "3510000000"}),
       get("/api/pacientes/2", "Quedó guardado", status=200, igual={"Telefono": "3510000000"}),
       prueba("PUT", "/api/pacientes/2", {"NombreMascota": None, "Propietario": "Carlos Pérez"}, "Sin nombre → 400", status=400),
       prueba("PUT", "/api/pacientes/99", {"NombreMascota": "X", "Propietario": "Y"}, "Un id que no existe → 404", status=404)
     ],
     "checks": [chk(r"\.update\s*\(", "Usa `update`", "Modificá con `await paciente.update({...})`")]}
  ]})

# ---- 7. El frontend con fetch ----
FRONT = "javascript"
P.append({"id": "front", "titulo": "El frontend: fetch y la tabla", "corto": "Frontend con fetch", "pestana": "Frontend",
  "explicacion": "El HTML ya está; en el `.js` se pide a la API con `fetch`, se pasa a objetos con `await respuesta.json()` y se arma una fila `<tr>` por elemento. Los botones llaman a funciones con `addEventListener`.",
  "leccion": {
    "que": "El frontend del 1º parcial es HTML con JavaScript: no hay React. Al cargar la página se llama a la API y se llena la tabla; el formulario de búsqueda vuelve a llamar con el filtro y **reemplaza** las filas.\nEstos ejercicios no se corren acá (no hay página): se revisa que el código tenga lo que pide. Probalo en tu compu abriendo el `index.html` con el backend levantado.",
    "consta": [
      ["fetch", "`const respuesta = await fetch(url);` y `const datos = await respuesta.json();`: los dos con `await`, adentro de una función `async`."],
      ["La URL con filtro", "`${API}?jugador=${encodeURIComponent(texto)}`: `encodeURIComponent` arregla los espacios y los acentos."],
      ["La tabla", "Se vacía (`tbody.innerHTML = ''`) y se agrega una fila por elemento, o se arma todo con `lista.map(x => `<tr>…</tr>`).join('')`."],
      ["Los eventos", "`boton.addEventListener('click', () => …)`; en un formulario, `'submit'` con `e.preventDefault()` para que no recargue la página."],
      ["Mandar datos", "`fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(objeto) })`; para borrar, `{ method: 'DELETE' }`."]
    ],
    "ejemplo": ejemplo("js/scripts.js", "Simulacro Canchas", r"""
async function recuperarReservas(jugador = '') {
    const url = jugador ? `${API}?jugador=${encodeURIComponent(jugador)}` : API;  ⟦2⟧
    const respuesta = await fetch(url);  ⟦1⟧
    const reservas = await respuesta.json();  ⟦1⟧
    tbody.innerHTML = reservas.map(r => `  ⟦3⟧
        <tr><td>${r.idReserva}</td><td>${r.nombreJugador}</td><td>${r.pagada ? 'SI' : 'NO'}</td></tr>`).join('');  ⟦3⟧
}

document.getElementById('formBuscar').addEventListener('submit', e => {  ⟦4⟧
    e.preventDefault();  ⟦4⟧
    recuperarReservas(document.getElementById('txtJugador').value.trim());  ⟦4⟧
});
"""),
    "ojo": [
      "`fetch` devuelve una promesa: sin `await`, `respuesta.json` no existe todavía.",
      "Si el backend no tiene `cors()`, el navegador bloquea la respuesta (el error aparece en la consola del navegador, no en el servidor).",
      "Sin `e.preventDefault()`, el `submit` recarga la página y la tabla vuelve a la carga inicial.",
      "`tbody.innerHTML +=` dentro de un bucle anda, pero hay que vaciar antes: si no, la búsqueda **suma** filas en vez de reemplazarlas."
    ],
    "parcial": "3K4: listar, buscar y eliminar libros (`fetchLibros` venía con un `alert('Completar código…')`). Veterinaria: listado, alta y modificación. Canchas: listado con la fecha `2025/4/28 - 15`. Starbucks: 15 filas y el filtro con texto y semihemisferio."
  },
  "ejercicios": [
    {"id": "d7.1", "tema": LIB, "titulo": "cargar y buscar libros", "tipo": "codigo", "lenguaje": FRONT,
     "donde": "`frontend/scripts/scripts.js` → `fetchLibros`, `renderLibros` y el botón",
     "consigna": "Completá el frontend de libros:\n1. `fetchLibros(searchTerm)`: pide `GET /api/libros` (con `?search=` si hay texto) y le pasa la lista a `renderLibros`.\n2. `renderLibros(libros)`: vacía la tabla y agrega una fila por libro; si no hay ninguno, muestra `noBooksMessage`.\n3. El botón Buscar llama a `fetchLibros` con lo escrito.",
     "pasos": ["`const url = searchTerm ? `${API_URL}?search=${encodeURIComponent(searchTerm)}` : API_URL;`", "`const respuesta = await fetch(url);` y `const libros = await respuesta.json();`", "`renderLibros(libros);`", "En `renderLibros`: `tableBody.innerHTML = '';` y `noBooksMessage.style.display = libros.length === 0 ? 'block' : 'none';`", "`libros.forEach(libro => { const fila = document.createElement('tr'); fila.innerHTML = `<td>${libro.IdLibro}</td>…`; tableBody.appendChild(fila); });`", "`searchButton.addEventListener('click', () => fetchLibros(searchInput.value.trim()));`"],
     "pistas": ["`fetchLibros` ya es `async`: adentro se puede usar `await`.", "Los nombres de los campos son los del modelo: `IdLibro`, `Titulo`, `Autor`, `AnioPublicacion`."],
     "archivos": [arch("frontend/scripts/scripts.js", LIBFRONT_INI, LIBFRONT_SOL)],
     "checks": [chk(r"await\s+fetch\s*\(", "`await fetch(...)`", "Pedí los datos con `await fetch(url)`"),
                chk(r"\.json\s*\(\s*\)", "`respuesta.json()`", "Pasá la respuesta a objetos con `await respuesta.json()`"),
                chk(r"search=", "Manda `?search=`", "El texto va en la URL: `?search=...`"),
                chk(r"renderLibros\s*\(\s*libros\s*\)", "Llama a `renderLibros`", "`fetchLibros` tiene que terminar llamando a `renderLibros(libros)`"),
                chk(r"innerHTML\s*=\s*['\"`]\s*['\"`]", "Vacía la tabla", "Antes de agregar filas, vaciá la tabla: `tableBody.innerHTML = ''`"),
                chk(r"<td>\s*\$\{\s*libro\.Titulo\s*\}", "Muestra el título", "Cada fila muestra `${libro.Titulo}`"),
                chk(r"noBooksMessage\.style", "Usa `noBooksMessage`", "Si no hay libros, mostrá `noBooksMessage` (con `noBooksMessage.style.display`)"),
                chk(r"searchButton\.addEventListener\s*\(\s*['\"]click['\"]", "El botón Buscar", "Falta `searchButton.addEventListener('click', ...)`")]},
    {"id": "d7.2", "tema": LIB, "titulo": "eliminar desde la tabla", "tipo": "codigo", "lenguaje": FRONT,
     "donde": "`frontend/scripts/scripts.js` → el botón de cada fila y `eliminarLibro`",
     "consigna": "Cada fila ya tiene su botón Eliminar:\n4. Que el botón llame a `eliminarLibro(libro)`.\n5. `eliminarLibro`: pide confirmación (`confirm`), manda `DELETE /api/libros/:id` y, si salió bien, vuelve a cargar la tabla con la búsqueda actual.",
     "pasos": ["`fila.querySelector('button').addEventListener('click', () => eliminarLibro(libro));`", "`if (!confirm(`¿Eliminar \"${libro.Titulo}\"?`)) return;`", "`const respuesta = await fetch(`${API_URL}/${libro.IdLibro}`, { method: 'DELETE' });`", "`if (!respuesta.ok) return alert('No se pudo eliminar el libro.');`", "`await fetchLibros(searchInput.value.trim());`"],
     "pistas": ["`confirm` devuelve `true` si tocan Aceptar.", "`respuesta.ok` es `true` con 200 a 299."],
     "archivos": [arch("frontend/scripts/scripts.js", LIBDEL_INI, LIBDEL_SOL)],
     "checks": [chk(r"addEventListener\s*\(\s*['\"]click['\"]\s*,\s*\(\s*\)\s*=>\s*eliminarLibro\s*\(\s*libro\s*\)", "El botón llama a `eliminarLibro`", "El botón de la fila: `.addEventListener('click', () => eliminarLibro(libro))`"),
                chk(r"confirm\s*\(", "Pide confirmación", "Antes de borrar, `confirm(...)`"),
                chk(r"method\s*:\s*['\"]DELETE['\"]", "Manda un DELETE", "El `fetch` va con `{ method: 'DELETE' }`"),
                chk(r"\$\{\s*API_URL\s*\}/\$\{\s*libro\.IdLibro\s*\}", "A `/api/libros/:id`", "La URL es `${API_URL}/${libro.IdLibro}`"),
                chk(r"fetchLibros\s*\(\s*searchInput", "Recarga la tabla", "Después de borrar, `fetchLibros(searchInput.value.trim())`")]},
    {"id": "d7.3", "tema": VET, "titulo": "guardar con POST o PUT", "tipo": "codigo", "lenguaje": FRONT,
     "donde": "`frontend/scripts/veterinaria.js` → `guardarPaciente`",
     "consigna": "Completá `guardarPaciente`: si `patientId` tiene un id, **PUT** a `/api/pacientes/:id`; si está vacío, **POST** a `/api/pacientes`. El cuerpo va en JSON. Si el backend responde con error, mostrá su `error` en `formError`; si salió bien, ocultá el formulario y recargá la tabla.",
     "pasos": ["`const respuesta = await fetch(id ? `${API}/${id}` : API, { ... });`", "`method: id ? 'PUT' : 'POST'`", "`headers: { 'Content-Type': 'application/json' }` y `body: JSON.stringify(paciente)`", "`if (!respuesta.ok) { const datos = await respuesta.json(); document.getElementById('formError').textContent = datos.error; return; }`", "`ocultarFormulario();` y `await cargarPacientes();`"],
     "pistas": ["Sin el `Content-Type`, `express.json()` no lee el cuerpo y llega vacío.", "`JSON.stringify` pasa el objeto a texto JSON."],
     "archivos": [arch("frontend/scripts/veterinaria.js", VETFRONT_INI, VETFRONT_SOL), ro("frontend/scripts/lo-que-ya-esta.js", VETFRONT_RO)],
     "checks": [chk(r"['\"]PUT['\"]", "PUT para modificar", "Con id, el método es `'PUT'`"),
                chk(r"['\"]POST['\"]", "POST para el alta", "Sin id, el método es `'POST'`"),
                chk(r"['\"]Content-Type['\"]\s*:\s*['\"]application/json['\"]", "Avisa que es JSON", "Falta `headers: { 'Content-Type': 'application/json' }`"),
                chk(r"JSON\.stringify\s*\(\s*paciente\s*\)", "Manda el paciente en JSON", "El cuerpo es `JSON.stringify(paciente)`"),
                chk(r"\.ok\b", "Mira si salió bien", "Revisá `respuesta.ok` antes de seguir"),
                chk(r"formError", "Muestra el error", "Si falló, poné el mensaje en `formError`", veces=1, tipo="cuenta", archivo="frontend/scripts/veterinaria.js"),
                chk(r"cargarPacientes\s*\(", "Recarga la tabla", "Si salió bien, volvé a llamar a `cargarPacientes()`", archivo="frontend/scripts/veterinaria.js")]},
    {"id": "d7.4", "tema": CAN, "titulo": "la tabla de reservas y su fecha", "tipo": "codigo", "lenguaje": FRONT,
     "donde": "`frontend/js/scripts.js` → `formatearFecha`, `recuperarReservas` y la búsqueda",
     "consigna": "Del simulacro de canchas:\n1. `formatearFecha`: `2025/4/28 - 15` (año/mes/día - hora).\n2. `recuperarReservas(jugador)`: pide `GET /api/reservas` (con `?jugador=` si hay texto) y arma una fila por reserva; `pagada` se muestra `SI` o `NO`.\n3. El formulario busca sin recargar la página.",
     "pasos": ["`const f = new Date(texto);`", "`return `${f.getUTCFullYear()}/${f.getUTCMonth() + 1}/${f.getUTCDate()} - ${f.getUTCHours()}`;`", "La URL con `?jugador=${encodeURIComponent(jugador)}`, `await fetch` y `await respuesta.json()`.", "`tbody.innerHTML = reservas.map(r => `<tr>…</tr>`).join('');`", "En el `submit`: `e.preventDefault();` y `recuperarReservas(...)`."],
     "pistas": ["`getMonth()` empieza en 0: enero es 0, por eso `+ 1`.", "Sequelize guarda la fecha en UTC: con `getHours()` la hora se corre según la zona del navegador; con `getUTCHours()` sale la cargada.", "`${r.pagada ? 'SI' : 'NO'}`"],
     "archivos": [arch("frontend/js/scripts.js", CANFRONT_INI, CANFRONT_SOL)],
     "checks": [chk(r"getUTCMonth\s*\(\s*\)\s*\+\s*1", "El mes con `+ 1`", "El mes es `getUTCMonth() + 1` (empieza en 0)"),
                chk(r"getUTCFullYear|getFullYear", "El año", "Falta el año: `getUTCFullYear()`"),
                chk(r"getUTCHours|getHours", "La hora", "Falta la hora: `getUTCHours()`"),
                chk(r"jugador=", "Manda `?jugador=`", "El filtro va en la URL: `?jugador=...`"),
                chk(r"await\s+fetch\s*\(", "`await fetch(...)`", "Pedí las reservas con `await fetch(url)`"),
                chk(r"\?\s*['\"]SI['\"]\s*:\s*['\"]NO['\"]", "Pagada SI / NO", "`pagada` se muestra con `r.pagada ? 'SI' : 'NO'`"),
                chk(r"preventDefault\s*\(\s*\)", "No recarga la página", "En el `submit`, `e.preventDefault()`")]}
  ]})

guardar(os.path.join(RAIZ, "practica", "dds-p1", "ejercicios.json"), "1º parcial · Backend", P)
