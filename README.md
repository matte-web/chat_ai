# chat AI in Python

Programma da terminale che dialoga con l'API di Anthropic.

- Chiamata HTTP con 'requests' (richiede POST, gestione errori con try/except)
- Chiave API letta da variabile d'ambiente, mai scritta nel codice
- Memoria: gli ultimi 10 scambi vengono rimandati ad ogni richiesta
- Cronologia salvata in JSON

Progetto di studio non pensato per l'utilizzo altrui.