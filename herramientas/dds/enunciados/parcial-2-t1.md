# UTN - FRC
# Desarrollo De Software (DDS)

# 2da EVALUACIÓN PARCIAL
## Aplicación de Gestión de Ciudades

**Objetivo:**  
Desarrollar el frontend de una aplicación full stack de gestión de ciudades de la Argentina. 

**Tecnologías:**
- **Backend (Provisto):** Node.js, Express.js, Sequelize con SQLite.
- **Frontend:** React.js, Bootstrap, Axios, react-hook-form, react-router-dom.
- **IDE recomendado:** Visual Studio Code.

## Base de datos

### Tabla: `ciudades`

| Campo       | Tipo    | Descripción                                            | Restricciones                               |
| ----------- | ------- | ------------------------------------------------------ | ------------------------------------------- |
| `id`        | INTEGER | Identificador único de la ciudad                       | `PRIMARY KEY`, `AUTO_INCREMENT`, `NOT NULL` |
| `nombre`    | STRING  | Nombre de la ciudad                                    | `NOT NULL`                                  |
| `provincia` | STRING  | Provincia en donde está ubicada la ciudad              | `NOT NULL`                                  |
| `poblacion` | INTEGER | Cantidad de habitantes                                 | `NOT NULL`                                  |

## Backend: provisto

El backend del proyecto se incluye y está funcional. Para ejecutar el backend podés hacerlo con el script `dev`

```bash
npm run dev
```

Los endpoints implementados son los siguientes

| Método | URL                                                     | Descripción                     |
|--------|---------------------------------------------------------|---------------------------------|
| GET    | `/api/ciudades/`                                        | Obtiene todas las ciudades      |
| GET    | `/api/ciudades?nombre=chi&provincia=ri&orden=poblacion` | Obtiene todas las ciudades filtradas por nombre y provincia y ordenadas por un campo específico |
| GET    | `/api/ciudades/{id}`                                    | Obtiene una ciudad por Id       |
| POST   | `/api/ciudades/`                                        | Crea una ciudad                 |
| PUT    | `/api/ciudades/{id}`                                    | Modifica los datos de una ciudad|
| DELETE | `/api/ciudades/{id}`                                    | Elimina una ciudad              |

## Requisitos Funcionales que debés implementar

1. **Opción de la barra de navegación**  
   En la barra de navegación de la aplicación debe incluir una nueva opción: *Ciudades*. Esta opción debe navegar hacia el componente que contendrá el listado de ciudades que vos debés crear.

2. **Listado de ciudades**  
   En un nuevo componente se debe mostrar el listado de ciudades. Debe haber un campo que permita filtrar las ciudades por nombre y otro que permita filtrarlas por provincia. 
   Los filtros tienen que actuar en conjunto: si los dos están en blanco debe mostrar todas las ciudades. Si uno de los dos está en blanco, solamente va a filtrar por el criterio que tiene un valor. El listado se puede ordenar por nombre, provincia o población (parámetro `orden`).

3. **Formato del listado**  
   Desde el punto de vista de la estructura: el listado debe ser representado como una tabla html. Debe tener definidos un encabezado y un cuerpo.

4. **Botón eliminar**  
   Al lado de cada ciudad en la tabla debe haber un botón que permita eliminar la ciudad de la tabla de la base de datos. Preferentemente debe haber un diálogo de confirmación previo a la eliminación (podés utilizar `confirm()`). Una vez eliminada la ciudad se tiene que cargar la tabla con el listado actualizado de ciudades sin interacción del usuario. 

## Requisitos Técnicos

- Frontend:
   - Implementado con React.js
   - Estilos y apariencia con: Bootstrap, Tailwind, css
   - Interacción con el backend usando Axios
   - Forms (en el caso de utilizarse) con react-hook-form
   - Navegación y rutas con react-router-dom 

## Tiempo de resolución

Tenés un tiempo de 75 minutos para resolver el ejercicio

## Entrega

- Comprimir la carpeta `frontend/` en un `.zip` **sin incluir `node_modules`**.
- Nombrar el archivo como: `parcial_2_3k5_<legajo>_<apellido>.zip`. Reemplazá `<legajo>` y `<apellido>` por tu legajo y tu apellido.
- Subir el archivo comprimido a la UV (moodle) en el parcial
- Permanecer en el lugar *con la aplicación funcionando* hasta que se realice el coloquio. 

## Evaluación

**Rúbrica (10 puntos):**
1. Opción de barra de navegación y navegación – 1 punto
2. Componente con el listado de ciudades – 4 puntos (*)
3. Botón eliminar en cada fila – 1 punto
4. Eliminación de la ciudad – 3 puntos (*)
5. Organización del código y uso de Bootstrap – 1 punto

Los items marcados con (*) deben estar completamente funcionales para aprobar el parcial.

**Aprobación:** 6 puntos y la implementación de los items marcados

**Coloquio (10 puntos)**  
Si el caso práctico resulta aprobado debés dar un coloquio consistente en el agregado de nuevos requisitos al frontend que deberás implementar sin ayuda de herramientas de AI. Es posible que también incluya preguntas.

**Nota del parcial**  
La nota del parcial resultará del promedio entre las dos notas. Para aprobar **es requisito que ambas instancias** de aprobación estén aprobadas.
