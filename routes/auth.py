from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import bcrypt
from pydantic import BaseModel, EmailStr

import models
from database import get_db

router = APIRouter(prefix="/auth", tags=["Autenticação"])


class LoginDados(BaseModel):
    email: EmailStr
    senha: str


class LoginResposta(BaseModel):
    mensagem: str
    usuario_id: int
    nome: str


@router.post("/login/", response_model=LoginResposta)
def login(dados: LoginDados, db: Session = Depends(get_db)):
    usuario = db.query(models.Usuario).filter(models.Usuario.email == dados.email).first()

    if not usuario or not bcrypt.checkpw(dados.senha.encode('utf-8'), usuario.senha_hash.encode('utf-8')):
        raise HTTPException(status_code=401, detail="E-mail ou senha inválidos")

    if not usuario.ativo:
        raise HTTPException(status_code=403, detail="Usuário inativo")

    return {"mensagem": "Login realizado com sucesso", "usuario_id": usuario.id, "nome": usuario.nome}