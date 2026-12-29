-- Paradigmas de Programación · 2º parcial · Caso de estudio 1 (ejercitación práctica)
-- Paradigma funcional: televisión por cable.

-- 1) Monto final con el descuento del tipo de cliente (1: 3 %, 2: 5 %, 3: 7 %); otro código → 0.
funcion1 :: Integer -> Float -> Float
funcion1 tipo monto
  | tipo == 1 = monto - monto * 3 / 100
  | tipo == 2 = monto - monto * 5 / 100
  | tipo == 3 = monto - monto * 7 / 100
  | otherwise = 0

-- Abonados por período (la lista que da el enunciado).
lista :: [Integer]
lista = [1808, 2619, 3995, 4428, 2448, 7811]

-- 2) Los elementos de la lista que están entre desde y hasta, sin los extremos.
funcion2 :: Integer -> Integer -> [Integer]
funcion2 desde hasta = [x | x <- lista, x > desde, x < hasta]

-- 3) Porcentaje de elementos mayores que p y pares, sobre el total (todo recursivo).
cuantos :: [Integer] -> Integer -> Integer
cuantos [] _ = 0
cuantos (x:xs) p
  | x > p && even x = 1 + cuantos xs p
  | otherwise       = cuantos xs p

largo :: [Integer] -> Integer
largo [] = 0
largo (_:xs) = 1 + largo xs

funcion3 :: Integer -> Float
funcion3 p = fromIntegral (cuantos lista p) * 100 / fromIntegral (largo lista)
