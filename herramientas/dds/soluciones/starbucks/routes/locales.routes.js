import express from 'express';
import { Op } from 'sequelize';
import StarbucksStore from '../models/starbucksStore.js';
import countries from '../data/countries.js';

const router = express.Router();

const NOMBRES = { NE: 'Noreste', NO: 'Noroeste', SE: 'Sudeste', SO: 'Sudoeste' };

// Latitud positiva = Norte, negativa = Sur; longitud positiva = Este, negativa = Oeste
function semiHemisferio(lat, lon) {
    const sigla = (lat >= 0 ? 'N' : 'S') + (lon >= 0 ? 'E' : 'O');
    return `${NOMBRES[sigla]} (${sigla})`;
}

// 3. GET /api/locales  y  GET /api/locales?texto=...&hemisferio=NE|NO|SE|SO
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
