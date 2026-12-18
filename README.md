# Disgaea 2 PC in italiano su macOS

Disgaea 2 PC è l’ultimo titolo della serie ad aver ricevuto un port ufficiale per Mac. Il gioco gira nativamente su macOS senza bisogno di CrossOver, ma tra le lingue disponibili manca l’italiano. Il team di [traduzionegiochi.it](https://traduzionegiochi.it/traduzioni/disgaea-2-pc) ha tradotto il gioco e ha messo gratuitamente a disposizione di tutti la patch in formato `.exe` per Windows.

Ho creato **Disgaea 2 Italiano.app** per chi vuole applicare la stessa traduzione alla versione Mac di Disgaea 2 PC. L’app legge i dati della patch v1.0 inclusa senza eseguire il programma Windows.

## Come si usa

Servono un Mac Apple Silicon, il gioco nella libreria Steam predefinita, circa 1 GB libero e i Command Line Tools di Apple (`xcode-select --install`).

1. Chiudi il gioco ed estrai lo ZIP del repository. Lascia il file `.exe` accanto all’app.
2. Apri **Disgaea 2 Italiano.app** e scegli **Install Italian**. Se richiesto, seleziona il file `.exe`. Per controllare la compatibilità senza modificare il gioco, scegli **Verify only**.
3. Avvia il gioco in inglese per giocare in italiano.

Per ripristinare l’inglese, chiudi il gioco, riapri l’app e scegli **Restore English**.

Installazione e ripristino testati su **macOS 27.3 Golden Gate** su una copia dei dati. La resa in gioco resta da verificare.
