import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import database  # noqa: E402
from main import app  # noqa: E402


@pytest.fixture
def client(tmp_path, monkeypatch):
    """Cada teste usa um arquivo de contatos novo e vazio."""
    monkeypatch.setattr(database, "ARQUIVO", str(tmp_path / "contatos.json"))
    return TestClient(app)


@pytest.fixture
def ana(client):
    resposta = client.post("/contatos", json={"nome": "Ana", "email": "ana@exemplo.com"})
    return resposta.json()["contato"]
