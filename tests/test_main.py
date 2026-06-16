import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db

# Setup do Banco de Dados em Memória para Testes
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Cria as tabelas temporárias
Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

# --- INÍCIO DOS TESTES CRUD ---

def test_criar_funcionario():
    response = client.post(
        "/funcionarios/",
        json={"nome": "João Silva", "cargo": "Analista Fiscal", "salario": 4500.00, "departamento": "Fiscal"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == "João Silva"
    assert "id" in data

def test_listar_funcionarios():
    response = client.get("/funcionarios/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_buscar_funcionario_existente():
    # Cria um para garantir que existe
    post_resp = client.post(
        "/funcionarios/",
        json={"nome": "Maria Souza", "cargo": "Assistente de DP", "salario": 3200.00, "departamento": "RH"}
    )
    func_id = post_resp.json()["id"]

    response = client.get(f"/funcionarios/{func_id}")
    assert response.status_code == 200
    assert response.json()["nome"] == "Maria Souza"

def test_atualizar_funcionario():
    # Cria
    post_resp = client.post(
        "/funcionarios/",
        json={"nome": "Pedro", "cargo": "Estagiário", "salario": 1500.00, "departamento": "TI"}
    )
    func_id = post_resp.json()["id"]

    # Atualiza
    response = client.put(
        f"/funcionarios/{func_id}",
        json={"nome": "Pedro Henrique", "cargo": "Desenvolvedor Junior", "salario": 3500.00, "departamento": "TI"}
    )
    assert response.status_code == 200
    assert response.json()["cargo"] == "Desenvolvedor Junior"
    assert response.json()["salario"] == 3500.00

def test_deletar_funcionario():
    # Cria
    post_resp = client.post(
        "/funcionarios/",
        json={"nome": "Ana", "cargo": "Gerente", "salario": 9000.00, "departamento": "Diretoria"}
    )
    func_id = post_resp.json()["id"]

    # Deleta
    delete_resp = client.delete(f"/funcionarios/{func_id}")
    assert delete_resp.status_code == 204

    # Verifica se deletou
    get_resp = client.get(f"/funcionarios/{func_id}")
    assert get_resp.status_code == 404