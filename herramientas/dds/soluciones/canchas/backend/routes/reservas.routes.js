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
