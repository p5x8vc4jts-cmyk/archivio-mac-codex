# Archivio Mac · Codex

Dashboard locale in italiano per cercare file, confrontare l’uso del disco e inviare una richiesta a Codex accanto a ogni elemento. Il catalogo comprende le applicazioni e i modelli di Hugging Face, Ollama e Whisper.

## Primo avvio

Su macOS con Python 3.9 o successivo, dalla cartella del progetto esegui

```sh
python3 aggiorna.py
open "$HOME/Library/Application Support/ArchivioMacCodex/Dashboard.html"
```

La scansione usa la libreria standard di Python. Può richiedere l’accesso alle cartelle personali. Controlla il numero degli errori di accesso nella pagina. Per aggiornare i dati esegui di nuovo il comando e ricarica la pagina.

Il primo rapporto stima gli arrivi dalla data di creazione. Le scansioni successive confrontano identificativi locali e percorsi. Le dimensioni logiche dei file possono differire dallo spazio recuperabile. I modelli condivisi sono conteggiati separatamente. La scansione non sposta né cancella file.

## Chat facoltativa

Serve una sessione locale di Codex CLI autenticata che supporti `codex exec resume`. In un terminale dedicato, con la shell zsh, inserisci l’ID di una tua conversazione quando richiesto.

```sh
read -r 'ARCHIVIO_THREAD_ID?ID della conversazione locale: '
export ARCHIVIO_THREAD_ID
python3 collegamento.py
```

Lascia il terminale aperto. Il servizio ascolta solo su 127.0.0.1, porta 48938. Arrestalo con Ctrl+C. Se il browser lo richiede, consenti l’accesso locale alla dashboard. Per cambiare porta modifica PORT in configura.py, rigenera la pagina e riavvia il servizio.

Premendo **Invia** trasmetti a Codex il messaggio, il percorso assoluto, il tipo, la dimensione e la data di modifica dell’elemento. La modalità predefinita è di sola lettura. La modalità facoltativa `ARCHIVIO_SANDBOX=workspace-write` è limitata allo spazio di lavoro di Codex e non garantisce accesso alle altre cartelle. Per intervenire su un elemento usa una sessione con permessi appropriati. Il supporto per AppCleaner richiede l’app separata e una sessione con accesso alla GUI.

L’integrazione con la CLI è sperimentale. Una conversazione occupata o una versione incompatibile può lasciare la richiesta in **Da verificare**. Controlla la conversazione e la coda prima di ripetere operazioni. Le [routine facoltative](ROUTINE.md) si configurano a parte.

## Privacy

La cartella privata `~/Library/Application Support/ArchivioMacCodex` contiene inventari, resoconti, coda e chiave generata al primo avvio. **Non condividere Dashboard.html**. Contiene i percorsi e la chiave del servizio. Non pubblicarla su GitHub Pages. Il browser può conservare le ultime richieste in memoria locale. Per revocare la chiave, ferma il servizio, rimuovi il solo file `chiave` dalla cartella privata, rigenera la pagina e riavvia il servizio.

Il repository include solo sorgenti e istruzioni. Il file .gitignore accetta un elenco esplicito di file. Controlla sempre le modifiche prima di pubblicarle.
