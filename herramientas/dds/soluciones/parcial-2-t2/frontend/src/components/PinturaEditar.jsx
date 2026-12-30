import { useEffect, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { useForm } from 'react-hook-form';
import pinturasService from '../services/pinturas.service';

// Edición de tecnica y anio (muestra también id y nombre)
function PinturaEditar() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [pintura, setPintura] = useState(null);
  const [error, setError] = useState('');
  const { register, handleSubmit, reset, formState: { errors } } = useForm();

  // Trae la pintura y carga sus valores en el formulario
  useEffect(() => {
    pinturasService.getById(id)
      .then(p => { setPintura(p); reset({ tecnica: p.tecnica, anio: p.anio }); })
      .catch(() => setError('No se encontró la pintura.'));
  }, [id, reset]);

  const guardar = async (datos) => {
    try {
      await pinturasService.update(id, { tecnica: datos.tecnica.trim(), anio: datos.anio });
      navigate('/pinturas'); // al volver, el listado ya muestra los cambios
    } catch {
      setError('No se pudo guardar.');
    }
  };

  if (error) return <div className="alert alert-danger mt-4">{error}</div>;
  if (!pintura) return <p className="mt-4">Cargando...</p>;

  return (
    <div className="mt-4">
      <h2 className="mb-3">Modificar pintura</h2>
      <p><strong>Id:</strong> {pintura.id} &nbsp; <strong>Nombre:</strong> {pintura.nombre}</p>

      <form onSubmit={handleSubmit(guardar)} noValidate>
        <div className="mb-3">
          <label className="form-label" htmlFor="tecnica">Técnica</label>
          <input id="tecnica" className={`form-control ${errors.tecnica ? 'is-invalid' : ''}`}
            {...register('tecnica', {
              required: 'La técnica es obligatoria',
              validate: v => v.trim() !== '' || 'La técnica es obligatoria'
            })} />
          <div className="invalid-feedback">{errors.tecnica?.message}</div>
        </div>
        <div className="mb-3">
          <label className="form-label" htmlFor="anio">Año</label>
          <input id="anio" type="number" className={`form-control ${errors.anio ? 'is-invalid' : ''}`}
            {...register('anio', {
              required: 'El año es obligatorio',
              valueAsNumber: true,
              min: { value: 1200, message: 'El año tiene que estar entre 1200 y 2025' },
              max: { value: 2025, message: 'El año tiene que estar entre 1200 y 2025' }
            })} />
          <div className="invalid-feedback">{errors.anio?.message}</div>
        </div>
        <button type="submit" className="btn btn-primary me-2">Guardar</button>
        <button type="button" className="btn btn-secondary" onClick={() => navigate('/pinturas')}>Cancelar</button>
      </form>
    </div>
  );
}

export default PinturaEditar;
