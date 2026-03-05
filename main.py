from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import libsql_client
import os

app = FastAPI()

# Permite que o seu site no GitHub acesse este servidor
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

# Conexão com o Turso (usando variáveis de ambiente por segurança)
url = os.getenv("TURSO_DATABASE_URL")
token = os.getenv("TURSO_AUTH_TOKEN")
client = libsql_client.create_client_sync(url=url, auth_token=token)

@app.get("/")
def home():
    return {"status": "ChequeWeb API Online"}

@app.post("/salvar")
async def salvar_cheque(dados: dict):
    # Comando SQL para inserir no Turso
    query = "INSERT INTO cheques (valor, extenso, nominal, data, cidade) VALUES (?, ?, ?, ?, ?)"
    client.execute(query, [
        dados['valor'], dados['extenso'], 
        dados['nominal'], dados['data'], dados['cidade']
    ])
    return {"mensagem": "Cheque salvo com sucesso!"}

@app.get("/listar")
def listar_cheques():
    result = client.execute("SELECT * FROM cheques ORDER BY criado_em DESC")
    return [dict(row) for row in result.rows]