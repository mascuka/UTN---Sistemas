import axios from 'axios';

// Backend provisto (npm run dev) -> puerto 3200
const URL = 'http://localhost:3200/api/pinturas';

// El backend responde { status: "OK", data: ... }: devolvemos solo data
const getAll = async () => (await axios.get(URL)).data.data;

const getById = async (id) => (await axios.get(`${URL}/${id}`)).data.data;

const update = async (id, datos) => (await axios.put(`${URL}/${id}`, datos)).data.data;

export default { getAll, getById, update };
