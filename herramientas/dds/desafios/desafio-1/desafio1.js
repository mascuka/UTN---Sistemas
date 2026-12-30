// Desafío 1 · Conteos sobre conjuntos de números aleatorios (solución propuesta, hecha por nosotros)
// Instalar la librería y correr:   npm install seedrandom   y   node desafio1.js
const seedrandom = require('seedrandom');

// 1.000.000 de enteros con la semilla 1763519, cada uno con int32()
const rng = seedrandom(1763519);
const numeros = [];
for (let i = 0; i < 1000000; i++) {
    numeros.push(rng.int32());
}

// 1. Positivos y negativos (el 0 no es ninguno de los dos)
let positivos = 0, negativos = 0;
for (const n of numeros) {
    if (n > 0) positivos++;
    else if (n < 0) negativos++;
}
console.log('1. Positivos:', positivos);
console.log('1. Negativos:', negativos);

// 2. Resto al dividir por 7 igual a 0, 3, 5 o 6.
//    En JavaScript el resto lleva el signo del número (-10 % 7 da -3): así lo corrige el campus,
//    de los negativos solo cuentan los de resto 0
let conResto = 0;
for (const n of numeros) {
    const resto = n % 7;
    if (resto === 0 || resto === 3 || resto === 5 || resto === 6) conResto++;
}
console.log('2. Resto 0, 3, 5 o 6:', conResto);

// 3. Contadores por el dígito de las decenas (2134 -> posición 3; 32405 -> posición 0)
const decenas = new Array(10).fill(0);
for (const n of numeros) {
    decenas[Math.floor(Math.abs(n) / 10) % 10]++;
}
console.log('3. Decenas:', `{${decenas.join(',')}}`);

// 4. El menor y su posición (el primero generado es la posición 1)
let menor = numeros[0], posicion = 1;
for (let i = 1; i < numeros.length; i++) {
    if (numeros[i] < menor) {
        menor = numeros[i];
        posicion = i + 1;
    }
}
console.log('4. Menor:posición', `${menor}:${posicion}`);

// 5. Cuántos tienen el mismo signo que el anterior (el primero no cuenta)
let mismoSigno = 0;
for (let i = 1; i < numeros.length; i++) {
    if (Math.sign(numeros[i]) === Math.sign(numeros[i - 1])) mismoSigno++;
}
console.log('5. Mismo signo que el anterior:', mismoSigno);

// 6. Promedio (redondeado con Math.round) de los que tienen exactamente 6 dígitos (sin contar el signo)
let suma = 0, cantidad = 0;
for (const n of numeros) {
    if (Math.abs(n) >= 100000 && Math.abs(n) <= 999999) {
        suma += n;
        cantidad++;
    }
}
console.log('6. Promedio de los de 6 dígitos:', Math.round(suma / cantidad));
