# Recuperatorio 1° Parcial DDS 3k5 
> Importante
> 
> Este es un archivo MD (markdown)
> Si aún no lo estás haciendo, lee este documento usando la herramienta de preview, incluida en VSCode

## 1. Modelo de Datos

La base de datos ubicada en `/datos/autos.db` ya contiene datos y obedece al siguiente modelo

### **1.1 autos**

| Campo         | Tipo                                 |
|---------------|--------------------------------------|
| id            | Int Clave Primaria Autoincremental   |
| anio          | int                                  |
| fabricante    | varchar                              |
| modelo        | varchar                              |
| categoria     | varchar                              |




### **1.2. categorias**

| Campo         | Tipo                                 |
|---------------|--------------------------------------|
| id            | Int Clave Primaria Autoincremental   |
| descripcion   | varchar                              |


## 2. Tecnología a utilizar

El ejercicio debe ser resuelto utilizando: 
    
- Node.js
- Express
- DB: Sqlite 3
- ORM: Sequelize

## 3. Estructura/Arquitectura propuesta

El proyecto inicial tiene una estructura similar a la de varios ejemplos que hemos realizado durante el curso. No obstante, no es necesario que esta estructura se respete.

**Si, es un requisito que se utilice Express router para definir las rutas.**

## 4. Requerimientos

Debés implementar una API con los siguientes endpoints:

4.1. `GET /api/autos/` Recupera todos los autos

4.2. `GET /api/autos/categoria` Recupera todos los autos de una categoría específica

> Por Ejemplo: 
>
> `GET /api/autos/SUV` recupera todos los autos cuya categoría es SUV
>
> `GET /api/autos/Pickup` recupera todos los autos cuya categoría es Pickup
>

Este mismo endpoint debe permitir filtrar por `fabricante` y `modelo`

> Por Ejemplo: 
>
> `GET /api/autos/Pickup?fabricante=toyo` recupera todos los autos de la categoria Pickup cuyo fabricante contiene "toyo"
>
> `GET /api/autos/Pickup?fabricante=toyo&modelo=taco` recupera todos los autos de la categoria Pickup cuyo fabricante contiene "toyo" y el modelo contiene "taco"

4.3. `POST /api/autos` Crea un auto

4.4. `PUT /api/autos/id` Actualiza un auto

4.5. `DELETE /api/autos/id` Elimina un auto

4.6. `GET /api/categorias/` Recupera todas las categorías


## 5. Testing/Validación

Para comprobar el funcionamiento de la API que desarrollaste podés usar herramientas como Postman, Tests unitarios o algún complemento de VSCode.

En la carpeta http podrás encontrar ya las peticiones de prueba, en este caso para el complemento REST Client.

Si no tenés el complemento instalado, solo tenés que instalarlo en VS Code e ir probando cada una de las peticiones. Podés hacer eso presionando `<send request>` cuando pasás el mouse por encima o presionando `<ctrl>+<alt>+<r>` sobre la petición que querés enviar

Recordá que tiene que estar el server levantado para que las peticiones tengan respuesta ;)

## 6. Puntaje y calificación

#### 6.1. Criterios de Evaluación

| Criterio                                   | Puntos |
|--------------------------------------------|--------|
| Definición del modelo                      |   10   |
| Endpoints 4.1. y 4.6                       |   10   |
| Endpoint 4.2.                              |   30   |
| Endpoint 4.3.                              |   15   |
| Endpoint 4.4.                              |   10   |
| Endpoint 4.5.                              |   10   |
| Estructura de código y arquitectura        |   15   |


#### 6.2. Escala de notas

| Nota | Porcentaje | Calificación     | 
|------|------------|------------------|
| 1    |            | No aprobado      |
| 2    |            | No aprobado      |
| 3    |            | No aprobado      |
| 4    | 55% a 57%  | Aprobado         |
| 5    | 58% a 59%  | Aprobado         |
| 6    | 60% a 68%  | Aprobado         |
| 7    | 69% a 77%  | Aprobado         |
| 8    | 78% a 86%  | Aprobado         |
| 9    | 87% a 95%  | Aprobado         |
| 10   | 96% a 100% | Aprobado         |


## 7. Entrega

Para entregar debés subir a la UV un archivo comprimido .zip conteniendo la carpeta `backend`

> Antes de comprimir la carpeta, tenés que borrar la carpeta `node_modules`

El archivo tiene que nombrarse con el siguiente patrón: `<apellido>_<nombre>_<legajo>.zip`

Por ejemplo, si te llamás `Juan Garcia Saravia` y tu legajo es `45044`, el archivo que debés subir será:

`garcia_saravia_juan_45044.zip`

No parece tan dificil ¿no?

