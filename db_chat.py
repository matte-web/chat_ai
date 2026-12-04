import sqlite3

conn= sqlite3.connect("chat.db")    #crea il file chat.db se non esiste
cur = conn.cursor()                 # il curosre esegue i comandi SQL

cur.execute("""
CREATE TABLE IF NOT EXISTS messaggi (
    id INTEGER PRIMARY KEY AUTOINCREMENT,  --PK: numero automatico
    ruolo TEXT,                            --"user " o "assistant"
    testo TEXT 
)
""")
conn.commit()
def salva(ruolo, testo):
    cur.execute("INSERT INTO messaggi (ruolo, testo) VALUES (?, ?)", (ruolo, testo))
    conn.commit()       #senza commit i dati non vengono salvati nel database

salva("user", "Ciao, come stai?")
salva("assistant", "Ciao Matteo, bene grazie! E tu?")
cur.execute("SELECT ruolo, testo FROM messaggi ORDER BY id ")  #recupera tutti i messaggi dal database, ordinati per id
for ruolo, testo in cur.fetchall():  #fetchall recupera tutti i risultati della query
    print(f"{ruolo}: {testo}")