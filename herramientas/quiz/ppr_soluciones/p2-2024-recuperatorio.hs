-- Paradigmas de Programación · Recuperatorio del 2º parcial práctico · 24/07/2024
-- Paradigma funcional: antigüedad de los empleados.

-- 1) Código de antigüedad: de 1 a 5 años → 1; de 6 a 10 → 2; más de 10 → 3; si no, 0.
funcion1 :: Integer -> Integer
funcion1 anios
  | anios >= 1 && anios <= 5  = 1
  | anios >= 6 && anios <= 10 = 2
  | anios > 10                = 3
  | otherwise                 = 0

-- 2) Los años mayores que p.
funcion2 :: [Integer] -> Integer -> [Integer]
funcion2 anios p = [a | a <- anios, a > p]

-- 3) Suma de los años pares y mayores que x (recursiva).
funcion3 :: [Integer] -> Integer -> Integer
funcion3 [] _ = 0
funcion3 (a:as) x
  | even a && a > x = a + funcion3 as x
  | otherwise       = funcion3 as x
