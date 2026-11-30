import pytest
from solucion import Cliente,ClienteResidencial,ClienteComercial
def test_residencial():
 x=ClienteResidencial(1,"Ana",100,100); assert isinstance(x,Cliente); assert x.importe_pagar()==pytest.approx(10000)
def test_comercial():
 x=ClienteComercial(2,"Juan",100,100); assert isinstance(x,Cliente); assert x.importe_pagar()==pytest.approx(11500)
