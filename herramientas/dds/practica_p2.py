# Práctica por partes del 2º parcial de DDS (frontend con React): arma practica/dds-p2/ejercicios.json.
# El React no se corre en la página: los ejercicios se revisan con expresiones regulares sobre el código (sin
# comentarios), como los de Java de Backend. Los dominios son los dos temas del parcial 2025: T1 Ciudades y T2
# Pinacoteca (soluciones nuestras, probadas con Vite y un backend de prueba).
#   python3 herramientas/dds/practica_p2.py && node herramientas/dds/probar_practica.js
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from practica_comun import ejemplo, arch, ro, chk, guardar

RAIZ = os.path.join(os.path.dirname(__file__), "..", "..")
T1, T2 = "T1 · Ciudades", "T2 · Pinacoteca"

# ================= T1 Ciudades =================
FILA_INI = r"""
// Una fila de la tabla de ciudades: id, nombre, provincia, población y un botón Eliminar
// que avisa al componente padre con onEliminar(ciudad)
function CiudadFila({ ciudad, onEliminar }) {

}

export default CiudadFila;
"""
FILA_SOL = r"""
// Una fila de la tabla de ciudades: id, nombre, provincia, población y un botón Eliminar
// que avisa al componente padre con onEliminar(ciudad)
function CiudadFila({ ciudad, onEliminar }) {
  return (
    <tr>
      <td>{ciudad.id}</td>
      <td>{ciudad.nombre}</td>
      <td>{ciudad.provincia}</td>
      <td className="text-end">{ciudad.poblacion?.toLocaleString('es-AR')}</td>
      <td className="text-center">
        <button className="btn btn-danger btn-sm" onClick={() => onEliminar(ciudad)}>Eliminar</button>
      </td>
    </tr>
  );
}

export default CiudadFila;
"""
SERV_C_INI = r"""
import axios from 'axios';

// Backend provisto (npm run dev) -> puerto 3200
const URL = 'http://localhost:3200/api/ciudades';

// 1. GET /api/ciudades con los filtros que vengan (nombre, provincia, orden) como parámetros de la query.
//    El backend responde { status: "OK", data: [...] }: devolvé solo la lista
const getAll = async (filtros = {}) => {

};

// 2. DELETE /api/ciudades/:id
const remove = async (id) => {

};

export default { getAll, remove };
"""
SERV_C_SOL = r"""
import axios from 'axios';

// Backend provisto (npm run dev) -> puerto 3200
const URL = 'http://localhost:3200/api/ciudades';

// 1. GET /api/ciudades con los filtros que vengan (nombre, provincia, orden) como parámetros de la query.
//    El backend responde { status: "OK", data: [...] }: devolvé solo la lista
const getAll = async (filtros = {}) => {
    const params = {};
    if (filtros.nombre) params.nombre = filtros.nombre;
    if (filtros.provincia) params.provincia = filtros.provincia;
    if (filtros.orden) params.orden = filtros.orden;
    const res = await axios.get(URL, { params });
    return res.data.data;
};

// 2. DELETE /api/ciudades/:id
const remove = async (id) => {
    await axios.delete(`${URL}/${id}`);
};

export default { getAll, remove };
"""
C_IMP = r"""
import { useEffect, useState } from 'react';
import { useForm } from 'react-hook-form';
import ciudadesService from '../services/ciudades.service';
import CiudadFila from './CiudadFila';
"""
C_FORM = r"""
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
          <button type="submit" className="btn btn-primary">Buscar</button>
          <button type="button" className="btn btn-outline-secondary" onClick={limpiar}>Limpiar</button>
        </div>
      </form>
"""
C_TABLA = r"""
      {error && <div className="alert alert-danger">{error}</div>}

      <table className="table table-striped table-hover">
        <thead className="table-dark">
          <tr>
            <th>Id</th><th>Nombre</th><th>Provincia</th><th className="text-end">Población</th><th></th>
          </tr>
        </thead>
        <tbody>
          {ciudades.map(c => <CiudadFila key={c.id} ciudad={c} onEliminar={eliminar} />)}
        </tbody>
      </table>
"""
C_ESTADO = r"""
  const [ciudades, setCiudades] = useState([]);
  const [filtros, setFiltros] = useState({ nombre: '', provincia: '', orden: 'nombre' });
  const [error, setError] = useState('');
"""
C_CARGA = r"""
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
"""
C_ELIM = r"""
  const eliminar = async (ciudad) => {
    if (!confirm(`¿Eliminar ${ciudad.nombre}?`)) return;
    try {
      await ciudadesService.remove(ciudad.id);
      await cargar();   // el listado se actualiza sin que el usuario haga nada
    } catch {
      setError('No se pudo eliminar la ciudad.');
    }
  };
"""
C_USEFORM = "  const { register, handleSubmit, reset } = useForm({ defaultValues: filtros });\n"
C_BUSCAR = r"""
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
"""
def ciudades(estado, useform, carga, buscar, elim, form):
    return (C_IMP + "\nfunction Ciudades() {" + estado + useform + carga + buscar + elim +
            "\n  return (\n    <div className=\"mt-4\">\n      <h2 className=\"mb-3\">Ciudades</h2>\n" + form + C_TABLA +
            "    </div>\n  );\n}\n\nexport default Ciudades;\n")
CIUDADES_SOL = ciudades(C_ESTADO, C_USEFORM, C_CARGA, C_BUSCAR, C_ELIM, C_FORM)
APP_C_INI = r"""
import './App.css'
import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom'
import Inicio from './components/Inicio'
import Acerca from './components/Acerca'

// (la barra de navegación, resumida)
function App() {
  const clase = ({ isActive }) => isActive ? "nav-link active" : "nav-link";
  return (
    <BrowserRouter>
      <nav className="navbar navbar-expand-lg bg-body-tertiary" data-bs-theme="dark">
        <ul className="navbar-nav me-auto">
          <li className="nav-item"><NavLink to='/inicio' className={clase}>Inicio</NavLink></li>
          <li className="nav-item"><NavLink to='/acerca' className={clase}>Acerca</NavLink></li>
        </ul>
      </nav>
      <div className="container">
        <Routes>
          <Route path="/" element={<Inicio />} />
          <Route path="/inicio" element={<Inicio />} />
          <Route path="/acerca" element={<Acerca />} />
        </Routes>
      </div>
    </BrowserRouter>
  )
}

export default App
"""
APP_C_SOL = APP_C_INI.replace("import Acerca from './components/Acerca'\n", "import Acerca from './components/Acerca'\nimport Ciudades from './components/Ciudades'\n") \
    .replace("""          <li className="nav-item"><NavLink to='/acerca'""", """          <li className="nav-item"><NavLink to='/ciudades' className={clase}>Ciudades</NavLink></li>
          <li className="nav-item"><NavLink to='/acerca'""") \
    .replace("""          <Route path="/acerca" """, """          <Route path="/ciudades" element={<Ciudades />} />
          <Route path="/acerca" """)

