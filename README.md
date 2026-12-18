# Disgaea 2 PC in italiano su macOS

Disgaea 2 PC è l’unico titolo della serie con un port ufficiale per macOS. Il gioco gira nativamente su Mac senza bisogno di CrossOver, ma tra le lingue disponibili manca l’italiano. Il team di [traduzionegiochi.it](https://traduzionegiochi.it/traduzioni/disgaea-2-pc) ha colmato questa lacuna traducendo il gioco e pubblicando gratuitamente la traduzione sotto forma di patch `.exe` da avviare su Windows.

Per chi, come me, ha installato Disgaea 2 PC sul proprio Mac, ho creato **Disgaea 2 Italiano.app** per applicare la traduzione direttamente da macOS. L’app legge i dati della patch v1.0 inclusa senza eseguire il programma Windows.

## Come si usa

Servono un Mac con chip Apple Silicon, Disgaea 2 PC nella libreria Steam predefinita e circa 1 GB libero. Se ti mancano i Command Line Tools di Apple, esegui `xcode-select --install` nel Terminale.

1. Scarica [`disgaea-2-italiano-macos.zip`](disgaea-2-italiano-macos.zip): contiene **Disgaea 2 Italiano.app** e il file `.exe` della patch v1.0.
2. Chiudi il gioco ed estrai lo ZIP. Lascia il file `.exe` nella stessa cartella dell’app.
3. Apri **Disgaea 2 Italiano.app** e scegli **Installa italiano**. Se l’app non trova il file `.exe`, selezionalo con **Scegli…**.
4. Avvia il gioco da Steam e lascia **English** come lingua. La traduzione sostituisce i testi inglesi.

Per tornare all’inglese, chiudi il gioco, riapri l’app e scegli **Ripristina inglese**.

Installazione e ripristino testati su una copia dei dati in **macOS 27.3 Golden Gate**. La resa in gioco resta da verificare.
