const express = require('express');
const autos = require('../controllers/autos.controller');

const router = express.Router();

router.get('/', autos.listar);
router.get('/:categoria', autos.listarPorCategoria);
router.post('/', autos.crear);
router.put('/:id', autos.actualizar);
router.delete('/:id', autos.eliminar);

module.exports = router;
