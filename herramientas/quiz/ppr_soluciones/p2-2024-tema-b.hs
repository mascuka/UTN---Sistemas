-- Paradigmas de Programación · 2º parcial práctico 2024 · Turno 2 · Tema B
-- Paradigma funcional: alfajores artesanales.

-- 1) Peso en gramos por unidad según el código del alfajor (0.0 si el código no está en la tabla).
funcion1 :: String -> Float
funcion1 codigo
  | codigo == "MT"  = 250.0
  | codigo == "TDL" = 360.0
  | codigo == "DDL" = 300.0
  | codigo == "DM"  = 180.0
  | otherwise       = 0.0

-- 2) Los precios mayores o iguales a la referencia.
funcion2 :: [Float] -> Float -> [Float]
funcion2 precios ref = [p | p <- precios, p >= ref]

-- 3) Cuántos códigos de la lista son iguales al de referencia (recursiva).
funcion3 :: [String] -> String -> Integer
funcion3 [] _ = 0
funcion3 (c:cs) ref
  | c == ref  = 1 + funcion3 cs ref
  | otherwise = funcion3 cs ref
