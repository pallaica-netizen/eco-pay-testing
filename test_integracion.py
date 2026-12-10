
import pytest
from eco_pay import procesar_pago
from base_datos import debitar_saldo, acreditar_saldo, SALDOS_DB

def test_integracion_pago_exitoso():
    pago = procesar_pago(200.0, "CTA-001", "CTA-002")
    assert pago["estado"] == "APROBADO"
    assert debitar_saldo(pago["cuenta_origen"], pago["monto"]) == 300.0
    assert acreditar_saldo(pago["cuenta_destino"], pago["monto"]) == 250.0

def test_integracion_saldo_insuficiente():
    pago = procesar_pago(100.0, "CTA-002", "CTA-001")
    with pytest.raises(ValueError):
        debitar_saldo(pago["cuenta_origen"], pago["monto"])
    assert SALDOS_DB["CTA-002"] == 50.0

def test_integracion_pago_invalido_no_toca_saldo():
    with pytest.raises(ValueError):
        procesar_pago(-5.0, "CTA-001", "CTA-002")
    assert SALDOS_DB["CTA-001"] == 500.0
