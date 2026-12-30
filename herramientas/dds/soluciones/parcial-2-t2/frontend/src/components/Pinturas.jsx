import { useEffect, useState } from 'react';
import pinturasService from '../services/pinturas.service';
import PinturaFila from './PinturaFila';

// Componente del listado: lo que aparece una sola vez (título, tabla, encabezado)
function Pinturas() {
  const [pinturas, setPinturas] = useState([]);
  const [error, setError] = useState('');

  // Al entrar (también al volver de la edición) se piden los datos actuales
  useEffect(() => {
    pinturasService.getAll()
      .then(setPinturas)
      .catch(() => setError('No se pudo conectar con el servidor.'));
  }, []);

  return (
    <div className="mt-4">
      <h2 className="mb-3">Pinturas</h2>
      {error && <div className="alert alert-danger">{error}</div>}
      <table className="table table-striped table-hover">
        <thead className="table-dark">
          <tr>
            <th>Id</th><th>Nombre</th><th>Artista</th><th>Técnica</th><th>Año</th><th></th>
          </tr>
        </thead>
        <tbody>
          {pinturas.map(p => <PinturaFila key={p.id} pintura={p} />)}
        </tbody>
      </table>
    </div>
  );
}

export default Pinturas;
