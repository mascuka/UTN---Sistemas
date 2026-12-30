// Desafío 2 · Proceso de un archivo JSON (solución propuesta, hecha por nosotros)
// Correr en la carpeta que tiene personas.json:   node desafio2.js
const fs = require('fs');

class Persona {
    constructor(nombre, apellido, edad) {
        this.nombre = nombre;
        this.apellido = apellido;
        this.edad = edad;
    }
}

// La colección en memoria: un objeto Persona por cada elemento del archivo
const personas = JSON.parse(fs.readFileSync('personas.json', 'utf-8'))
    .map(p => new Persona(p.nombre, p.apellido, p.edad));

// Para mostrar "Potter, Harry" a partir de "POTTER" y "HARRY"
const titulo = s => s.toLowerCase().replace(/(^|\s)\S/g, l => l.toUpperCase());

// 1. Promedio entero de las edades
const promedio = Math.round(personas.reduce((suma, p) => suma + p.edad, 0) / personas.length);
console.log('1. Promedio de edades:', promedio);

// 2. La persona más joven (si hay empate, la primera del archivo: reduce se queda con la anterior)
const joven = personas.reduce((menor, p) => p.edad < menor.edad ? p : menor);
console.log('2. Más joven:', `${titulo(joven.apellido)}, ${titulo(joven.nombre)}`);

// 3. Nombres de los GOMEZ, ordenados alfabéticamente y separados por ", "
const gomez = personas.filter(p => p.apellido === 'GOMEZ').map(p => p.nombre).sort();
console.log('3. GOMEZ:', gomez.join(', '));
// (el campus pedía cargar desde el primero que empieza con N, separados por "," sin espacios)
console.log('   Desde la N:', gomez.slice(gomez.findIndex(n => n.startsWith('N'))).join(','));

// 4. Suma de edades: nombre de longitud par y apellido de longitud impar
//    (la longitud del texto, como la corrige el campus: "JOSE CARLOS" cuenta el espacio, 11)
const suma = personas
    .filter(p => p.nombre.length % 2 === 0 && p.apellido.length % 2 === 1)
    .reduce((total, p) => total + p.edad, 0);
console.log('4. Suma de edades (nombre par, apellido impar):', suma);

// 5. Mayores, menores y apellidos de la A a la L y de la M a la Z
const conteo = {
    mayores: personas.filter(p => p.edad > 18).length,
    menores: personas.filter(p => p.edad <= 18).length,
    primeraMitad: personas.filter(p => p.apellido[0] >= 'A' && p.apellido[0] <= 'L').length,
    segundaMitad: personas.filter(p => p.apellido[0] >= 'M' && p.apellido[0] <= 'Z').length
};
console.log('5.', JSON.stringify(conteo));

// 6. Cuántas personas hay con cada apellido (las propiedades, en minúsculas)
const porApellido = {};
for (const ap of ['CASTILLO', 'DIAZ', 'FERRER', 'PINO', 'ROMERO']) {
    porApellido[ap.toLowerCase()] = personas.filter(p => p.apellido === ap).length;
}
console.log('6.', JSON.stringify(porApellido));