# ================= T2 Pinacoteca =================
SERV_P_INI = r"""
import axios from 'axios';

// Backend provisto (npm run dev) -> puerto 3200
const URL = 'http://localhost:3200/api/pinturas';

// El backend responde { status: "OK", data: ... }: cada función devuelve solo data
// 1. GET /api/pinturas
const getAll = async () => {

};

// 2. GET /api/pinturas/:id
const getById = async (id) => {

};

// 3. PUT /api/pinturas/:id con los datos nuevos
const update = async (id, datos) => {

};

export default { getAll, getById, update };
"""
SERV_P_SOL = r"""
import axios from 'axios';

// Backend provisto (npm run dev) -> puerto 3200
const URL = 'http://localhost:3200/api/pinturas';

// El backend responde { status: "OK", data: ... }: cada función devuelve solo data
// 1. GET /api/pinturas
const getAll = async () => {
    const res = await axios.get(URL);
    return res.data.data;
};

// 2. GET /api/pinturas/:id
const getById = async (id) => {
    const res = await axios.get(`${URL}/${id}`);
    return res.data.data;
};

// 3. PUT /api/pinturas/:id con los datos nuevos
const update = async (id, datos) => {
    const res = await axios.put(`${URL}/${id}`, datos);
    return res.data.data;
};

export default { getAll, getById, update };
"""
PINT_INI = r"""
import { useEffect, useState } from 'react';
import pinturasService from '../services/pinturas.service';
import PinturaFila from './PinturaFila';

// El listado: lo que aparece una sola vez (título y tabla con encabezado y cuerpo).
// Cada fila la dibuja PinturaFila
function Pinturas() {
  // 1. El estado con la lista de pinturas (vacía al principio)

  // 2. Al entrar, pedir las pinturas al servicio y guardarlas en el estado

  return (
    <div className="mt-4">
      <h2 className="mb-3">Pinturas</h2>
      {/* 3. La tabla: encabezado (Id, Nombre, Artista, Técnica, Año) y cuerpo con una PinturaFila por pintura */}

    </div>
  );
}

export default Pinturas;
"""
PINT_SOL = r"""
import { useEffect, useState } from 'react';
import pinturasService from '../services/pinturas.service';
import PinturaFila from './PinturaFila';

// El listado: lo que aparece una sola vez (título y tabla con encabezado y cuerpo).
// Cada fila la dibuja PinturaFila
function Pinturas() {
  // 1. El estado con la lista de pinturas (vacía al principio)
  const [pinturas, setPinturas] = useState([]);

  // 2. Al entrar, pedir las pinturas al servicio y guardarlas en el estado
  useEffect(() => {
    pinturasService.getAll().then(setPinturas);
  }, []);

  return (
    <div className="mt-4">
      <h2 className="mb-3">Pinturas</h2>
      {/* 3. La tabla: encabezado (Id, Nombre, Artista, Técnica, Año) y cuerpo con una PinturaFila por pintura */}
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
"""
PFILA_INI = r"""
import { useNavigate } from 'react-router-dom';

// Una fila: id, nombre, artista, técnica, año y un botón Modificar que lleva a /pinturas/:id
function PinturaFila({ pintura }) {

  return (
    <tr>
      <td>{pintura.id}</td>
      <td>{pintura.nombre}</td>
      <td>{pintura.artista}</td>
      <td>{pintura.tecnica}</td>
      <td>{pintura.anio}</td>
      <td className="text-center">
        <button className="btn btn-warning btn-sm">Modificar</button>
      </td>
    </tr>
  );
}

export default PinturaFila;
"""
PFILA_SOL = PFILA_INI.replace("function PinturaFila({ pintura }) {\n\n", "function PinturaFila({ pintura }) {\n  const navigate = useNavigate();\n\n") \
    .replace('<button className="btn btn-warning btn-sm">', '<button className="btn btn-warning btn-sm" onClick={() => navigate(`/pinturas/${pintura.id}`)}>')
APP_P_INI = r"""
import './App.css'
import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom'
import Inicio from './components/Inicio'
import Galeria from './components/Galeria'
import Acerca from './components/Acerca'
import Pinturas from './components/Pinturas'
import PinturaEditar from './components/PinturaEditar'

// (la barra de navegación, resumida)
function App() {
  const clase = ({ isActive }) => isActive ? "nav-link active" : "nav-link";
  return (
    <BrowserRouter>
      <nav className="navbar navbar-expand-lg bg-body-tertiary" data-bs-theme="dark">
        <ul className="navbar-nav me-auto">
          <li className="nav-item"><NavLink to='/inicio' className={clase}>Inicio</NavLink></li>
          <li className="nav-item"><NavLink to='/galeria' className={clase}>Galería</NavLink></li>
          <li className="nav-item"><NavLink to='/pinturas' className={clase}>Pinturas</NavLink></li>
          <li className="nav-item"><NavLink to='/acerca' className={clase}>Acerca</NavLink></li>
        </ul>
      </nav>
      <div className="container">
        <Routes>
          <Route path="/" element={<Inicio />} />
          <Route path="/inicio" element={<Inicio />} />
          <Route path="/galeria" element={<Galeria />} />
          <Route path="/pinturas" element={<Pinturas />} />
          {/* La ruta de la edición: /pinturas/ y el id de la pintura */}

          <Route path="/acerca" element={<Acerca />} />
        </Routes>
      </div>
    </BrowserRouter>
  )
}

export default App
"""
APP_P_SOL = APP_P_INI.replace("""          {/* La ruta de la edición: /pinturas/ y el id de la pintura */}

""", """          {/* La ruta de la edición: /pinturas/ y el id de la pintura */}
          <Route path="/pinturas/:id" element={<PinturaEditar />} />
""")
ED_CAB = r"""
import { useEffect, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { useForm } from 'react-hook-form';
import pinturasService from '../services/pinturas.service';

// Edición de tecnica y anio (muestra también el id y el nombre)
function PinturaEditar() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [pintura, setPintura] = useState(null);
  const { register, handleSubmit, reset, formState: { errors } } = useForm();

  // Trae la pintura y carga sus valores en el formulario
  useEffect(() => {
    pinturasService.getById(id).then(p => {
      setPintura(p);
      reset({ tecnica: p.tecnica, anio: p.anio });
    });
  }, [id, reset]);

  // Guarda y vuelve al listado (que, al montarse, pide los datos actualizados)
  const guardar = async (datos) => {
    await pinturasService.update(id, { tecnica: datos.tecnica.trim(), anio: datos.anio });
    navigate('/pinturas');
  };

  if (!pintura) return <p className="mt-4">Cargando...</p>;

  return (
    <div className="mt-4">
      <h2 className="mb-3">Modificar pintura</h2>
      <p><strong>Id:</strong> {pintura.id} &nbsp; <strong>Nombre:</strong> {pintura.nombre}</p>
"""
ED_FORM_INI = r"""
      {/* Técnica y año obligatorios; el año, entre 1200 y 2025. Cada campo muestra su mensaje de error */}
      <form onSubmit={handleSubmit(guardar)} noValidate>
        <div className="mb-3">
          <label className="form-label" htmlFor="tecnica">Técnica</label>
          <input id="tecnica" className="form-control" />

        </div>
        <div className="mb-3">
          <label className="form-label" htmlFor="anio">Año</label>
          <input id="anio" type="number" className="form-control" />

        </div>
        <button type="submit" className="btn btn-primary me-2">Guardar</button>
        <button type="button" className="btn btn-secondary" onClick={() => navigate('/pinturas')}>Cancelar</button>
      </form>
"""
ED_FORM_SOL = r"""
      {/* Técnica y año obligatorios; el año, entre 1200 y 2025. Cada campo muestra su mensaje de error */}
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
"""
ED_PIE = "    </div>\n  );\n}\n\nexport default PinturaEditar;\n"
EDITAR_SOL = ED_CAB + ED_FORM_SOL + ED_PIE

