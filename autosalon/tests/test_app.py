import os
import tempfile
import sys
import pytest
# Ensure project package is on sys.path so tests can import app
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import app
from models import db, Wand

@pytest.fixture
def client(tmp_path, monkeypatch):
    db_path = tmp_path / 'test_ollivanders.db'
    uri = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_DATABASE_URI'] = uri
    app.config['TESTING'] = True
    with app.app_context():
        db.create_all()
        w = Wand(wood='Holly', core='Phoenix feather', length=11, price=100.0)
        db.session.add(w)
        db.session.commit()
    with app.test_client() as client:
        yield client

def test_index(client):
    rv = client.get('/')
    assert rv.status_code == 200
    assert 'Интернет-магазин палочек Оливандера' in rv.get_data(as_text=True)

def test_api_wands_get(client):
    rv = client.get('/api/wands')
    assert rv.status_code == 200
    data = rv.get_json()
    assert isinstance(data, list)
    assert data[0]['wood'] == 'Holly'

def test_api_wands_post(client):
    rv = client.post('/api/wands', json={'wood':'Vine','core':'Dragon heartstring','length':12, 'price':150.0})
    assert rv.status_code == 201
    assert 'id' in rv.get_json()

def test_api_customers_and_sales(client):
    # create customer
    rv = client.post('/api/customers', json={'name':'Client1','phone':'+700000'})
    assert rv.status_code == 201
    cust_id = rv.get_json()['id']
    # create wand
    rv = client.post('/api/wands', json={'wood':'Oak','core':'Unicorn hair','length':10, 'price':80.0})
    assert rv.status_code == 201
    wand_id = rv.get_json()['id']
    # create sale
    rv = client.post('/api/sales', json={'wand_id': wand_id, 'customer_id': cust_id, 'price': 80.0})
    assert rv.status_code == 201
    sale_id = rv.get_json()['id']
    # get sales list
    rv = client.get('/api/sales')
    assert rv.status_code == 200
    sales = rv.get_json()
    assert any(s['id'] == sale_id for s in sales)
