-- Paradigmas de Programación · 2º parcial · Tema 2.1 (2022)
-- Paradigma funcional: capacidad de las salas del cine.

-- 1) Capacidad de la sala; código desconocido → 0.
funcion1 :: String -> Integer
funcion1 sala
  | sala == "sal1" = 50
  | sala == "sal2" = 40
  | sala == "sal3" = 30
  | sala == "sal4" = 40
  | otherwise      = 0

-- 2) Importe máximo de cada función: capacidad de su sala × la tarifa única.
funcion2 :: [String] -> Integer -> [Integer]
funcion2 salas tarifa = [funcion1 s * tarifa | s <- salas]

-- 3) Cuántas salas de la lista tienen capacidad mayor o igual al valor (recursiva).
funcion3 :: [String] -> Integer -> Integer
funcion3 [] _ = 0
funcion3 (s:ss) valor
  | funcion1 s >= valor = 1 + funcion3 ss valor
  | otherwise           = funcion3 ss valor