P = []
# ---- 1. Componentes y JSX ----
P.append({"id": "jsx", "titulo": "Componentes y JSX", "corto": "Componentes", "pestana": "JSX",
  "explicacion": "Un componente es una función que devuelve JSX (HTML con `{expresiones}`). Recibe datos por **props**; las listas se dibujan con `lista.map(x => <Fila key={x.id} … />)`. El enunciado pide el listado en **dos componentes**: la tabla y la fila.",
  "leccion": {
    "que": "Un **componente** es una función con nombre en mayúscula que devuelve lo que se ve, escrito en **JSX**. Entre llaves va cualquier expresión de JavaScript: `{ciudad.nombre}`.\nEn los dos temas del parcial el listado va en dos componentes: el que aparece una vez (título y tabla) y el de cada fila, que recibe su dato por props.",
    "consta": [
      ["La función", "`function CiudadFila({ ciudad, onEliminar }) { return (…); }`: las props llegan en un objeto y se desarman en los parámetros."],
      ["El JSX", "Parece HTML, pero `class` es `className`, toda etiqueta se cierra (`<input />`) y hay **una sola** raíz (o `<>…</>`)."],
      ["Las expresiones", "`{ciudad.id}`, `{pintura.anio}`, `{error && <div>…</div>}` (se muestra solo si hay error)."],
      ["Los eventos", "`onClick={() => onEliminar(ciudad)}`: se pasa una **función**, no se la llama."],
      ["La lista", "`{ciudades.map(c => <CiudadFila key={c.id} ciudad={c} onEliminar={eliminar} />)}`: un componente por elemento, cada uno con su `key`."],
      ["La exportación", "`export default CiudadFila;` y en el padre `import CiudadFila from './CiudadFila';`."]
    ],
    "ejemplo": ejemplo("src/components/CiudadFila.jsx", "2º parcial · T1 Ciudades", r"""
function CiudadFila({ ciudad, onEliminar }) {  ⟦1⟧
  return (
    <tr>  ⟦2⟧
      <td>{ciudad.id}</td>  ⟦3⟧
      <td>{ciudad.nombre}</td>  ⟦3⟧
      <td>{ciudad.provincia}</td>  ⟦3⟧
      <td className="text-center">  ⟦2⟧
        <button className="btn btn-danger btn-sm" onClick={() => onEliminar(ciudad)}>Eliminar</button>  ⟦4⟧
      </td>
    </tr>
  );
}

export default CiudadFila;  ⟦6⟧
"""),
    "ojo": [
      "`onClick={onEliminar(ciudad)}` (sin la flecha) llama a la función **al dibujar** cada fila: borraría todo apenas carga.",
      "Sin `key` en el `map`, React avisa en la consola y puede mezclar filas al actualizar.",
      "`class=` en vez de `className=` y `style=\"…\"` en vez de `style={{ … }}` son los errores de JSX más comunes.",
      "El nombre del componente va en mayúscula: `<ciudadFila />` React lo toma como una etiqueta HTML desconocida."
    ],
    "parcial": "T1: `Ciudades` (filtros y tabla) y `CiudadFila`. T2: `Pinturas` (tabla con `thead` y `tbody`) y `PinturaFila` con el botón Modificar. Los dos piden «el listado en dos componentes» y «una tabla html con encabezado y cuerpo»."
  },
  "ejercicios": [
    {"id": "r1.1", "tema": T1, "titulo": "la fila de una ciudad", "tipo": "codigo",
     "donde": "`src/components/CiudadFila.jsx` → el `return`",
     "consigna": "Escribí lo que devuelve `CiudadFila`: una fila `<tr>` con id, nombre, provincia y población de la ciudad, y un botón **Eliminar** que llame a `onEliminar(ciudad)`.",
     "pasos": ["`return ( <tr> … </tr> );`", "Una celda por dato: `<td>{ciudad.id}</td>`, `<td>{ciudad.nombre}</td>`…", "La población, con separador de miles: `{ciudad.poblacion?.toLocaleString('es-AR')}`.", "`<button className=\"btn btn-danger btn-sm\" onClick={() => onEliminar(ciudad)}>Eliminar</button>` en la última celda."],
     "pistas": ["En JSX es `className`, no `class`.", "`onClick` recibe una función: `() => onEliminar(ciudad)`."],
     "archivos": [arch("src/components/CiudadFila.jsx", FILA_INI, FILA_SOL)],
     "checks": [chk(r"return\s*\(?\s*<tr>", "Devuelve un `<tr>`", "El componente devuelve una fila: `return ( <tr> … </tr> );`"),
                chk(r"\{\s*ciudad\.nombre\s*\}", "Muestra el nombre", "Falta `{ciudad.nombre}` en una celda"),
                chk(r"\{\s*ciudad\.provincia\s*\}", "Muestra la provincia", "Falta `{ciudad.provincia}`"),
                chk(r"ciudad\.poblacion", "Muestra la población", "Falta la población (`ciudad.poblacion`)"),
                chk(r"onClick\s*=\s*\{\s*\(\s*\)\s*=>\s*onEliminar\s*\(\s*ciudad", "El botón avisa al padre", "El botón: `onClick={() => onEliminar(ciudad)}`"),
                chk(r"\bclass\s*=", "Sin `class=`", "En JSX es `className=`, no `class=`", tipo="noContiene")]},
    {"id": "r1.2", "tema": T2, "titulo": "la tabla con encabezado y cuerpo", "tipo": "codigo",
     "donde": "`src/components/Pinturas.jsx` → el estado, el efecto y la tabla",
     "consigna": "Completá el listado de pinturas:\n1. Un estado `pinturas` que arranca vacío.\n2. Al montarse, pedir las pinturas al servicio y guardarlas.\n3. La tabla: `<thead>` con Id, Nombre, Artista, Técnica y Año, y `<tbody>` con una `PinturaFila` por pintura.",
     "pasos": ["`const [pinturas, setPinturas] = useState([]);`", "`useEffect(() => { pinturasService.getAll().then(setPinturas); }, []);`", "`<table className=\"table\"> <thead> <tr> <th>Id</th> … </tr> </thead>`", "`<tbody> {pinturas.map(p => <PinturaFila key={p.id} pintura={p} />)} </tbody> </table>`"],
     "pistas": ["El `[]` al final del `useEffect` hace que corra una sola vez, al montarse.", "«Encabezado y cuerpo» en HTML son `<thead>` y `<tbody>`: el enunciado lo pide así."],
     "archivos": [arch("src/components/Pinturas.jsx", PINT_INI, PINT_SOL), ro("src/components/PinturaFila.jsx", PFILA_SOL)],
     "checks": [chk(r"useState\s*\(\s*\[\s*\]\s*\)", "Estado que arranca vacío", "`const [pinturas, setPinturas] = useState([]);`"),
                chk(r"useEffect\s*\(", "Con `useEffect`", "Los datos se piden en un `useEffect`"),
                chk(r"getAll\s*\(", "Llama al servicio", "Pedí las pinturas con `pinturasService.getAll()`"),
                chk(r"<thead", "Encabezado", "Falta el encabezado: `<thead>`"),
                chk(r"<th>", "Las columnas", "El encabezado lleva una `<th>` por columna", tipo="cuenta", veces=6),
                chk(r"<tbody", "Cuerpo", "Falta el cuerpo: `<tbody>`"),
                chk(r"\.map\s*\(\s*\(?\s*\w+\s*\)?\s*=>\s*<PinturaFila", "Una fila por pintura", "En el cuerpo: `pinturas.map(p => <PinturaFila … />)`"),
                chk(r"<PinturaFila[^>]*key\s*=", "Con `key`", "Cada `PinturaFila` lleva `key={p.id}`")]},
    {"id": "r1.3", "tema": "JSX", "titulo": "¿está bien escrito?", "tipo": "clasificacion",
     "pregunta": "¿Anda bien o tiene un error?",
     "consigna": "Para cada pedazo de JSX, decidí si está bien o tiene un error.",
     "opciones": ["Bien", "Error"],
     "resumen": "Lo de siempre: `className`, etiquetas cerradas, una sola raíz y funciones (no llamadas) en los eventos.",
     "items": [
       {"texto": "<div class=\"mt-4\">…</div>", "respuesta": "Error", "motivo": "Es `className`"},
       {"texto": "{ciudades.map(c => <CiudadFila key={c.id} ciudad={c} />)}", "respuesta": "Bien", "motivo": "Con su `key`"},
       {"texto": "<input className=\"form-control\">", "respuesta": "Error", "motivo": "En JSX se cierra: `<input … />`"},
       {"texto": "<button onClick={eliminar(ciudad)}>", "respuesta": "Error", "motivo": "Llama a `eliminar` al dibujar; va `() => eliminar(ciudad)`"},
       {"texto": "<button onClick={() => navigate('/pinturas')}>", "respuesta": "Bien", "motivo": "Una función que navega al hacer clic"},
       {"texto": "return ( <h2>Pinturas</h2> <table>…</table> );", "respuesta": "Error", "motivo": "Dos raíces: envolvelas en un `<div>` o en `<>…</>`"},
       {"texto": "{error && <div className=\"alert alert-danger\">{error}</div>}", "respuesta": "Bien", "motivo": "Se muestra solo si `error` tiene texto"},
       {"texto": "<td style=\"text-align: right\">", "respuesta": "Error", "motivo": "`style` es un objeto: `style={{ textAlign: 'right' }}`"}
     ]}
  ]})

