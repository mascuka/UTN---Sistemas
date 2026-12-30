const { Op } = require('sequelize');
const { Autos } = require('../db/setup');

// 4.1 GET /api/autos
const listar = async (req, res) => {
    const autos = await Autos.findAll();
    res.json(autos);
};

// 4.2 GET /api/autos/:categoria?fabricante=...&modelo=...  ("contiene": LIKE %texto%)
const listarPorCategoria = async (req, res) => {
    const where = { categoria: req.params.categoria };
    if (req.query.fabricante) where.fabricante = { [Op.like]: `%${req.query.fabricante}%` };
    if (req.query.modelo) where.modelo = { [Op.like]: `%${req.query.modelo}%` };
    const autos = await Autos.findAll({ where });
    res.json(autos);
};

// 4.3 POST /api/autos
const crear = async (req, res) => {
    try {
        const { anio, fabricante, modelo, categoria } = req.body;
        const auto = await Autos.create({ anio, fabricante, modelo, categoria });
        res.status(201).json(auto);
    } catch (err) {
        res.status(400).json({ error: err.message });
    }
};

// 4.4 PUT /api/autos/:id
const actualizar = async (req, res) => {
    const auto = await Autos.findByPk(req.params.id);
    if (!auto) return res.status(404).json({ error: 'Auto no encontrado' });
    try {
        await auto.update(req.body);
        res.json(auto);
    } catch (err) {
        res.status(400).json({ error: err.message });
    }
};

// 4.5 DELETE /api/autos/:id
const eliminar = async (req, res) => {
    const borrados = await Autos.destroy({ where: { id: req.params.id } });
    if (!borrados) return res.status(404).json({ error: 'Auto no encontrado' });
    res.sendStatus(204);
};

module.exports = { listar, listarPorCategoria, crear, actualizar, eliminar };
