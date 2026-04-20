import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from app.main import app

# Create a clean database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_add_and_search_recipe():
    # 1. Add a recipe
    client.post("/recipes/", json={
        "title": "Oven Potatoes",
        "is_vegetarian": True,
        "servings": 4,
        "ingredients": "potatoes, salt, oil",
        "instructions": "Bake in the oven until crispy."
    })

    # 2. Test search: Serves 4 and contains potatoes
    response = client.get("/recipes/?servings=4&include_ing=potatoes")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Oven Potatoes"


def test_exclude_ingredient_search():
    # Add a recipe with salmon
    client.post("/recipes/", json={
        "title": "Salmon Bake",
        "is_vegetarian": False,
        "servings": 2,
        "ingredients": "salmon, lemon",
        "instructions": "Place in oven."
    })

    # Search for oven recipes WITHOUT salmon
    response = client.get("/recipes/?search=oven&exclude_ing=salmon")
    assert response.status_code == 200
    # Should be 0 because we only added one recipe and it contains salmon
    assert len(response.json()) == 0