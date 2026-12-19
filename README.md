# API de Contatos 📇

API REST desenvolvida com FastAPI para gerenciamento de contatos.

O projeto permite realizar operações completas de CRUD (criar, listar, atualizar e remover contatos), além de aplicar validação de dados e organização em estrutura modular.

---

## 🚀 Tecnologias utilizadas

* Python
* FastAPI
* Pydantic

---

## 📌 Funcionalidades

* Cadastro de contatos
* Listagem de contatos
* Atualização de dados
* Remoção de contatos
* Busca de um contato pelo id
* Validação de e-mail e de nome (não aceita nome em branco)
* E-mail único (não diferencia maiúsculas de minúsculas)
* Testes automatizados com pytest e CI no GitHub Actions

---

## 🔗 Endpoints

| Método | Rota           | Descrição                 | Respostas |
| ------ | -------------- | ------------------------- | --------- |
| GET    | /contatos      | Lista todos os contatos   | 200 |
| GET    | /contatos/{id} | Busca um contato          | 200, 404 |
| POST   | /contatos      | Cria um novo contato      | 201, 409 (e-mail já usado), 422 (dados inválidos) |
| PUT    | /contatos/{id} | Atualiza um contato       | 200, 404, 409, 422 |
| DELETE | /contatos/{id} | Remove um contato         | 204 (sem corpo), 404 |

---

## 📥 Exemplo de requisição

### Criar contato

POST /contatos

```json
{
  "nome": "Murilo",
  "email": "murilo@email.com"
}
```

---

## 📤 Exemplo de resposta

`201 Created`

```json
{
  "mensagem": "Contato adicionado",
  "contato": {
    "id": 1,
    "nome": "Murilo",
    "email": "murilo@email.com"
  }
}
```

---

## 📷 Demonstração

![API funcionando](assets/api.png)

---

## ▶️ Como executar o projeto

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Acesse a documentação interativa em:
http://127.0.0.1:8000/docs

Os contatos ficam salvos no arquivo `contatos.json`, criado na primeira gravação.

---

## 🧪 Testes

```bash
pytest -q
```

Cada teste usa um arquivo de contatos próprio e temporário, então os testes não mexem nos seus dados.

---

## 📈 Melhorias futuras

* Integração com banco de dados (SQLite)
* Autenticação de usuários
* Deploy da aplicação
