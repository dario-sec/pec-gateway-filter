# PEC Gateway Filter

🚧 **In sviluppo**: progetto didattico di sicurezza informatica.

Simulazione di un mail gateway che filtra le PEC in ingresso verso una segreteria scolastica,
assegnando un punteggio di rischio (0-100) su tre livelli: rete, identità del mittente, contenuto.

> Tutte le prove avvengono in locale su dati fittizi. Nessun collegamento a caselle PEC reali.

## Stato
- [x] Server FastAPI di base
- [x] Validazione dei dati in ingresso (Pydantic)
- [ ] Verifica del Codice Fiscale con carattere di controllo
- [ ] Controlli di rete (Tor / VPN / ASN)
- [ ] Analisi del testo e punteggio di rischio
- [ ] Database e impronta SHA-256
- [ ] Modulo mittente e console segreteria

## Avvio
​```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
​```