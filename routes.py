from fastapi import APIRouter, HTTPException, Response

from database import ler_contatos, salvar_contatos
from models import Contato

router = APIRouter()


def _buscar_indice(contatos, id):
    for indice, contato in enumerate(contatos):
        if contato["id"] == id:
            return indice
    raise HTTPException(status_code=404, detail="Contato não encontrado")


def _email_em_uso(contatos, email, ignorar_id=None):
    email = email.lower()
    return any(
        c["email"].lower() == email and c["id"] != ignorar_id for c in contatos
    )


@router.get("/contatos")
def listar_contatos():
    return ler_contatos()


@router.get("/contatos/{id}")
def buscar_contato(id: int):
    contatos = ler_contatos()
    return contatos[_buscar_indice(contatos, id)]


@router.post("/contatos", status_code=201)
def adicionar_contato(contato: Contato):
    contatos = ler_contatos()
    if _email_em_uso(contatos, contato.email):
        raise HTTPException(status_code=409, detail="E-mail já cadastrado")

    novo_id = max((c["id"] for c in contatos), default=0) + 1
    novo = {"id": novo_id, "nome": contato.nome, "email": contato.email}
    contatos.append(novo)
    salvar_contatos(contatos)
    return {"mensagem": "Contato adicionado", "contato": novo}


@router.put("/contatos/{id}")
def editar_contato(id: int, contato: Contato):
    contatos = ler_contatos()
    indice = _buscar_indice(contatos, id)
    if _email_em_uso(contatos, contato.email, ignorar_id=id):
        raise HTTPException(status_code=409, detail="E-mail já cadastrado")

    contatos[indice].update(nome=contato.nome, email=contato.email)
    salvar_contatos(contatos)
    return {"mensagem": "Contato atualizado", "contato": contatos[indice]}


@router.delete("/contatos/{id}", status_code=204)
def deletar_contato(id: int):
    contatos = ler_contatos()
    contatos.pop(_buscar_indice(contatos, id))
    salvar_contatos(contatos)
    return Response(status_code=204)
