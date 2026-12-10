
"""Modulo de procesamiento de pagos ECO-Pay v1.1"""
import re

PATRON_CUENTA = re.compile(r"^[A-Za-z0-9_-]{1,20}$")
MONTO_MAXIMO = 10000

def _validar_cuenta(cuenta, nombre):
    if not isinstance(cuenta, str) or not cuenta.strip():
        raise ValueError(f"Error: {nombre} no puede estar vacia y debe ser texto.")
    if not PATRON_CUENTA.match(cuenta):
        raise ValueError(f"Error: {nombre} contiene caracteres no permitidos.")

def procesar_pago(monto: float, cuenta_origen: str, cuenta_destino: str) -> dict:
    if isinstance(monto, bool) or not isinstance(monto, (int, float)):
        raise ValueError("Error: El monto debe ser numerico.")
    if monto <= 0 or monto > MONTO_MAXIMO:
        raise ValueError("Error: Monto debe ser mayor que 0 y hasta 10000.")
    _validar_cuenta(cuenta_origen, "La cuenta de origen")
    _validar_cuenta(cuenta_destino, "La cuenta de destino")
    if cuenta_origen == cuenta_destino:
        raise ValueError("Error: Origen y destino no pueden ser iguales.")
    return {
        "estado": "APROBADO",
        "monto": monto,
        "cuenta_origen": cuenta_origen,
        "cuenta_destino": cuenta_destino,
        "transaccion_id": f"TXN-{len(cuenta_origen) * 1000 + int(monto)}",
    }

def formatear_respuesta(resp: dict) -> str:
    return (f"[{resp['estado']}] {resp['transaccion_id']} | "
            f"${resp['monto']:.2f} | {resp['cuenta_origen']} -> {resp['cuenta_destino']}")
