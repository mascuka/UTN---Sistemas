// ===================== RUTAS DE LA API (resueltas) =====================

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

// POST /api/pacientes -> alta (bonus)
app.post('/api/pacientes', async (req, res) => {
    try {
        const { NombreMascota, Propietario, Telefono } = req.body;
        const nuevo = await Paciente.create({ NombreMascota, Propietario, Telefono });
        res.status(201).json(nuevo);
    } catch (error) {
        res.status(400).json({ error: 'Datos inválidos: NombreMascota y Propietario son obligatorios' });
    }
});

// PUT /api/pacientes/:id -> modifica con los datos del body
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

// DELETE /api/pacientes/:id
app.delete('/api/pacientes/:id', async (req, res) => {
    try {
        const borrados = await Paciente.destroy({ where: { IdPaciente: req.params.id } });
        if (borrados === 0) return res.status(404).json({ error: 'Paciente no encontrado' });
        res.json({ mensaje: 'Paciente eliminado' });
    } catch (error) {
        res.status(500).json({ error: 'Error al eliminar el paciente' });
    }
});
