# Disgaea 2 PC in italiano su macOS

Port non ufficiale per macOS della traduzione italiana di **Disgaea 2 PC** realizzata dal team di **traduzionegiochi.it**.

[Scarica la traduzione originale da traduzionegiochi.it](https://traduzionegiochi.it/traduzioni/disgaea-2-pc)

[Disgaea 2 PC su Steam](https://store.steampowered.com/app/495280/Disgaea_2_PC/?l=italian) ha una versione nativa ufficiale per Mac, giocabile senza CrossOver. Tra le lingue disponibili manca però l’italiano. Grazie al team di traduzionegiochi.it per aver tradotto il gioco e messo gratuitamente a disposizione la patch per Windows.

Ho creato **Disgaea 2 Italiano.app** con l’aiuto di GPT-6.3 in Codex per applicare la stessa traduzione alla versione Mac. L’app legge soltanto i testi e le modifiche alle immagini contenuti nel file `.exe`, senza eseguire il programma Windows. Il gioco e la traduzione vanno scaricati separatamente.

## Requisiti

- Mac con chip Apple Silicon e macOS 27.3 o successivo. Il gioco è compilato per Mac Intel e richiede Rosetta su Apple Silicon.
- Command Line Tools di Apple con `/usr/bin/python3`. Se mancano, apri Terminale ed esegui `xcode-select --install`.
- Circa 1 GB libero e una copia originale di Disgaea 2 PC nella libreria Steam predefinita, in `~/Library/Application Support/Steam/steamapps/common/Disgaea 2 PC/`.
- Traduzione italiana **v1.0** per Windows. L’app accetta solo la versione verificata della patch e dell’archivio del gioco.

## Installazione

1. Chiudi il gioco. Scarica la patch dal link in alto ed estrai lo ZIP nella cartella **Download**. Mantieni invariati i nomi della cartella e del file. Il percorso previsto è `~/Downloads/Disgaea 2 PC - Traduzione italiana/Disgaea 2 PC - Traduzione italiana v1.0.exe`.
2. Scarica il repository completo e apri **Disgaea 2 Italiano.app**. L’app ha una firma locale ad hoc e non è autenticata da Apple. macOS potrebbe bloccarne l’apertura.
3. Scegli **Verify only** per verificare la compatibilità senza modificare il gioco. Al termine, riapri l’app e seleziona **Install Italian**.
4. Attendi la conferma e avvia il gioco da Steam. Seleziona l’inglese per giocare in italiano.

## Ripristino dell’inglese

Chiudi il gioco, riapri l’app e scegli **Restore English**. L’app verifica e ripristina la copia originale salvata accanto a `SUB_DATA.DAT` con il nome `SUB_DATA.DAT.original-mac`. Conserva questo file finché usi la traduzione.

## Verifiche e limiti

Su **macOS 27.3 Golden Gate** ho verificato l’installazione e il ripristino su una copia dell’archivio. L’impronta SHA-256 del file tradotto coincide con quella indicata dagli autori della patch. Dopo il ripristino, il file è identico all’originale. La resa dei testi durante il gioco resta da verificare.

L’app modifica solo `SUB_DATA.DAT`. Lascia invariati i salvataggi, il filmato introduttivo e l’eseguibile Mac. La correzione per la spaziatura delle lettere accentate è specifica per Windows, quindi su Mac alcune righe potrebbero andare a capo in punti diversi.
