import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from src.database.models import Base
from src.database.config import get_db
from src.reservas.api import app

TEST_DATABASE_URL = "postgresql://postgres:postgres@localhost:5433/ticketfast_test"

engine_test = create_engine(TEST_DATABASE_URL)

@pytest.fixture(scope="session")
def create_tables():
    Base.metadata.create_all(bind=engine_test)
    yield
    Base.metadata.drop_all(bind=engine_test)

@pytest.fixture()
def db_session(create_tables):
    connection = engine_test.connect()
    transaction = connection.begin()
    session = Session(bind=connection)
    yield session
    session.close()
    transaction.rollback()
    connection.close()

@pytest.fixture()
def client_con_bd(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    c = TestClient(app, raise_server_exceptions=True)
    yield c
    app.dependency_overrides.clear()
