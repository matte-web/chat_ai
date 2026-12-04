import os
import sqlite3
# import json  # Serviva nella versione precedente che usava cronologia.json.

import requests

DB_PATH = "chat.db"


def inizializza_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS messaggi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ruolo TEXT NOT NULL,
                testo TEXT NOT NULL
            )
        """)


def salva_messaggio(ruolo, testo):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "INSERT INTO messaggi (ruolo, testo) VALUES (?, ?)",
            (ruolo, testo)
        )


def leggi_ultimi_messaggi(limite=20):
    with sqlite3.connect(DB_PATH) as conn:
        righe = conn.execute(
            "SELECT ruolo, testo FROM messaggi ORDER BY id DESC LIMIT ?",
            (limite,)
        ).fetchall()
    # La query restituisce i più recenti per primi; l'API vuole l'ordine cronologico.
    return list(reversed(righe))


# VERSIONE PRECEDENTE: cronologia salvata nel file cronologia.json.
# È commentata: il programma attivo continua a usare chat.db.
#
# if os.path.exists("cronologia.json"):
#     with open("cronologia.json", "r", encoding="utf-8") as file:
#         cronologia = json.load(file)
# else:
#     cronologia = []
#
# Dentro chiedi_ai(domanda), prima di inviare la richiesta all'API,
# si costruivano i messaggi usando gli ultimi 10 scambi:
#
# messaggi = []
# for elemento in cronologia[-10:]:
#     messaggi.append({"role": "user", "content": elemento["domanda"]})
#     messaggi.append({"role": "assistant", "content": elemento["risposta"]})
# messaggi.append({"role": "user", "content": domanda})
#
# Dopo aver ricevuto la risposta dall'API, si aggiungeva lo scambio
# alla lista e si riscriveva il file:
#
# cronologia.append({"domanda": domanda, "risposta": testo})
# with open("cronologia.json", "w", encoding="utf-8") as file:
#     json.dump(cronologia, file, indent=4, ensure_ascii=False)


key = os.environ.get("ANTHROPIC_API_KEY")
if key is None:
    print("chiave mancante")
    raise SystemExit

url = "https://api.anthropic.com/v1/messages"
headers = {
    "x-api-key": key,
    "anthropic-version": "2023-06-01",
    "content-type": "application/json",
}


def chiedi_ai(domanda):
    messaggi = [
        {"role": ruolo, "content": testo}
        for ruolo, testo in leggi_ultimi_messaggi()
    ]
    messaggi.append({"role": "user", "content": domanda})

    corpo = {
        "model": "claude-sonnet-5",
        "max_tokens": 700,
        "messages": messaggi,
    }
    req = requests.post(url, json=corpo, headers=headers, timeout=30)

    if not req.ok:
        print("errore API:", req.status_code)
        print("dettagli:", req.text)
        req.raise_for_status()

    risposta = req.json()
    for blocco in risposta.get("content", []):
        if blocco.get("type") == "text":
            return blocco["text"]

    print("non è stato trovato un blocco di testo.")
    return None


inizializza_db()

while True:
    domanda = input("TU: ")
    if domanda.strip().lower() == "stop":
        print("alla prossima!")
        break

    try:
        testo = chiedi_ai(domanda)
        if testo is not None:
            print("\n-----")
            print(testo)
            salva_messaggio("user", domanda)
            salva_messaggio("assistant", testo)
    except requests.exceptions.RequestException as e:
        print("errore:", e)
