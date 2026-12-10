
import pytest

@pytest.fixture(autouse=True)
def db_limpia():
    import base_datos
    base_datos.reiniciar_db()
