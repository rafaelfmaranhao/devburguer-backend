from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base
from routes import usuarios, produtos, auth

# Cria as tabelas automaticamente ao iniciar (sem migrations)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Minha API",
    description="Backend FastAPI com SQLite para uso com Angular",
    version="1.0.0",
)

# ── CORS ──────────────────────────────────────────────────
# Permite que o Angular (rodando em localhost:4200) acesse a API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # em produção, troque pelo domínio real
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Rotas ─────────────────────────────────────────────────
app.include_router(usuarios.router, prefix="/api")
app.include_router(produtos.router, prefix="/api")
app.include_router(auth.router, prefix="/api")


@app.get("/")
def raiz():
    return {"status": "ok", "docs": "/docs"}
