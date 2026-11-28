from fastapi import FastAPI
from typing import Literal
from pydantic import BaseModel, Field

app = FastAPI()

@app.get("/")
def status():
    return {"stato": "gateway attivo"}

@app.get("/messaggi/{messaggio_id}")
def risposta(messaggio_id: int):
    return {"id": (messaggio_id)}

class Messaggio(BaseModel):
    nome: str = Field(min_length=1, max_length=50)
    cognome: str = Field(min_length=1, max_length=50)
    codice_fiscale: str = Field(min_length=16, max_length=16)
    email: str
    oggetto: str = Field(min_length=1, max_length=200)
    testo: str = Field(min_length=1, max_length=5000)
    origine_rete: Literal["residenziale_it", "cloud_estero", "tor"]

@app.post("/invia")
def analisi(messaggio: Messaggio):
    return {"stato": "ricevuto", "mittente": f"{messaggio.nome} {messaggio.cognome}", "origine": messaggio.origine_rete}