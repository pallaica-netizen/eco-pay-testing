
import pytest
from eco_pay import procesar_pago

PAYLOADS = ["'; DROP TABLE cuentas;--", "<script>alert(1)</script>",
            "../../etc/passwd", "CTA-001 OR 1=1", "A" * 500]

@pytest.mark.parametrize("payload", PAYLOADS)
def test_inyeccion_en_cuenta_origen(payload):
    with pytest.raises(ValueError):
        procesar_pago(10.0, payload, "CTA-002")

@pytest.mark.parametrize("payload", PAYLOADS)
def test_inyeccion_en_cuenta_destino(payload):
    with pytest.raises(ValueError):
        procesar_pago(10.0, "CTA-001", payload)

@pytest.mark.parametrize("monto", ["100; DROP TABLE", None, True, [1]])
def test_monto_no_numerico(monto):
    with pytest.raises(ValueError):
        procesar_pago(monto, "CTA-001", "CTA-002")