# ---- 2. Estado y efectos ----
P.append({"id": "estado", "titulo": "Estado y efectos: useState y useEffect", "corto": "useState y useEffect", "pestana": "Estado",
  "explicacion": "`useState` guarda lo que cambia (la lista, los filtros); cambiarlo con su `set…` vuelve a dibujar el componente. `useEffect` pide los datos al montarse y cada vez que cambia lo que va en su lista de dependencias.",
  "leccion": {
    "que": "La pantalla se dibuja a partir del **estado**. Para mostrar el listado: un estado con la lista (vacía al principio) y un **efecto** que pide los datos al servidor y la guarda. Cuando el estado cambia, React vuelve a dibujar solo.",
    "consta": [
      ["useState", "`const [ciudades, setCiudades] = useState([]);`: el valor y la función para cambiarlo. Nunca se modifica directo (`ciudades.push`)."],
      ["useEffect", "`useEffect(() => { cargar(); }, [filtros]);`: corre al montarse y otra vez cada vez que cambia `filtros`."],
      ["Las dependencias", "`[]`: solo al montarse. `[filtros]`: también cuando cambian los filtros. Sin la lista: después de **cada** dibujo (y con un `set…` adentro, se vuelve un bucle)."],
      ["Cargar", "`const cargar = async () => setCiudades(await ciudadesService.getAll(filtros));` (con `try / catch` para mostrar un error)."],
      ["Después de borrar", "`await ciudadesService.remove(id); await cargar();`: el listado se actualiza sin que el usuario haga nada, como pide el enunciado."]
    ],
    "ejemplo": ejemplo("src/components/Ciudades.jsx", "2º parcial · T1 Ciudades", r"""
const [ciudades, setCiudades] = useState([]);  ⟦1⟧
const [filtros, setFiltros] = useState({ nombre: '', provincia: '', orden: 'nombre' });  ⟦1⟧

const cargar = async () => {  ⟦4⟧
  setCiudades(await ciudadesService.getAll(filtros));  ⟦4⟧
};  ⟦4⟧

useEffect(() => { cargar(); }, [filtros]);  ⟦2⟧

const eliminar = async (ciudad) => {
  if (!confirm(`¿Eliminar ${ciudad.nombre}?`)) return;
  await ciudadesService.remove(ciudad.id);  ⟦5⟧
  await cargar();  ⟦5⟧
};
"""),
    "ojo": [
      "La función del `useEffect` no puede ser `async`: se llama adentro a una que sí lo es (`useEffect(() => { cargar(); }, [])`).",
      "Si al volver de la edición el listado no muestra el cambio, es porque no se volvió a pedir: el `useEffect` del listado tiene que correr al montarse (`[]`).",
      "Los hooks van arriba del componente, nunca adentro de un `if` o de un bucle."
    ],
    "parcial": "T1: el listado se vuelve a pedir cuando cambian los filtros y después de eliminar. T2: «cuando se navega al listado desde la edición, los datos ya se deben visualizar con su valor actual sin interacción extra del usuario» (lo resuelve el `useEffect` con `[]`)."
  },
  "ejercicios": [
    {"id": "r2.1", "tema": T1, "titulo": "cargar con filtros y recargar al eliminar", "tipo": "codigo",
     "donde": "`src/components/Ciudades.jsx` → el estado, `cargar`, el efecto y `eliminar`",
     "consigna": "Completá la lógica del listado de ciudades (el formulario y la tabla ya están):\n1. Los estados `ciudades` (lista vacía), `filtros` (`{ nombre: '', provincia: '', orden: 'nombre' }`) y `error` (texto vacío).\n2. `cargar`: pide al servicio con los filtros y guarda la lista; si falla, guarda un mensaje en `error`.\n3. Que se cargue al montarse y cada vez que cambian los filtros.\n4. `eliminar(ciudad)`: confirma, borra con el servicio y vuelve a cargar.",
     "pasos": ["`const [ciudades, setCiudades] = useState([]);` y los otros dos estados.", "`const cargar = async () => { try { setCiudades(await ciudadesService.getAll(filtros)); setError(''); } catch { setError('No se pudo conectar con el servidor.'); } };`", "`useEffect(() => { cargar(); }, [filtros]);`", "`const eliminar = async (ciudad) => { if (!confirm(...)) return; await ciudadesService.remove(ciudad.id); await cargar(); };`"],
     "pistas": ["El `useForm` usa `filtros` como valores iniciales: el estado tiene que estar declarado antes.", "Con `[filtros]`, cambiar los filtros (`setFiltros`) ya dispara la carga: `buscar` no necesita llamar a `cargar`."],
     "archivos": [arch("src/components/Ciudades.jsx", ciudades("\n  // 1. Los estados: ciudades, filtros y error\n\n", C_USEFORM, "\n  // 2. cargar: pide las ciudades con los filtros (o guarda el error)\n\n  // 3. Cargar al montarse y cada vez que cambian los filtros\n\n", C_BUSCAR, "\n  // 4. eliminar: confirma, borra y vuelve a cargar\n\n", C_FORM), CIUDADES_SOL),
                  ro("src/services/ciudades.service.js", SERV_C_SOL), ro("src/components/CiudadFila.jsx", FILA_SOL)],
     "checks": [chk(r"useState\s*\(\s*\[\s*\]\s*\)", "Lista vacía al principio", "`const [ciudades, setCiudades] = useState([]);`"),
                chk(r"\[\s*filtros\s*,\s*setFiltros\s*\]\s*=\s*useState", "Estado de los filtros", "Falta `const [filtros, setFiltros] = useState({...})`"),
                chk(r"getAll\s*\(\s*filtros\s*\)", "Pide con los filtros", "`cargar` llama a `ciudadesService.getAll(filtros)`"),
                chk(r"setCiudades\s*\(", "Guarda la lista", "Guardá lo que llegó con `setCiudades(...)`"),
                chk(r"useEffect\s*\([\s\S]*?\[\s*filtros\s*\]\s*\)", "Recarga al cambiar los filtros", "El `useEffect` va con `[filtros]` al final"),
                chk(r"confirm\s*\(", "Pide confirmación", "Antes de borrar, `confirm(...)`"),
                chk(r"remove\s*\(\s*ciudad\.id\s*\)", "Borra con el servicio", "`await ciudadesService.remove(ciudad.id)`"),
                chk(r"remove\s*\([^)]*\)\s*;?\s*\n?\s*await\s+cargar\s*\(\s*\)", "Recarga después de borrar", "Después del `remove`, `await cargar()`")]},
    {"id": "r2.2", "tema": "Hooks", "titulo": "¿cuándo corre el efecto?", "tipo": "clasificacion",
     "pregunta": "¿Cuándo se ejecuta?",
     "consigna": "Según la lista de dependencias del `useEffect`, ¿cuándo corre?",
     "opciones": ["Solo al montarse", "Al montarse y al cambiar eso", "Después de cada dibujo"],
     "resumen": "`[]` → una vez; `[x]` → al montarse y cada vez que cambia `x`; sin lista → siempre.",
     "items": [
       {"texto": "useEffect(() => { cargar(); }, [])", "respuesta": "Solo al montarse", "motivo": "Lista vacía: no depende de nada"},
       {"texto": "useEffect(() => { cargar(); }, [filtros])", "respuesta": "Al montarse y al cambiar eso", "motivo": "Cada vez que `setFiltros` pone filtros nuevos"},
       {"texto": "useEffect(() => { cargar(); })", "respuesta": "Después de cada dibujo", "motivo": "Sin lista; si `cargar` hace un `set…`, es un bucle infinito"},
       {"texto": "useEffect(() => { traer(id); }, [id])", "respuesta": "Al montarse y al cambiar eso", "motivo": "Si se pasa de `/pinturas/2` a `/pinturas/3`, vuelve a traer"},
       {"texto": "El listado de pinturas, al volver de la edición", "respuesta": "Solo al montarse", "motivo": "Al navegar, el componente se monta de nuevo: con `[]` alcanza para ver los datos actuales"}
     ]}
  ]})

