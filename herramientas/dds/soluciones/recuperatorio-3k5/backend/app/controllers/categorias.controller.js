const { Categorias } = require('../db/setup');

// 4.6 GET /api/categorias
const listar = async (req, res) => {
    const categorias = await Categorias.findAll();
    res.json(categorias);
};

module.exports = { listar };
