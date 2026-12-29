-- Paradigmas de Programación · Trabajo práctico 2 (2024): programación funcional
-- Seguros de vehículos. Los precios y los porcentajes son Float; los kilómetros y los años, Int.

-- 1.1) Precio base del seguro: el 1 % de la valuación (0 si la valuación es negativa).
precio_base_seguro :: Float -> Float
precio_base_seguro valuacion = if valuacion > 0 then valuacion / 100 else 0

-- 1.2) Porcentaje de incremento por tipo de póliza (Tabla 1).
porcentaje_tipo_poliza :: String -> Float
porcentaje_tipo_poliza tipo = case tipo of
  "TB" -> 20
  "TC" -> 50
  "TR" -> 100
  _    -> 75

-- 1.3) Monto según el tipo de póliza: el porcentaje del tipo aplicado al precio base.
monto_tipo_poliza :: Float -> String -> Float
monto_tipo_poliza valuacion tipo = base * porcentaje / 100
  where
    base = precio_base_seguro valuacion
    porcentaje = porcentaje_tipo_poliza tipo

-- 1.4) Es 0 km si recorrió menos de 20 km.
es_0Km :: Int -> Bool
es_0Km km = km < 20

-- 1.5) 5000 si es 0 km; si no, 0.
monto_0Km :: Int -> Float
monto_0Km km = if es_0Km km then 5000 else 0

-- 1.6) Porcentaje de comisión del vendedor (Tabla 2); código desconocido → -1.
porcentaje_comision :: String -> Float
porcentaje_comision vendedor = case vendedor of
  "ven_01" -> 5
  "ven_02" -> 6
  "ven_03" -> 6.5
  _        -> -1

-- 2) Precio final = precio base + monto según tipo de póliza + monto 0 km.
precio_final_seguro :: Float -> String -> Int -> Float
precio_final_seguro valuacion tipo km = precio_base_seguro valuacion + monto_tipo_poliza valuacion tipo + monto_0Km km

-- 3) La comisión de cada venta (precio final × porcentaje del vendedor que la hizo).
--    Las listas van en paralelo; si no tienen el mismo largo, la lista vacía.
lista_comisiones :: [Float] -> [String] -> [Float]
lista_comisiones precios vendedores
  | length precios /= length vendedores = []
  | otherwise = comisiones precios vendedores
  where
    comisiones (p:ps) (v:vs) = p * porcentaje_comision v / 100 : comisiones ps vs
    comisiones _ _ = []

-- 4) Total que cobra un vendedor por sus ventas (recursiva); vendedor no válido → -1.
comision_vendedor :: String -> [Float] -> Float
comision_vendedor vendedor precios
  | porcentaje_comision vendedor < 0 = -1
  | otherwise = sumar precios
  where
    sumar [] = 0
    sumar (p:ps) = p * porcentaje_comision vendedor / 100 + sumar ps

-- 5) Patentes de los vehículos rechazados: más de 20 años de antigüedad.
lista_vehiculos_rechazados :: [(String, Int)] -> [String]
lista_vehiculos_rechazados [] = []
lista_vehiculos_rechazados ((patente, antiguedad) : resto)
  | antiguedad > 20 = patente : lista_vehiculos_rechazados resto
  | otherwise       = lista_vehiculos_rechazados resto

-- ── Solo para la instancia de recuperación ──

-- 6) Cuántas patentes tienen un precio final de seguro mayor que el monto (recursiva).
cantidad_patentes :: [(String, Float)] -> Float -> Int
cantidad_patentes [] _ = 0
cantidad_patentes ((_, precio) : resto) monto
  | precio > monto = 1 + cantidad_patentes resto monto
  | otherwise      = cantidad_patentes resto monto

-- 7) Cada patente con True si la póliza se acepta (hasta 20 años) o False si se rechaza (más de 20).
lista_vehiculos :: [(String, Int)] -> [(String, Bool)]
lista_vehiculos vehiculos = [(patente, antiguedad <= 20) | (patente, antiguedad) <- vehiculos]