# ---- 3. El servicio con Axios ----
P.append({"id": "axios", "titulo": "El servicio con Axios", "corto": "Axios", "pestana": "Axios",
  "explicacion": "Los pedidos al backend van en un archivo aparte (`services/…service.js`) con una función por endpoint. `axios.get(URL, { params })`, `axios.delete`, `axios.put(URL, datos)`. El backend del parcial responde `{ status, data }`: se devuelve `res.data.data`.",
  "leccion": {
    "que": "**Axios** hace los pedidos HTTP (como `fetch`, pero ya convierte el JSON y tira error con 4xx y 5xx). Los componentes no llaman a Axios directo: llaman al **servicio**, que tiene la URL y sabe qué devolver.",
    "consta": [
      ["La URL", "`const URL = 'http://localhost:3200/api/ciudades';`: el backend provisto corre en el 3200 (`npm run dev`)."],
      ["GET con filtros", "`axios.get(URL, { params: { nombre, provincia, orden } })` arma `?nombre=…&provincia=…`. Lo vacío conviene no mandarlo."],
      ["La respuesta", "`res.data` es el cuerpo. El backend del parcial responde `{ status: 'OK', data: [...] }`: lo útil es `res.data.data`."],
      ["Uno, modificar y borrar", "`axios.get(`${URL}/${id}`)`, `axios.put(`${URL}/${id}`, datos)`, `axios.delete(`${URL}/${id}`)`."],
      ["La exportación", "`export default { getAll, remove };` y en el componente `ciudadesService.getAll(filtros)`."]
    ],
    "ejemplo": ejemplo("src/services/ciudades.service.js", "2º parcial · T1 Ciudades", r"""
import axios from 'axios';

const URL = 'http://localhost:3200/api/ciudades';  ⟦1⟧

const getAll = async (filtros = {}) => {
    const params = {};  ⟦2⟧
    if (filtros.nombre) params.nombre = filtros.nombre;  ⟦2⟧
    if (filtros.provincia) params.provincia = filtros.provincia;  ⟦2⟧
    const res = await axios.get(URL, { params });  ⟦2⟧
    return res.data.data;  ⟦3⟧
};

const remove = async (id) => {
    await axios.delete(`${URL}/${id}`);  ⟦4⟧
};

export default { getAll, remove };  ⟦5⟧
"""),
    "ojo": [
      "Devolver `res.data` en vez de `res.data.data` le pasa al componente el objeto `{ status, data }`: el `map` falla con «map is not a function».",
      "Si el backend no está corriendo (o es otro puerto), Axios tira «Network Error»: mirá la URL y que esté `npm run dev`.",
      "Con `params`, Axios ya codifica los espacios y los acentos; armando la URL a mano hay que usar `encodeURIComponent`."
    ],
    "parcial": "Los dos temas traen el backend hecho (puerto 3200) y piden la interacción con Axios. T1 usa `getAll` con filtros y `remove`; T2, `getAll`, `getById` y `update`."
  },
  "ejercicios": [
    {"id": "r3.1", "tema": T1, "titulo": "el servicio de ciudades", "tipo": "codigo",
     "donde": "`src/services/ciudades.service.js` → `getAll` y `remove`",
     "consigna": "Escribí el servicio:\n1. `getAll(filtros)`: `GET /api/ciudades` con `nombre`, `provincia` y `orden` como parámetros (solo los que tengan valor). Devuelve la lista (`data` de la respuesta).\n2. `remove(id)`: `DELETE /api/ciudades/:id`.",
     "pasos": ["`const params = {};` y un `if` por filtro: `if (filtros.nombre) params.nombre = filtros.nombre;`", "`const res = await axios.get(URL, { params });`", "`return res.data.data;`", "`await axios.delete(`${URL}/${id}`);`"],
     "pistas": ["`res.data` es `{ status: 'OK', data: [...] }`.", "La URL del delete lleva el id al final: `${URL}/${id}`."],
     "archivos": [arch("src/services/ciudades.service.js", SERV_C_INI, SERV_C_SOL)],
     "checks": [chk(r"axios\.get\s*\(\s*URL\s*,\s*\{\s*params", "GET con `params`", "Los filtros van como `axios.get(URL, { params })`"),
                chk(r"params\.nombre", "Filtro por nombre", "Falta el filtro `nombre` en `params`"),
                chk(r"params\.provincia", "Filtro por provincia", "Falta el filtro `provincia`"),
                chk(r"params\.orden", "El orden", "Falta `orden` en `params`"),
                chk(r"\.data\.data", "Devuelve `data`", "El backend responde `{ status, data }`: devolvé `res.data.data`"),
                chk(r"axios\.delete\s*\(\s*`\$\{\s*URL\s*\}/\$\{\s*id\s*\}`", "DELETE a `/:id`", "`axios.delete(`${URL}/${id}`)`")]},
    {"id": "r3.2", "tema": T2, "titulo": "el servicio de pinturas", "tipo": "codigo",
     "donde": "`src/services/pinturas.service.js` → `getAll`, `getById` y `update`",
     "consigna": "Escribí las tres funciones del servicio; cada una devuelve el `data` de la respuesta:\n1. `getAll()`: `GET /api/pinturas`.\n2. `getById(id)`: `GET /api/pinturas/:id`.\n3. `update(id, datos)`: `PUT /api/pinturas/:id` con los datos.",
     "pasos": ["`const res = await axios.get(URL); return res.data.data;`", "`axios.get(`${URL}/${id}`)`", "`axios.put(`${URL}/${id}`, datos)`"],
     "pistas": ["El segundo dato de `axios.put` es el cuerpo: Axios lo manda como JSON."],
     "archivos": [arch("src/services/pinturas.service.js", SERV_P_INI, SERV_P_SOL)],
     "checks": [chk(r"axios\.get\s*\(\s*URL\s*\)", "GET de todas", "`getAll` hace `axios.get(URL)`"),
                chk(r"axios\.get\s*\(\s*`\$\{\s*URL\s*\}/\$\{\s*id\s*\}`", "GET de una", "`getById` hace `axios.get(`${URL}/${id}`)`"),
                chk(r"axios\.put\s*\(\s*`\$\{\s*URL\s*\}/\$\{\s*id\s*\}`\s*,\s*datos\s*\)", "PUT con los datos", "`update` hace `axios.put(`${URL}/${id}`, datos)`"),
                chk(r"\.data\.data", "Devuelve `data`", "Cada función devuelve `res.data.data`", tipo="cuenta", veces=3)]}
  ]})

