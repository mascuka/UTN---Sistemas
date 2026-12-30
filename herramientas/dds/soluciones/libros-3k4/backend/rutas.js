// ===================== RUTAS DE LA API (resueltas) =====================

// GET /api/libros            -> todos los libros
// GET /api/libros?search=... -> solo los que tienen el texto en el Titulo
// (en SQLite, LIKE no distingue mayúsculas de minúsculas)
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
