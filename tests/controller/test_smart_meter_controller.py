import pytest
from fastapi.testclient import TestClient
from src.main import app
import uuid


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


@pytest.mark.parametrize("meter_id", [10, 20, 30])
def test_get_smart_meter(client, meter_id):
    response = client.get(f"/smart-meter/by-meter-identifier/{meter_id}")
    assert response.status_code == 200
    