# ---- 4. Formularios con react-hook-form ----
P.append({"id": "form", "titulo": "Formularios con react-hook-form", "corto": "Formularios", "pestana": "Formularios",
  "explicacion": "`const { register, handleSubmit, reset, formState: { errors } } = useForm()`. Cada campo con `{...register('nombre', reglas)}`; el form con `onSubmit={handleSubmit(guardar)}`; `reset` carga o limpia los valores; `errors.campo?.message` muestra el error.",
  "leccion": {
    "que": "**react-hook-form** maneja los campos del formulario: los lee, los valida y llama a tu función con los datos solo si todo está bien. Se usa para los filtros (T1) y para la edición con validaciones (T2).",
    "consta": [
      ["useForm", "`const { register, handleSubmit, reset, formState: { errors } } = useForm();`"],
      ["register", "`<input {...register('tecnica', { required: 'La técnica es obligatoria' })} />`: conecta el campo y le pone reglas."],
      ["Las reglas", "`required`, `min` / `max` (`{ value: 1200, message: '…' }`), `validate` (una función), y `valueAsNumber: true` para que el año llegue como número."],
      ["handleSubmit", "`<form onSubmit={handleSubmit(guardar)}>`: valida y, si está todo bien, llama a `guardar(datos)`."],
      ["Los errores", "`{errors.anio?.message}`: el mensaje de la regla que no se cumplió."],
      ["reset", "`reset({ tecnica: p.tecnica, anio: p.anio })` carga los valores al editar; `reset(vacios)` limpia."]
    ],
    "ejemplo": ejemplo("src/components/PinturaEditar.jsx", "2º parcial · T2 Pinacoteca", r"""
const { register, handleSubmit, reset, formState: { errors } } = useForm();  ⟦1⟧

<form onSubmit={handleSubmit(guardar)} noValidate>  ⟦4⟧
  <input type="number" className="form-control"
    {...register('anio', {  ⟦2⟧
      required: 'El año es obligatorio',  ⟦3⟧
      valueAsNumber: true,  ⟦3⟧
      min: { value: 1200, message: 'El año tiene que estar entre 1200 y 2025' },  ⟦3⟧
      max: { value: 2025, message: 'El año tiene que estar entre 1200 y 2025' }  ⟦3⟧
    })} />
  <div className="invalid-feedback">{errors.anio?.message}</div>  ⟦5⟧
</form>
"""),
    "ojo": [
      "`register('anio')` sin los `...` adelante no conecta nada: va `{...register('anio')}`.",
      "Sin `valueAsNumber: true`, el año llega como texto (`'1889'`) y `min` / `max` comparan mal.",
      "`required` no se queja de un texto con solo espacios: para eso, `validate: v => v.trim() !== '' || 'mensaje'`.",
      "`errors.anio.message` sin el `?` explota cuando no hay error (`errors.anio` es `undefined`)."
    ],
    "parcial": "T1: el formulario de filtros (nombre y provincia juntos, más el orden) con un botón Limpiar. T2: técnica y año obligatorios y el año entre 1200 y 2025."
  },
  "ejercicios": [
    {"id": "r4.1", "tema": T2, "titulo": "editar con validaciones", "tipo": "codigo",
     "donde": "`src/components/PinturaEditar.jsx` → los dos campos del formulario",
     "consigna": "Conectá los campos con react-hook-form y validalos:\n- `tecnica`: obligatoria (y que no sea solo espacios).\n- `anio`: obligatorio, número, entre **1200 y 2025**.\n\nDebajo de cada campo, el mensaje de error.",
     "pasos": ["En el input de técnica: `{...register('tecnica', { required: 'La técnica es obligatoria', validate: v => v.trim() !== '' || 'La técnica es obligatoria' })}`", "Debajo: `<div className=\"invalid-feedback\">{errors.tecnica?.message}</div>`", "En el del año: `{...register('anio', { required: '…', valueAsNumber: true, min: { value: 1200, message: '…' }, max: { value: 2025, message: '…' } })}`", "Y su mensaje con `{errors.anio?.message}`.", "Para que Bootstrap muestre el error: `className={`form-control ${errors.anio ? 'is-invalid' : ''}`}`."],
     "pistas": ["`useForm`, `reset` y `guardar` ya están arriba.", "`invalid-feedback` de Bootstrap solo se ve si el input tiene `is-invalid`."],
     "archivos": [arch("src/components/PinturaEditar.jsx", ED_CAB + ED_FORM_INI + ED_PIE, EDITAR_SOL), ro("src/services/pinturas.service.js", SERV_P_SOL)],
     "checks": [chk(r"\{\s*\.\.\.\s*register\s*\(\s*['\"]tecnica['\"]", "Campo técnica conectado", "El input de técnica lleva `{...register('tecnica', {...})}`"),
                chk(r"\{\s*\.\.\.\s*register\s*\(\s*['\"]anio['\"]", "Campo año conectado", "El input del año lleva `{...register('anio', {...})}`"),
                chk(r"required\s*:", "Obligatorios", "Los dos campos llevan `required`", tipo="cuenta", veces=2),
                chk(r"valueAsNumber\s*:\s*true", "El año como número", "Falta `valueAsNumber: true` en el año"),
                chk(r"min\s*:\s*\{\s*value\s*:\s*1200", "Mínimo 1200", "Falta `min: { value: 1200, message: '…' }`"),
                chk(r"max\s*:\s*\{\s*value\s*:\s*2025", "Máximo 2025", "Falta `max: { value: 2025, message: '…' }`"),
                chk(r"errors\.tecnica\?\.message", "Error de la técnica", "Mostrá `{errors.tecnica?.message}`"),
                chk(r"errors\.anio\?\.message", "Error del año", "Mostrá `{errors.anio?.message}`"),
                chk(r"trim\s*\(\s*\)\s*!==?\s*['\"]['\"]", "Sin solo espacios", "Con `validate: v => v.trim() !== '' || 'mensaje'`, la técnica no puede ser solo espacios")]},
    {"id": "r4.2", "tema": T1, "titulo": "el formulario de filtros", "tipo": "codigo",
     "donde": "`src/components/Ciudades.jsx` → `useForm`, `buscar`, `limpiar` y el `<form>`",
     "consigna": "Armá los filtros del listado de ciudades:\n1. `useForm` con los filtros actuales como valores iniciales.\n2. `buscar(datos)`: guarda en `filtros` el nombre y la provincia (sin espacios de más) y el orden.\n3. `limpiar()`: vuelve el formulario y los filtros a vacío (orden por nombre).\n4. En el `<form>`: `onSubmit` con `handleSubmit(buscar)`, y cada campo conectado con `register`.",
     "pasos": ["`const { register, handleSubmit, reset } = useForm({ defaultValues: filtros });`", "`const buscar = (datos) => setFiltros({ nombre: datos.nombre.trim(), provincia: datos.provincia.trim(), orden: datos.orden });`", "`const limpiar = () => { const vacios = { nombre: '', provincia: '', orden: 'nombre' }; reset(vacios); setFiltros(vacios); };`", "`<form onSubmit={handleSubmit(buscar)}>`", "`{...register('nombre')}`, `{...register('provincia')}` y `{...register('orden')}` en el select."],
     "pistas": ["El efecto con `[filtros]` ya recarga cuando cambian: `buscar` solo cambia el estado.", "`reset` limpia los campos; `setFiltros` hace que se vuelva a pedir el listado completo."],
     "archivos": [arch("src/components/Ciudades.jsx", ciudades(C_ESTADO, "  // 1. useForm con los filtros como valores iniciales\n\n", C_CARGA,
                       "\n  // 2. buscar(datos): guarda los filtros (nombre y provincia sin espacios de más, y el orden)\n\n  // 3. limpiar(): formulario y filtros a vacío (orden por nombre)\n\n", C_ELIM,
                       C_FORM.replace(" onSubmit={handleSubmit(buscar)}", "").replace(" {...register('nombre')}", "").replace(" {...register('provincia')}", "").replace(" {...register('orden')}", "")
                       .replace('      <form className="row g-2 mb-3">', '      {/* 4. El formulario: onSubmit con handleSubmit(buscar) y cada campo con register */}\n      <form className="row g-2 mb-3">')), CIUDADES_SOL),
                  ro("src/services/ciudades.service.js", SERV_C_SOL)],
     "checks": [chk(r"useForm\s*\(\s*\{\s*defaultValues", "`useForm` con valores iniciales", "`useForm({ defaultValues: filtros })`"),
                chk(r"onSubmit\s*=\s*\{\s*handleSubmit\s*\(\s*buscar\s*\)\s*\}", "El submit valida y llama a `buscar`", "En el `<form>`: `onSubmit={handleSubmit(buscar)}`"),
                chk(r"\{\s*\.\.\.\s*register\s*\(\s*['\"]nombre['\"]", "Campo nombre", "El input del nombre lleva `{...register('nombre')}`"),
                chk(r"\{\s*\.\.\.\s*register\s*\(\s*['\"]provincia['\"]", "Campo provincia", "El de la provincia, `{...register('provincia')}`"),
                chk(r"\{\s*\.\.\.\s*register\s*\(\s*['\"]orden['\"]", "El orden", "El `select` lleva `{...register('orden')}`"),
                chk(r"setFiltros\s*\(\s*\{[\s\S]*?trim\s*\(", "`buscar` guarda los filtros", "`buscar` hace `setFiltros({ nombre: datos.nombre.trim(), … })`"),
                chk(r"reset\s*\(", "Limpiar el formulario", "`limpiar` llama a `reset(vacios)`")]}
  ]})

