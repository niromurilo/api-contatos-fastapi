def test_lista_vazia_sem_arquivo(client):
    resposta = client.get("/contatos")
    assert resposta.status_code == 200
    assert resposta.json() == []


def test_criar_contato_devolve_201(client):
    resposta = client.post("/contatos", json={"nome": "Ana", "email": "ana@exemplo.com"})
    assert resposta.status_code == 201
    assert resposta.json()["contato"] == {"id": 1, "nome": "Ana", "email": "ana@exemplo.com"}


def test_ids_crescem(client, ana):
    resposta = client.post("/contatos", json={"nome": "Bia", "email": "bia@exemplo.com"})
    assert resposta.json()["contato"]["id"] == ana["id"] + 1


def test_listar_contatos(client, ana):
    assert client.get("/contatos").json() == [ana]


def test_buscar_por_id(client, ana):
    resposta = client.get(f"/contatos/{ana['id']}")
    assert resposta.status_code == 200
    assert resposta.json() == ana


def test_buscar_inexistente_devolve_404(client):
    assert client.get("/contatos/999").status_code == 404


def test_atualizar_contato(client, ana):
    resposta = client.put(
        f"/contatos/{ana['id']}", json={"nome": "Ana Silva", "email": "ana.silva@exemplo.com"}
    )
    assert resposta.status_code == 200
    assert client.get(f"/contatos/{ana['id']}").json()["nome"] == "Ana Silva"


def test_atualizar_mantendo_o_proprio_email(client, ana):
    resposta = client.put(f"/contatos/{ana['id']}", json={"nome": "Ana S.", "email": "ANA@exemplo.com"})
    assert resposta.status_code == 200


def test_atualizar_inexistente_devolve_404(client):
    resposta = client.put("/contatos/999", json={"nome": "X", "email": "x@exemplo.com"})
    assert resposta.status_code == 404


def test_atualizar_para_email_de_outro_devolve_409(client, ana):
    bia = client.post("/contatos", json={"nome": "Bia", "email": "bia@exemplo.com"}).json()["contato"]
    resposta = client.put(f"/contatos/{bia['id']}", json={"nome": "Bia", "email": "ana@exemplo.com"})
    assert resposta.status_code == 409


def test_apagar_contato_devolve_204_sem_corpo(client, ana):
    resposta = client.delete(f"/contatos/{ana['id']}")
    assert resposta.status_code == 204
    assert resposta.content == b""
    assert client.get(f"/contatos/{ana['id']}").status_code == 404


def test_apagar_inexistente_devolve_404(client):
    assert client.delete("/contatos/999").status_code == 404


def test_email_duplicado_devolve_409(client, ana):
    resposta = client.post("/contatos", json={"nome": "Outra", "email": "ana@exemplo.com"})
    assert resposta.status_code == 409


def test_email_duplicado_ignora_maiusculas(client, ana):
    resposta = client.post("/contatos", json={"nome": "Outra", "email": "Ana@Exemplo.com"})
    assert resposta.status_code == 409


def test_nome_vazio_devolve_422(client):
    resposta = client.post("/contatos", json={"nome": "", "email": "a@exemplo.com"})
    assert resposta.status_code == 422


def test_nome_so_com_espacos_devolve_422(client):
    resposta = client.post("/contatos", json={"nome": "   ", "email": "a@exemplo.com"})
    assert resposta.status_code == 422


def test_nome_e_salvo_sem_espacos_nas_pontas(client):
    resposta = client.post("/contatos", json={"nome": "  Caio  ", "email": "caio@exemplo.com"})
    assert resposta.json()["contato"]["nome"] == "Caio"


def test_email_invalido_devolve_422(client):
    resposta = client.post("/contatos", json={"nome": "Ana", "email": "nao-e-email"})
    assert resposta.status_code == 422
