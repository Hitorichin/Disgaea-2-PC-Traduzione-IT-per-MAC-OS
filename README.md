# Disgaea 2 PC in italiano su macOS

Disgaea 2 PC è l’unico titolo della serie con un port ufficiale per macOS. Il gioco gira nativamente su Mac senza bisogno di CrossOver, ma tra le lingue disponibili manca l’italiano. Il team di [traduzionegiochi.it](https://traduzionegiochi.it/traduzioni/disgaea-2-pc) ha colmato questa lacuna traducendo il gioco e pubblicando gratuitamente la traduzione sotto forma di patch `.exe` da avviare su Windows.

Per chi, come me, ha installato Disgaea 2 PC sul proprio Mac, ho creato **Disgaea 2 Italiano.app** per applicare la traduzione direttamente da macOS. L’app legge i dati della patch v1.0 inclusa senza eseguire il programma Windows.

## Prima di iniziare

- Ti servono un Mac con chip Apple Silicon (serie M) e circa 1 GB di spazio libero sul disco del gioco.
- L’app cerca **Disgaea 2 PC** nella cartella predefinita di Steam. Per controllare che il gioco sia lì, apri il Finder, premi **⌘ + Maiusc + G**, incolla il percorso seguente e premi Invio. Nella cartella dovresti trovare `SUB_DATA.DAT`.

  ```text
  ~/Library/Application Support/Steam/steamapps/common/Disgaea 2 PC/
  ```

- L’app usa Python 3, incluso nei **Command Line Tools** di Apple. Se non li hai ancora installati, apri **Terminale**, digita `xcode-select --install`, premi Invio e segui le istruzioni. Se sono già installati, puoi proseguire.

## Installare la traduzione

1. Chiudi il gioco. Su GitHub, scegli **Code → Download ZIP** e fai doppio clic sullo ZIP per estrarlo.
2. Apri la cartella estratta. Lascia **Disgaea 2 Italiano.app** e il file `.exe` nella stessa cartella. Apri solo l’app per Mac.
3. Se vuoi controllare la compatibilità prima di installare, scegli **Verify only**. Questa verifica non modifica il gioco. Se va a buon fine, riapri l’app.
4. Scegli **Install Italian** e attendi la conferma. Se l’app ti chiede di indicare la patch, seleziona il file `.exe` nella cartella estratta.
5. Avvia il gioco da Steam e lascia la lingua impostata su **English**. La patch sostituisce i testi inglesi con quelli italiani, quindi nel menu delle lingue continuerai a vedere **English**.

## Ripristinare l’inglese

Chiudi il gioco, riapri **Disgaea 2 Italiano.app** e scegli **Restore English**. L’app ripristina i dati originali dalla copia di sicurezza `SUB_DATA.DAT.original-mac`. Conserva questo file nella cartella del gioco finché usi la traduzione.

## Test su macOS 27.3 Golden Gate

Ho provato l’installazione e il ripristino su una copia dei dati del gioco. Il file tradotto coincide con quello previsto dagli autori della patch e il ripristino restituisce il file originale byte per byte. Resta da verificare come vengono visualizzati i testi durante il gioco.
