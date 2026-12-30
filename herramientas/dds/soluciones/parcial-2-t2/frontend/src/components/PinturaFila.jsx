import { useNavigate } from 'react-router-dom';

// Componente que representa una fila de la tabla
function PinturaFila({ pintura }) {
  const navigate = useNavigate();

  return (
    <tr>
      <td>{pintura.id}</td>
      <td>{pintura.nombre}</td>
      <td>{pintura.artista}</td>
      <td>{pintura.tecnica}</td>
      <td>{pintura.anio}</td>
      <td className="text-center">
        <button className="btn btn-warning btn-sm" onClick={() => navigate(`/pinturas/${pintura.id}`)}>
          <i className="bi bi-pencil"></i> Modificar
        </button>
      </td>
    </tr>
  );
}

export default PinturaFila;
