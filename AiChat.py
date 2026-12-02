import os  #libreria che consente l'accesso al sistema operativo
import json
import requests

key = os.environ.get("ANTHROPIC_API_KEY") #cerca la chiave nel terminale e la salva in key
if key is None:
    print("chiave mancante")
    exit()

url = "https://api.anthropic.com/v1/messages"
headers = {
    "x-api-key": key,
    "anthropic-version": "2023-06-01", #comunica ad anthropics quale versione delle API sto usando 
    "content-type": "application/json", #comunica al server che il contenuto che gli sto inviando è scritto in JSON
}

def chiedi_ai(domanda):
    messaggi= []
    for elemento in cronologia[-10:]:   #recupera le ultime 10 conversazioni, oppure gli utlimi disponibili se non si arriva a 10 grazie a :
        messaggi.append({
            "role": "user",
            "content": elemento["domanda"]
        })
        messaggi.append({
            "role": "assistant",
            "content": elemento["risposta"]
        })
    messaggi.append({
        "role": "user",
        "content": domanda
    })
    corpo = {           #contiene le istruzioni e la domanda da elaborare
        "model": "claude-sonnet-5",
        "max_tokens": 500,
        "messages": messaggi
    }
    req = requests.post(url, json=corpo, headers=headers, timeout= 30) #spedisce tutto ad anthropic

    if not req.ok:
        print("errore API: ", req.status_code)
        print("dettagli: ", req.text)
        req.raise_for_status()

    risposta = req.json()
    #print("risposta completa: ")
    #print(json.dumps(risposta, indent=4, ensure_ascii=False))

    for blocco in risposta.get("content", []): #recupera la lista degli elementi contanuti nella risposta di anthropic, cerca la chiave content
        if blocco.get("type") == "text": #permette di stampare solo il blocco di testo della risposta
            return blocco["text"]
    print("non è stato trovato blocco di testo.")
    return None

if os.path.exists("cronologia.json"):       #controlla se il file cronologia.json esiste
    with open("cronologia.json", "r", encoding="utf-8") as f: #apre il file in modalita lettura, "encoding="utf-8""" gestisce i caratteri speciali, il tutto assegna il file al nome f
        cronologia = json.load(f) #trasforma il contenuto del file in oggetto python
else: 
    cronologia = []  #se python vede che il file non esiste, esegue questo blocco che crea una lista vuota e permette al programma di iniziare a registrare le conversazioni


while True:
    domanda = input("TU: ")
    if domanda.strip().lower() == "stop":
        print("alla prossima!")
        break

    try:
        testo = chiedi_ai(domanda)

        print(" ")
        print("-----")
        print(testo)

        cronologia.append({"domanda": domanda, "risposta": testo})

    except requests.exceptions.RequestException as e:
        print("errore: ", e)

    with open("cronologia.json", "w", encoding="utf-8") as f:
        json.dump(cronologia, f, indent= 4, ensure_ascii= False)