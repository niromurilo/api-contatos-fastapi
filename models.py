from pydantic import BaseModel, EmailStr, Field, field_validator


class Contato(BaseModel):
    nome: str = Field(min_length=1, description="Nome do contato")
    email: EmailStr

    @field_validator("nome")
    @classmethod
    def nome_nao_vazio(cls, valor: str) -> str:
        valor = valor.strip()
        if not valor:
            raise ValueError("o nome não pode ficar em branco")
        return valor
