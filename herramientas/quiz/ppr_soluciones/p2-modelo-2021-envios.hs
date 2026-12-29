-- Paradigmas de Programación · 2º parcial · Tema 2.1 (2021)
-- Paradigma funcional: envíos a domicilio.

-- 1) Tarifa por unidad según la zona; zona desconocida → 0.
funcion1 :: String -> Integer
funcion1 zona
  | zona == "Norte"  = 20
  | zona == "Sur"    = 30
  | zona == "Centro" = 10
  | otherwise        = 0

-- 2) Los importes (cantidad × tarifa de la zona) mayores o iguales a la referencia.
funcion2 :: [Integer] -> String -> Integer -> [Integer]
funcion2 cantidades zona ref = [i | c <- cantidades, let i = c * funcion1 zona, i >= ref]

-- 3) Cuántos importes son mayores o iguales a la referencia (recursiva).
funcion3 :: [Integer] -> Integer -> Integer
funcion3 [] _ = 0
funcion3 (i:is) ref
  | i >= ref  = 1 + funcion3 is ref
  | otherwise = funcion3 is ref
