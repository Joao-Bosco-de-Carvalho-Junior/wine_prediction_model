import pytest
import json
from app import app
from model import Session, Wine

# To run: pytest -v test_api.py

@pytest.fixture
def client():
    """Configura o cliente de teste para a aplicação Flask"""
    app.config['TESTING'] = True
    session = Session()
    existing_ids = {wine_id for (wine_id,) in session.query(Wine.id).all()}
    session.close()

    with app.test_client() as client:
        yield client

        session = Session()
        created_ids = [
            wine_id for (wine_id,) in session.query(Wine.id).all()
            if wine_id not in existing_ids
        ]
        session.close()

        for wine_id in created_ids:
            client.delete(f'/wine?id={wine_id}')

@pytest.fixture
def sample_wine_data():
    """Dados de exemplo para teste de vinho"""
    return {
        "alcohol": 14.0,
        "malic_acid": 2.0,
        "ash": 2.5,
        "alcalinity_of_ash": 15.0,
        "magnesium": 150,
        "total_phenols": 3.0,
        "flavanoids": 3.0,
        "non_flavanoid_phenols": 0.15,
        "proanthocyanins": 2.0,
        "color_intensity": 5.0,
        "hue": 1.0,
        "od280_od315": 3.0,
        "proline": 1300
    }

def test_home_redirect(client):
    """Testa se a rota home redireciona para o frontend"""
    response = client.get('/')
    assert response.status_code == 302
    assert '/front/index.html' in response.location

def test_docs_redirect(client):
    """Testa se a rota docs redireciona para openapi"""
    response = client.get('/docs')
    assert response.status_code == 302
    assert '/openapi' in response.location

def test_get_wines_empty(client):
    """Testa a listagem de vinhos quando não há nenhum"""
    response = client.get('/wines')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'wines' in data
    assert isinstance(data['wines'], list)

def test_add_wine_prediction(client, sample_wine_data):
    """Testa a adição de um vinho com predição"""
    # Agora testamos a adição
    response = client.post('/wine', 
                          data=json.dumps(sample_wine_data),
                          content_type='application/json')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    
    # Verifica se o vinho foi criado com todas as informações
    assert data['alcohol'] == sample_wine_data['alcohol']
    assert data['malic_acid'] == sample_wine_data['malic_acid']
    assert data['ash'] == sample_wine_data['ash']
    assert data['alcalinity_of_ash'] == sample_wine_data['alcalinity_of_ash']
    assert data['magnesium'] == sample_wine_data['magnesium']
    assert data['total_phenols'] == sample_wine_data['total_phenols']
    assert data['flavanoids'] == sample_wine_data['flavanoids']
    assert data['non_flavanoid_phenols'] == sample_wine_data['non_flavanoid_phenols']
    assert data['proanthocyanins'] == sample_wine_data['proanthocyanins']
    assert data['color_intensity'] == sample_wine_data['color_intensity']
    assert data['hue'] == sample_wine_data['hue']
    assert data['od280_od315'] == sample_wine_data['od280_od315']
    assert data['proline'] == sample_wine_data['proline']
    
    # Verifica se a predição foi feita (outcome deve estar presente)
    assert 'outcome' in data
    assert data['outcome'] in [1, 2, 3]  # Tipo de vinho deve ser 1, 2 ou 3

def test_add_duplicate_wine(client, sample_wine_data):
    """Testa a adição de um vinho duplicado"""
    # Primeiro adiciona o vinho
    client.post('/wine', 
                data=json.dumps(sample_wine_data),
                content_type='application/json')
    
    # Tenta adicionar novamente
    response = client.post('/wine', 
                          data=json.dumps(sample_wine_data),
                          content_type='application/json')
    
    assert response.status_code == 409
    data = json.loads(response.data)
    assert 'message' in data
    assert 'já existente' in data['message']

def test_get_wine_by_id(client, sample_wine_data):
    """Testa a busca de um vinho por id"""
    # Primeiro adiciona o vinho
    create_response = client.post(
        '/wine',
        data=json.dumps(sample_wine_data),
        content_type='application/json',
    )
    wine_id = json.loads(create_response.data)['id']
    
    # Busca o vinho por id
    response = client.get(f'/wine?id={wine_id}')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['id'] == wine_id

def test_get_nonexistent_wine(client):
    """Testa a busca de um vinho que não existe"""
    response = client.get('/wine?id=9999')
    assert response.status_code == 404
    data = json.loads(response.data)
    assert 'message' in data

def test_delete_wine(client, sample_wine_data):
    """Testa a remoção de um vinho"""
    # Primeiro adiciona o vinho
    create_response = client.post(
        '/wine',
        data=json.dumps(sample_wine_data),
        content_type='application/json',
    )
    wine_id = json.loads(create_response.data)['id']
    
    # Remove o paciente
    response = client.delete(f'/wine?id={wine_id}')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'message' in data
    assert 'removido com sucesso' in data['message']

def test_delete_nonexistent_wine(client):
    """Testa a remoção de um vinho que não existe"""
    response = client.delete('/wine?id=9999')
    assert response.status_code == 404
    data = json.loads(response.data)
    assert 'message' in data

def test_prediction_edge_cases(client):
    """Testa casos extremos para predição"""
    # Teste com valores mínimos
    min_data = {
        "alcohol": 13.5,
        "malic_acid": 1.0,
        "ash": 2.0,
        "alcalinity_of_ash": 10.0,
        "magnesium": 100,
        "total_phenols": 2.0,
        "flavanoids": 2.0,
        "non_flavanoid_phenols": 0.0,
        "proanthocyanins": 1.0,
        "color_intensity": 2.0,
        "hue": 0.75,
        "od280_od315": 2.5,
        "proline": 700
    }
    
    response = client.post('/wine', 
                          data=json.dumps(min_data),
                          content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'outcome' in data
    
    # Teste com valores máximos típicos
    max_data = {
        "alcohol": 14.5,
        "malic_acid": 3.0,
        "ash": 3.0,
        "alcalinity_of_ash": 20.0,
        "magnesium": 200,
        "total_phenols": 4.0,
        "flavanoids": 4.0,
        "non_flavanoid_phenols": 0.3,
        "proanthocyanins": 3.0,
        "color_intensity": 10.0,
        "hue": 1.25,
        "od280_od315": 4.0,
        "proline": 1900
    }
    
    response = client.post('/wine', 
                          data=json.dumps(max_data),
                          content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'outcome' in data

