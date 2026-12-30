# UTN - FRC
# Desarrollo De Software (DDS)

# 2da EVALUACIÓN PARCIAL
## Aplicación de Gestión de Pinacoteca

**Objetivo:**  
Desarrollar el frontend de una aplicación full stack de gestión de una pinacoteca virtual. 

**Tecnologías:**
- **Backend (Provisto):** Node.js, Express.js, Sequelize con SQLite.
- **Frontend:** React.js, Bootstrap, Axios, react-hook-form, react-router-dom.
- **IDE recomendado:** Visual Studio Code.

## Base de datos

### Tabla: `pinturas`

| Campo       | Tipo    | Descripción                                            | Restricciones                               |
| ----------- | ------- | ------------------------------------------------------ | ------------------------------------------- |
| `id`        | INTEGER | Identificador único de la pintura                      | `PRIMARY KEY`, `AUTO_INCREMENT`, `NOT NULL` |
| `nombre`    | STRING  | Nombre de la pintura                                   | `NOT NULL`                                  |
| `artista`   | STRING  | Nombre del artista                                     | `NOT NULL`                                  |
| `tecnica`   | STRING  | Técnica pictórica utilizada                            | `NOT NULL`                                  |
| `anio`      | INTEGER | Año en que la obra está fechada                        | `NOT NULL`                                  |

## Backend: provisto

El backend del proyecto se incluye y está funcional. Para ejecutar el backend podés hacerlo con el script `dev`

```bash
npm run dev
```

Los endpoints implementados son los siguientes

| Método | URL                                                     | Descripción                       |
|--------|---------------------------------------------------------|-----------------------------------|
| GET    | `/api/pinturas/`                                        | Obtiene todas las pinturas       |
| GET    | `/api/pinturas?nombre=chi&artista=ri&orden=anio` | Obtiene todas las pinturas filtradas por nombre y artista y ordenadas por un campo específico |
| GET    | `/api/pinturas/{id}`                                    | Obtiene una pintura por Id        |
| POST   | `/api/pinturas/`                                        | Crea una pintura                  |
| PUT    | `/api/pinturas/{id}`                                    | Modifica los datos de una pintura |
| DELETE | `/api/pinturas/{id}`                                    | Elimina una pintura               |

## Requisitos Funcionales que debés implementar

1. **Opción de la barra de navegación**  
   En la barra de navegación de la aplicación debe incluir una nueva opción: *Pinturas*. Esta opción debe navegar hacia el componente que contendrá el listado de pinturas que vos debés crear. 

2. **Listado de pinturas**  
   En un nuevo componente se debe mostrar el listado de pinturas. El listado debe estar implementado en dos componentes: el primero contendrá todos los elementos que aparecen una vez. El segundo componente implementará la interfaz de usuario que muestra cada fila de la tabla. 

3. **Formato del listado**  
   Desde el punto de vista de la estructura: el listado debe ser representado como una tabla html. Debe tener definidos un encabezado y un cuerpo.

4. **Modificación**  
   Mediante la navegación a otro componente, a partir de un botón que aparecerá en cada fila del listado, se debe permitir modificar el contenido de los campos `tecnica` y `anio` de cada pintura. El componente que permite la edición debe además exhibir el id de la pintura y su nombre. Cuando se vuelve al listado desde este componente los datos ya se deben visualizar con su valor actual sin interacción extra del usuario.

5. **Validación**  
   Tenés que validar que ambos campos (`tecnica` y `anio`) estén completos y que el año contenga valores entre 1200 y 2025.


## Requisitos Técnicos

- Frontend:
   - Implementado con React.js
   - Estilos y apariencia con: Bootstrap, Tailwind, css
   - Interacción con el backend usando Axios
   - Forms (en el caso de utilizarse) con react-hook-form
   - Navegación y rutas con react-router-dom 

## Tiempo de resolución

Tenés un tiempo de 90 minutos para resolver el ejercicio

## Entrega

- Comprimir la carpeta `frontend/` en un `.zip` **sin incluir `node_modules`**.
- Nombrar el archivo como: `parcial_2_3k5_<legajo>_<apellido>.zip`. Reemplazá `<legajo>` y `<apellido>` por tu legajo y tu apellido.
- Subir el archivo comprimido a la UV (moodle) en el parcial
- Permanecer en el lugar *con la aplicación funcionando* hasta que se realice el coloquio. 

## Evaluación

**Rúbrica (10 puntos):**
1. Opción de barra de navegación y navegación – 1 punto
2. Listado de pinturas  – 2 puntos (*)
3. Componente que representa la fila  – 2 puntos
4. Botón modificar en cada fila – 1 punto (*)
5. Navegación hacia y desde el componente de edición – 1 punto (*)
6. Actualización de los datos de la pintura – 1 punto (*)
7. Validación – 1 punto
8. Organización del código y uso de Bootstrap – 1 punto

Los items marcados con (*) deben estar completamente funcionales para aprobar el parcial.

**Aprobación:** 6 puntos y la implementación de los items marcados

**Coloquio (10 puntos)**  
Si el caso práctico resulta aprobado debés dar un coloquio consistente en el agregado de nuevos requisitos al frontend que deberás implementar sin ayuda de herramientas de AI. Es posible que también incluya preguntas.

**Lista de verificación antes de entregar**
- [ ] Se agregó opción "Pinturas" en la barra de navegación.
- [ ] Se muestra listado en tabla usando dos componentes.
- [ ] Cada fila tiene botón “Modificar”.
- [ ] Se puede editar tecnica y anio (validados).
- [ ] Los cambios se reflejan al volver al listado.
- [ ] Aplicación funcionando localmente.

**Nota del parcial**  
La nota del parcial resultará del promedio entre las dos notas. Para aprobar **es requisito que ambas instancias** de aprobación estén aprobadas.

