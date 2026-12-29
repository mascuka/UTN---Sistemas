-- Paradigmas de Programación · 2º parcial · Caso de estudio 2 (repaso 2021)
-- Paradigma funcional: la cantina de la escuela.

-- 1) Porcentaje de recargo según la forma de cobro; código desconocido → -1.
funcion1 :: String -> Float
funcion1 cod
  | cod == "E"  = 0
  | cod == "D"  = 10
  | cod == "TC" = 25
  | otherwise   = -1

-- 2) Los importes entre el mínimo y el máximo (enteros), incluidos.
funcion2 :: [Float] -> Integer -> Integer -> [Float]
funcion2 importes minimo maximo = [i | i <- importes, i >= fromIntegral minimo, i <= fromIntegral maximo]

-- 3) Cuántos importes finales superan la referencia (recursiva); código no válido → 0.
funcion3 :: [Float] -> String -> Float -> Integer
funcion3 importes cod ref
  | funcion1 cod == -1 = 0
  | otherwise          = contar importes
  where
    contar [] = 0
    contar (i:is)
      | i + i * funcion1 cod / 100 > ref = 1 + contar is
      | otherwise                       = contar is
