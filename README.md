# API de Contatos

[![tests](https://github.com/niromurilo/api-contatos-fastapi/actions/workflows/tests.yml/badge.svg)](https://github.com/niromurilo/api-contatos-fastapi/actions/workflows/tests.yml)

API REST em FastAPI para cadastrar, listar, buscar, editar e remover contatos. É um projeto de estudo: pequeno, com validação de dados, códigos HTTP corretos e testes.

![Documentação interativa da API, com as rotas de contatos](assets/api.png)

## Rotas

| Método | Rota | O que faz | Respostas |
| --- | --- | --- | --- |
| GET | `/contatos` | Lista todos os contatos | 200 |
| GET | `/contatos/{id}` | Busca um contato | 200, 404 |
| POST | `/contatos` | Cria um contato | 201, 409 (e-mail já usado), 422 (dados inválidos) |
| PUT | `/contatos/{id}` | Atualiza um contato | 200, 404, 409, 422 |
| DELETE | `/contatos/{id}` | Remove um contato | 204 (sem corpo), 404 |

Regras: o e-mail precisa ser válido e não pode se repetir (maiúscula e minúscula contam como iguais); o nome não pode ficar em branco.

## Como rodar

Precisa do Python 3.11 ou mais novo.

```bash
git clone https://github.com/niromurilo/api-contatos-fastapi.git
cd api-contatos-fastapi
python -m venv .venv
.venv\Scripts\activate        # no Linux ou macOS: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

A documentação interativa abre em http://127.0.0.1:8000/docs.

## Exemplo

`POST /contatos`

```json
{
  "nome": "Ana",
  "email": "ana@example.com"
}
```

Resposta, `201 Created`:

```json
{
  "mensagem": "Contato adicionado",
  "contato": {
    "id": 1,
    "nome": "Ana",
    "email": "ana@example.com"
  }
}
```

## Testes

```bash
pytest -q
```

Cada teste usa um arquivo de contatos próprio e temporário, então os testes não mexem nos seus dados. O GitHub Actions roda os testes em Python 3.11 e 3.12.

## Organização do código

| Arquivo | O que faz |
| --- | --- |
| `main.py` | Cria a aplicação |
| `routes.py` | Rotas e regras (404, 409) |
| `models.py` | Validação dos dados com Pydantic |
| `database.py` | Lê e grava o arquivo `contatos.json` |
| `tests/` | Testes com pytest |

## Limites

- Os contatos ficam em um arquivo JSON, criado na primeira gravação. Serve para estudo, não para muitos acessos ao mesmo tempo.
- Não tem login: quem alcança a API lê e altera tudo.
- Não está publicada em nenhum servidor.

## Próximos passos

- Trocar o arquivo por um banco de dados (SQLite)
- Autenticação de usuários
- Publicar a API

## Licença

[MIT](LICENSE)