# ---- 5. Rutas con react-router-dom ----
P.append({"id": "rutas", "titulo": "Navegación con react-router-dom", "corto": "Rutas", "pestana": "Rutas",
  "explicacion": "En `App.jsx`: un `NavLink` en la barra y una `<Route path=… element={…} />` por pantalla. Para ir a otra pantalla desde código, `useNavigate()`; el `:id` de la ruta se lee con `useParams()`.",
  "leccion": {
    "que": "Cada pantalla tiene su **ruta**. La barra de navegación usa `NavLink` (marca la opción activa) y `Routes` elige qué componente mostrar según la dirección. El parcial siempre empieza por ahí: «una nueva opción en la barra de navegación».",
    "consta": [
      ["NavLink", "`<NavLink to='/ciudades' className={clase}>Ciudades</NavLink>`: la opción de la barra."],
      ["Route", "`<Route path=\"/ciudades\" element={<Ciudades />} />` adentro de `<Routes>`; el componente se importa arriba."],
      ["Ruta con parámetro", "`<Route path=\"/pinturas/:id\" element={<PinturaEditar />} />`: `/pinturas/3` muestra la edición de la 3."],
      ["useParams", "En el componente: `const { id } = useParams();` (texto: `'3'`)."],
      ["useNavigate", "`const navigate = useNavigate();` y `navigate(`/pinturas/${id}`)` o `navigate('/pinturas')` para volver."]
    ],
    "ejemplo": ejemplo("src/App.jsx y src/components/PinturaFila.jsx", "2º parcial · T2 Pinacoteca", r"""
<NavLink to='/pinturas' className={clase}>Pinturas</NavLink>  ⟦1⟧

<Routes>
  <Route path="/pinturas" element={<Pinturas />} />  ⟦2⟧
  <Route path="/pinturas/:id" element={<PinturaEditar />} />  ⟦3⟧
</Routes>

// En PinturaFila
const navigate = useNavigate();  ⟦5⟧
<button onClick={() => navigate(`/pinturas/${pintura.id}`)}>Modificar</button>  ⟦5⟧

// En PinturaEditar
const { id } = useParams();  ⟦4⟧
"""),
    "ojo": [
      "Un `<a href=\"/pinturas\">` recarga la página entera; con `NavLink` o `navigate` no.",
      "El nombre del parámetro tiene que coincidir: `path=\"/pinturas/:id\"` → `const { id } = useParams()`.",
      "`useNavigate` y `useParams` solo andan adentro del `<BrowserRouter>` (que en el proyecto inicial está en `App.jsx`)."
    ],
    "parcial": "T1: opción *Ciudades* y su ruta. T2: opción *Pinturas*, la ruta de la edición con el id, el botón Modificar en cada fila y volver al listado al guardar o cancelar."
  },
  "ejercicios": [
    {"id": "r5.1", "tema": T1, "titulo": "la opción Ciudades", "tipo": "codigo",
     "donde": "`src/App.jsx` → el import, el `NavLink` y la `Route`",
     "consigna": "Agregá la opción **Ciudades** a la barra de navegación, que lleve al componente `Ciudades` en la ruta `/ciudades`.",
     "pasos": ["`import Ciudades from './components/Ciudades'`", "En la barra: `<li className=\"nav-item\"><NavLink to='/ciudades' className={clase}>Ciudades</NavLink></li>`", "En `Routes`: `<Route path=\"/ciudades\" element={<Ciudades />} />`"],
     "pistas": ["Copiá cómo están Inicio y Acerca."],
     "archivos": [arch("src/App.jsx", APP_C_INI, APP_C_SOL)],
     "checks": [chk(r"import\s+Ciudades\s+from\s+['\"]\./components/Ciudades['\"]", "Importa `Ciudades`", "Falta `import Ciudades from './components/Ciudades'`"),
                chk(r"<NavLink\s+to\s*=\s*['\"]/ciudades['\"]", "La opción en la barra", "Falta `<NavLink to='/ciudades' …>Ciudades</NavLink>`"),
                chk(r"<Route\s+path\s*=\s*['\"]/ciudades['\"]\s+element\s*=\s*\{\s*<Ciudades\s*/>\s*\}", "La ruta", "Falta `<Route path=\"/ciudades\" element={<Ciudades />} />`")]},
    {"id": "r5.2", "tema": T2, "titulo": "ir a editar y volver", "tipo": "codigo",
     "donde": "`src/App.jsx` → la ruta con `:id`; `src/components/PinturaFila.jsx` → el botón Modificar",
     "consigna": "1. En `App.jsx`, la ruta de la edición: `/pinturas/:id` muestra `PinturaEditar`.\n2. En `PinturaFila`, que el botón **Modificar** navegue a `/pinturas/` y el id de esa pintura.",
     "pasos": ["`<Route path=\"/pinturas/:id\" element={<PinturaEditar />} />`", "En `PinturaFila`: `const navigate = useNavigate();`", "`onClick={() => navigate(`/pinturas/${pintura.id}`)}` en el botón."],
     "pistas": ["`PinturaEditar` lee el id con `useParams()`: el nombre en la ruta tiene que ser `:id`.", "El hook va al principio de la función del componente, antes del `return`."],
     "archivos": [arch("src/App.jsx", APP_P_INI, APP_P_SOL), arch("src/components/PinturaFila.jsx", PFILA_INI, PFILA_SOL), ro("src/components/PinturaEditar.jsx", EDITAR_SOL)],
     "checks": [chk(r"<Route\s+path\s*=\s*['\"]/pinturas/:id['\"]\s+element\s*=\s*\{\s*<PinturaEditar\s*/>\s*\}", "La ruta con `:id`", "Falta `<Route path=\"/pinturas/:id\" element={<PinturaEditar />} />`", archivo="src/App.jsx"),
                chk(r"const\s+navigate\s*=\s*useNavigate\s*\(\s*\)", "`useNavigate` en la fila", "En `PinturaFila`: `const navigate = useNavigate();`", archivo="src/components/PinturaFila.jsx"),
                chk(r"onClick\s*=\s*\{\s*\(\s*\)\s*=>\s*navigate\s*\(\s*`/pinturas/\$\{\s*pintura\.id\s*\}`\s*\)", "El botón navega a la edición", "El botón: `onClick={() => navigate(`/pinturas/${pintura.id}`)}`", archivo="src/components/PinturaFila.jsx")]},
    {"id": "r5.3", "tema": "Hooks", "titulo": "¿qué hook uso?", "tipo": "clasificacion",
     "pregunta": "¿Qué hook resuelve eso?",
     "consigna": "Para cada necesidad del parcial, el hook que se usa.",
     "opciones": ["useState", "useEffect", "useParams", "useNavigate", "useForm"],
     "resumen": "Estado → **useState**; pedir datos al entrar → **useEffect**; el `:id` → **useParams**; ir a otra pantalla → **useNavigate**; el formulario → **useForm**.",
     "items": [
       {"texto": "Guardar la lista de ciudades que llegó del servidor", "respuesta": "useState", "motivo": "`const [ciudades, setCiudades] = useState([])`"},
       {"texto": "Pedir las pinturas apenas se abre el listado", "respuesta": "useEffect", "motivo": "Con `[]`, corre al montarse"},
       {"texto": "Saber qué pintura editar en /pinturas/3", "respuesta": "useParams", "motivo": "`const { id } = useParams()`"},
       {"texto": "Volver al listado después de guardar", "respuesta": "useNavigate", "motivo": "`navigate('/pinturas')`"},
       {"texto": "Validar que el año esté entre 1200 y 2025", "respuesta": "useForm", "motivo": "`register('anio', { min, max })`"},
       {"texto": "Volver a pedir las ciudades cuando cambian los filtros", "respuesta": "useEffect", "motivo": "Con `[filtros]`"},
       {"texto": "Recordar los filtros que se aplicaron", "respuesta": "useState", "motivo": "`const [filtros, setFiltros] = useState({...})`"},
       {"texto": "Cargar en el formulario la técnica y el año actuales", "respuesta": "useForm", "motivo": "Con su `reset({ tecnica, anio })`"}
     ]}
  ]})

guardar(os.path.join(RAIZ, "practica", "dds-p2", "ejercicios.json"), "2º parcial · Frontend (React)", P)
