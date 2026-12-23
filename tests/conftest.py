import pytest
from fastapi.testclient import TestClient

from app import reservas
from app.main import app


@pytest.fixture(autouse=True)
def sin_reservas():
    """Cada test empieza sin reservas guardadas."""
    reservas.reservas.clear()
    yield
    reservas.reservas.clear()


@pytest.fixture
def cliente():
    return TestClient(app)
