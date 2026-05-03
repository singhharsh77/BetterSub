import pytest
from app import app, db
from models import Subscription
import json

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.drop_all()

def test_create_subscription(client):
    """Test creating a valid subscription."""
    payload = {
        "name": "Netflix",
        "amount": 15.99,
        "currency": "USD",
        "frequency": "monthly",
        "next_billing_date": "2024-12-01",
        "category": "Entertainment"
    }
    response = client.post('/api/subscriptions', 
                           data=json.dumps(payload),
                           content_type='application/json')
    assert response.status_code == 201
    data = response.get_json()
    assert data['name'] == "Netflix"
    assert data['amount'] == 15.99

def test_create_subscription_invalid_amount(client):
    """Test validation: amount must be > 0 (Interface Safety check)."""
    payload = {
        "name": "Netflix",
        "amount": -5,
        "next_billing_date": "2024-12-01"
    }
    response = client.post('/api/subscriptions', 
                           data=json.dumps(payload),
                           content_type='application/json')
    assert response.status_code == 400
    data = response.get_json()
    assert "Invalid data" in data['error']

from datetime import date

def test_get_summary(client):
    """Test summary calculation logic."""
    # Add a monthly and a yearly sub
    with app.app_context():
        sub1 = Subscription(name="Monthly", amount=10, frequency="monthly", next_billing_date=date(2024, 1, 1))
        sub2 = Subscription(name="Yearly", amount=120, frequency="yearly", next_billing_date=date(2024, 1, 1))
        db.session.add(sub1)
        db.session.add(sub2)
        db.session.commit()

    response = client.get('/api/summary')
    data = response.get_json()
    # Monthly(10) + Yearly(120/12=10) = 20
    assert data['total_monthly_spend'] == 20.0
    assert data['total_count'] == 2
