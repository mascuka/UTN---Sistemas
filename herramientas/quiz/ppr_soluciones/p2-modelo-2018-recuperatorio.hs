-- Paradigmas de Programación · Recuperatorio del 2º parcial práctico · 04/07/2018
-- Paradigma funcional: tipos de cliente según los MB descargados.

descargas :: [Integer]
descargas = [1200, 150, 560, 300, 500, 270, 670, 1000, 200]

-- 1) Tipo de cliente: de 1 a 100 MB → 1; de 101 a 300 → 2; más de 300 → 3; si no, 0.
punto1 :: Integer -> Integer
punto1 mb
  | mb >= 1 && mb <= 100   = 1
  | mb >= 101 && mb <= 300 = 2
  | mb > 300               = 3
  | otherwise              = 0

-- 2) Cuántos clientes son del tipo 3 (recursiva).
punto2 :: [Integer] -> Integer
punto2 [] = 0
punto2 (x:xs)
  | punto1 x == 3 = 1 + punto2 xs
  | otherwise     = punto2 xs

-- 3) Las cantidades pares entre desde y hasta (incluidos).
punto3 :: [Integer] -> Integer -> Integer -> [Integer]
punto3 lista desde hasta = [x | x <- lista, even x, x >= desde, x <= hasta]
