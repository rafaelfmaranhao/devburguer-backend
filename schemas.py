from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# ── Usuários ──────────────────────────────────────────────

class UsuarioBase(BaseModel):
    nome: str
    email: EmailStr


class UsuarioCriar(UsuarioBase):
    senha: str  # adicione campos extras aqui se necessário (ex: senha)


class UsuarioAtualizar(BaseModel):
    nome: Optional[str] = None
    email: Optional[EmailStr] = None
    ativo: Optional[bool] = None


class UsuarioResposta(UsuarioBase):
    id: int
    ativo: bool
    criado_em: datetime

    class Config:
        from_attributes = True


# ── Produtos ──────────────────────────────────────────────

class ProdutoBase(BaseModel):
    nome: str
    descricao: Optional[str] = None
    preco: int  # em centavos (ex: R$ 19,90 → 1990)
    estoque: int = 0


class ProdutoCriar(ProdutoBase):
    pass


class ProdutoAtualizar(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    preco: Optional[int] = None
    estoque: Optional[int] = None


class ProdutoResposta(ProdutoBase):
    id: int
    criado_em: datetime

    class Config:
        from_attributes = True
