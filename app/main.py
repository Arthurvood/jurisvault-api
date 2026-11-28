import psycopg
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings

app = FastAPI(title="JurisVault")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://jurisvault.pages.dev"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def inicio():
    return {"mensagem": "API funcionando"}

@app.get("/api/saude")
def saude():
    with psycopg.connect(settings.DATABASE_URL) as conn:
        versao = conn.execute("SELECT version()").fetchone()[0]
    return {"status": "ok", "banco": versao}