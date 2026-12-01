from fastapi import FastAPI
from typing import Literal
from pydantic import BaseModel, Field, field_validator, EmailStr
from codice_fiscale import cf_valido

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
    codice_fiscale: str = Field(max_length=32)
    email: EmailStr
    oggetto: str = Field(min_length=1, max_length=200)
    testo: str = Field(min_length=1, max_length=5000)
    origine_rete: Literal["residenziale_it", "cloud_estero", "tor"]

    @field_validator("codice_fiscale")
    @classmethod
    def controlla_codice_fiscale(cls, valore: str) -> str:
        if not cf_valido(valore):
            raise ValueError("Codice Fiscale non valido.")
        return valore.strip().upper()


@app.post("/invia")
def analisi(messaggio: Messaggio):
    return {"stato": "ricevuto", "mittente": f"{messaggio.nome} {messaggio.cognome}", "origine": messaggio.origine_rete, "email": messaggio.email}