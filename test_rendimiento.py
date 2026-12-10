
import time
from eco_pay import procesar_pago

def test_rendimiento_carga():
    n = 500
    t_inicio = time.perf_counter()
    for _ in range(n):
        res = procesar_pago(10.0, "CTA-001", "CTA-002")
        assert res["estado"] == "APROBADO"
    t_total = time.perf_counter() - t_inicio
    promedio_ms = (t_total / n) * 1000
    print(f"\nTransacciones: {n} | Total: {t_total:.4f} s | Latencia promedio: {promedio_ms:.4f} ms")
    assert promedio_ms < 1.0
