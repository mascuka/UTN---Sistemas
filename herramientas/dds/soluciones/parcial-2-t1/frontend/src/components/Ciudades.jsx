import { useEffect, useState } from 'react';
import { useForm } from 'react-hook-form';
import ciudadesService from '../services/ciudades.service';
import CiudadFila from './CiudadFila';

function Ciudades() {
  const [ciudades, setCiudades] = useState([]);
  const [filtros, setFiltros] = useState({ nombre: '', provincia: '', orden: 'nombre' });
  const [error, setError] = useState('');
  const { register, handleSubmit, reset } = useForm({ defaultValues: filtros });

  const cargar = async () => {
    try {
      setCiudades(await ciudadesService.getAll(filtros));
      setError('');
    } catch {
      setError('No se pudo conectar con el servidor.');
    }
  };

  // Se vuelve a pedir el listado cada vez que cambian los filtros
  useEffect(() => { cargar(); }, [filtros]);

  // Los dos filtros actúan juntos; si están vacíos, no filtran
  const buscar = (datos) => setFiltros({
    nombre: datos.nombre.trim(),
    provincia: datos.provincia.trim(),
    orden: datos.orden
  });

  const limpiar = () => {
    const vacios = { nombre: '', provincia: '', orden: 'nombre' };
    reset(vacios);
    setFiltros(vacios);
  };

  const eliminar = async (ciudad) => {
    if (!confirm(`¿Eliminar ${ciudad.nombre}?`)) return;
    try {
      await ciudadesService.remove(ciudad.id);
      await cargar(); // listado actualizado sin que el usuario haga nada
    } catch {
      setError('No se pudo eliminar la ciudad.');
    }
  };

  return (
    <div className="mt-4">
      <h2 className="mb-3">Ciudades</h2>

      <form className="row g-2 mb-3" onSubmit={handleSubmit(buscar)}>
        <div className="col-md-4">
          <input className="form-control" placeholder="Nombre" {...register('nombre')} />
        </div>
        <div className="col-md-4">
          <input className="form-control" placeholder="Provincia" {...register('provincia')} />
        </div>
        <div className="col-md-2">
          <select className="form-select" {...register('orden')}>
            <option value="nombre">Nombre</option>
            <option value="provincia">Provincia</option>
            <option value="poblacion">Población</option>
          </select>
        </div>
        <div className="col-md-2 d-flex gap-1">
          <button type="submit" className="btn btn-primary"><i className="bi bi-search"></i></button>
          <button type="button" className="btn btn-outline-secondary" onClick={limpiar}>Limpiar</button>
        </div>
      </form>

      {error && <div className="alert alert-danger">{error}</div>}

      <table className="table table-striped table-hover">
        <thead className="table-dark">
          <tr>
            <th>Id</th><th>Nombre</th><th>Provincia</th>
            <th className="text-end">Población</th><th></th>
          </tr>
        </thead>
        <tbody>
          {ciudades.map(c => <CiudadFila key={c.id} ciudad={c} onEliminar={eliminar} />)}
        </tbody>
      </table>
      {ciudades.length === 0 && !error && <p className="text-center text-muted">No hay ciudades para mostrar.</p>}
    </div>
  );
}

export default Ciudades;
