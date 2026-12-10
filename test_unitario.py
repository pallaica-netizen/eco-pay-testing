
import pytest
from eco_pay import procesar_pago

def test_pago_exitoso():
    res = procesar_pago(150.0, "CTA-001", "CTA-002")
    assert res["estado"] == "APROBADO"
    assert res["monto"] == 150.0

@pytest.mark.parametrize("monto", [0, -50.0, 10001])
def test_monto_invalido(monto):
    with pytest.raises(ValueError):
        procesar_pago(monto, "CTA-001", "CTA-002")

@pytest.mark.parametrize("origen,destino", [("", "CTA-002"), ("CTA-001", ""), ("   ", "CTA-002")])
def test_cuentas_vacias(origen, destino):
    with pytest.raises(ValueError):
        procesar_pago(10.0, origen, destino)
