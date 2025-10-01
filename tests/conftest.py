# tests/conftest.py
import mongomock
import pytest
from app import create_app
from src import db as dbmod

@pytest.fixture
def client():
    app = create_app()
    app.config.update(TESTING=True)
    dbmod.col = mongomock.MongoClient().db.empleados
    dbmod.col.create_index([("email", 1)], unique=True, name="uq_email")
    dbmod.col.create_index([("puesto", 1)], name="ix_puesto")

    with app.test_client() as c:
        yield c
