# Disgaea 2 PC in italiano su macOS

La versione nativa ufficiale per Mac funziona senza CrossOver, ma manca l’italiano. Grazie al team di [traduzionegiochi.it](https://traduzionegiochi.it/traduzioni/disgaea-2-pc) per la traduzione italiana di **Disgaea 2 PC**.

Ho creato **Disgaea 2 Italiano.app** con l’aiuto di GPT-6.3 in Codex per applicare la stessa traduzione alla versione Mac. L’app legge i dati della patch v1.0 inclusa senza eseguire il programma Windows.

## Come si usa

Servono un Mac Apple Silicon, il gioco nella libreria Steam predefinita, circa 1 GB libero e i Command Line Tools di Apple (`xcode-select --install`).

1. Chiudi il gioco ed estrai lo ZIP del repository. Lascia il file `.exe` accanto all’app.
2. Apri **Disgaea 2 Italiano.app** e scegli **Install Italian**. Se richiesto, seleziona il file `.exe`. Per controllare la compatibilità senza modificare il gioco, scegli **Verify only**.
3. Avvia il gioco in inglese per giocare in italiano.

Per ripristinare l’inglese, chiudi il gioco, riapri l’app e scegli **Restore English**.

Installazione e ripristino testati su **macOS 27.3 Golden Gate** su una copia dei dati. La resa in gioco resta da verificare.
