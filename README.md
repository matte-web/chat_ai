# chat AI in Python

Programma da terminale che dialoga con l'API di Anthropic.

## Funzionalità:
- Chiamata HTTP con 'requests' (richiede POST, gestione errori con try/except)
- Chiave API letta da variabile d'ambiente, mai scritta nel codice
- Memoria: gli ultimi scambi vengono  rimandati ad ogni richiesta
- Cronologia salvata in un database SQLite

## File:
- 'ora6prog.py': Programma principale
- 'db_chat,py': gestione del database
- 'AIChat.py': prima versione con cronologia salvata in JSON
Progetto di studio sviluppato per imparare API e databse.
