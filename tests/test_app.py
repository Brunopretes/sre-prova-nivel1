import sys
sys.path.insert(0, '../app')

from app import app
import pytest

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_endpoint(client):
    """Testa se o endpoint principal funciona"""
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert 'message' in data
    assert 'version' in data

def test_health_endpoint(client):
    """Testa se o endpoint de saúde funciona"""
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'

def test_request_counter(client):
    """Testa se o contador de requisições funciona"""
    # Pega contador inicial
    metrics_before = client.get('/metrics').get_json()
    count_before = metrics_before['total_requests']

    # Faz 2 requisições ao endpoint /
    client.get('/')
    client.get('/')

    # Pega contador depois das requisições
    metrics_after = client.get('/metrics').get_json()
    count_after = metrics_after['total_requests']

    assert count_after == count_before + 2
