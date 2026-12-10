
from eco_pay import procesar_pago, formatear_respuesta
from base_datos import debitar_saldo, acreditar_saldo

def test_flujo_e2e_matricula():
    # 1. Entrada de datos
    datos = {"monto": 50.0, "origen": "CTA-001", "destino": "CTA-002"}
    # 2. Procesamiento
    res = procesar_pago(datos["monto"], datos["origen"], datos["destino"])
    saldo_o = debitar_saldo(datos["origen"], res["monto"])
    saldo_d = acreditar_saldo(datos["destino"], res["monto"])
    # 3. Respuesta formateada
    msg = formatear_respuesta(res)
    assert msg.startswith("[APROBADO] TXN-")
    assert "$50.00" in msg and "CTA-001 -> CTA-002" in msg
    assert saldo_o == 450.0 and saldo_d == 100.0
