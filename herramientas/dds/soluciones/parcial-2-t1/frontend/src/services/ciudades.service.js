import axios from 'axios';

// Backend provisto (npm run dev) -> puerto 3200
const URL = 'http://localhost:3200/api/ciudades';

// El backend responde { status: "OK", data: [...] }: devolvemos solo data
const getAll = async (filtros = {}) => {
    const params = {};
    if (filtros.nombre) params.nombre = filtros.nombre;
    if (filtros.provincia) params.provincia = filtros.provincia;
    if (filtros.orden) params.orden = filtros.orden;
    const res = await axios.get(URL, { params });
    return res.data.data;
};

const remove = async (id) => {
    await axios.delete(`${URL}/${id}`);
};

export default { getAll, remove };
