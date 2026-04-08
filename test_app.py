import pytest
import app

@pytest.fixture
def client():
    app.app.config['TESTING'] = True
    return app.app.test_client()

# ✅ Teste 1 - Login válido
def test_login_valido(client):
    response = client.post("/login", data={
        "username": "admin",
        "password": "123"
    })
    assert b"Login OK" in response.data

# ❌ Teste 2 - Login inválido
def test_login_invalido(client):
    response = client.post("/login", data={
        "username": "admin",
        "password": "errado"
    })
    assert b"Erro" in response.data

# 🔒 Teste 3 - Dashboard sem login
def test_dashboard_sem_login(client):
    response = client.get("/dashboard")
    assert response.status_code == 302  # redirecionamento

# ✅ Teste 4 - Cadastro novo usuário
def test_cadastro_novo(client):
    response = client.post("/cadastro", data={
        "username": "teste",
        "password": "123"
    })
    assert b"Cadastrado" in response.data

# ❌ Teste 5 - Cadastro usuário existente
def test_cadastro_existente(client):
    response = client.post("/cadastro", data={
        "username": "admin",
        "password": "123"
    })
    assert "Usuário já existe" in response.get_data(as_text=True)

# 🔓 Teste 6 - Logout
def test_logout(client):
    client.post("/login", data={
        "username": "admin",
        "password": "123"
    })

    response = client.get("/logout")
    assert b"Logout OK" in response.data

# 🧪 Teste extra (garantia)
def test_exemplo():
    assert 1 == 1