import unittest

from reparacion import Reparacion, ReparacionEstandar, ReparacionUrgente


class TestReparacionEstandar(unittest.TestCase):
    
    def test_reparacion_estandar_mantiene_monto_base(self):
        """Reparación estándar de electrodoméstico distinto a Ventilador mantiene monto base"""
        reparacion = ReparacionEstandar("REP001", "Juan García", "Heladera", 20000)
        
        self.assertIsInstance(reparacion, Reparacion)
        self.assertEqual(reparacion.importe_final(), 20000)
    
    def test_reparacion_estandar_descuento_10_ventilador(self):
        """Reparación estándar de Ventilador aplica descuento del 10%"""
        reparacion = ReparacionEstandar("REP002", "María López", "Ventilador", 50000)
        
        self.assertIsInstance(reparacion, Reparacion)
        self.assertAlmostEqual(reparacion.importe_final(), 45000, places=2)


class TestReparacionUrgente(unittest.TestCase):
    
    def test_reparacion_urgente_aplica_recargo_40(self):
        """Reparación urgente aplica recargo del 40%"""
        reparacion = ReparacionUrgente("REP003", "Carlos Rodríguez", "Microondas", 30000)
        
        self.assertIsInstance(reparacion, Reparacion)
        self.assertAlmostEqual(reparacion.importe_final(), 42000, places=2)


if __name__ == '__main__':
    unittest.main()
