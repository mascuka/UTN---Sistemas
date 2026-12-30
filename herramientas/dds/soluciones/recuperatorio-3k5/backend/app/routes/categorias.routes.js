const express = require('express');
const categorias = require('../controllers/categorias.controller');

const router = express.Router();

router.get('/', categorias.listar);

module.exports = router;
