
SALDOS_INICIALES = {"CTA-001": 500.0, "CTA-002": 50.0}
SALDOS_DB = dict(SALDOS_INICIALES)

def reiniciar_db():
    SALDOS_DB.clear()
    SALDOS_DB.update(SALDOS_INICIALES)

def debitar_saldo(cuenta: str, monto: float) -> float:
    if cuenta not in SALDOS_DB or SALDOS_DB[cuenta] < monto:
        raise ValueError("Saldo insuficiente o cuenta inexistente.")
    SALDOS_DB[cuenta] -= monto
    return SALDOS_DB[cuenta]

def acreditar_saldo(cuenta: str, monto: float) -> float:
    if cuenta not in SALDOS_DB:
        raise ValueError("Cuenta inexistente.")
    SALDOS_DB[cuenta] += monto
    return SALDOS_DB[cuenta]
