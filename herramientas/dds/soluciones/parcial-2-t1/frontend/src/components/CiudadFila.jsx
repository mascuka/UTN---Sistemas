function CiudadFila({ ciudad, onEliminar }) {
  return (
    <tr>
      <td>{ciudad.id}</td>
      <td>{ciudad.nombre}</td>
      <td>{ciudad.provincia}</td>
      <td className="text-end">{ciudad.poblacion?.toLocaleString('es-AR')}</td>
      <td className="text-center">
        <button className="btn btn-danger btn-sm" onClick={() => onEliminar(ciudad)}>
          <i className="bi bi-trash"></i> Eliminar
        </button>
      </td>
    </tr>
  );
}

export default CiudadFila;
