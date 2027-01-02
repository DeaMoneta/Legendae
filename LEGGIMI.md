# DeaMoneta Legendae 1.1

[Tastiera e ricerca dei simboli su DeaMoneta](https://www.deamoneta.com/legendae) · [Come citare Legendae](CITATION.cff)

## Impaginazione

Installa i sei file della cartella `font`. Se hai già installato la versione 1.0, aggiungi solo i tre file `-Bold.ttf`. I Regular restano identici. In Word usa il comando Grassetto e in InDesign scegli lo stile Bold della stessa famiglia. Verifica gli a capo dopo aver cambiato peso.

Nella tastiera **Grassetto** cambia la legenda, la griglia e il dettaglio del segno. «Copia legenda» trasferisce testo semplice. Il file JSON conserva la trascrizione e gli identificativi. Scegli il peso nel documento di destinazione. Sul web usa `font-weight: 700` con il foglio di stile aggiornato. A pagina 50 del catalogo trovi il confronto tra i pesi.

| Famiglia | Uso |
| --- | --- |
| DeaMoneta Legendae | Legende, testo editoriale, cifre e simboli |
| DeaMoneta Legendae Crawford | Legende dal tratto più sottile e senza grazie, ispirate alle trascrizioni di Crawford |
| DeaMoneta Legendae Symbols | Segni isolati in un testo composto con un altro carattere |

Apri Tastiera.html, scegli il repertorio e seleziona il punto di inserimento. Premi un segno e poi «Copia legenda». Nel documento di destinazione applica Legendae o Legendae Crawford. Per kharoṣṭhī e fenicio imposta la direzione da destra a sinistra. Per brāhmī usa la composizione complessa da sinistra a destra.

Per i nessi attiva le legature standard OpenType. Digita U+0361 tra le lettere o copia una sequenza da nessi.txt. Per esempio M͡A si unisce e MA rimane separato. La P latina è aperta. Il set stilistico ss01 la chiude quando è isolata. La rho greca è distinta.

## Trovare i segni

La tastiera si apre su Roman Republic. Cerca il nesso AB oppure il riferimento RRC 244/1. Per i monogrammi scegli Hellenistic. I documenti con ID esterni a questa edizione richiedono la tastiera originale.

- In Hellenistic → Alexander · Price cerca 119 per il monogramma, oppure scrivi 446 nel campo del tipo. I due numeri hanno funzioni diverse.
- In Hellenistic → Baktria · BIGR cerca Bopearachchi oppure una lettura. I codici privati riproducono le forme di catalogo. Per trascrivere parole impiega i caratteri Unicode.
- Nel catalogo PDF le prime tre pagine mostrano i campioni e le legature. Seguono i segni e i caratteri Unicode. Le forme di combinazione sono mostrate con un cerchio tratteggiato.

## Conservazione

«Salva con ID» produce un file JSON in formato legendae/1 che conserva il testo Unicode e sostituisce i segni privati con identificativi stabili. «Apri JSON» ricostruisce la legenda. Il documento conserva il contenuto, non l’impaginazione. Esempio

    {"format":"legendae/1","parts":["ΑΛΕΞΑΝΔΡΟΥ ",{"id":"pella:monogram.price.119"}]}

Il testo copiato contiene i caratteri privati. Se il font manca, altri caratteri possono visualizzarli in modo errato. Conserva il JSON insieme al lavoro e incorpora i font nel PDF.

## Web

Servi la cartella web mantenendo i percorsi relativi. Carica legendae.css e applica la classe legenda. Aggiungi crawford oppure simboli per selezionare la variante. Per gli alfabeti orientali usa dir="auto" o dir="rtl" come appropriato. Non forzare spaziatura fra lettere o trasformazioni maiuscole sulle sequenze legate.

## Repertorio e limiti


Restano senza disegno Price 66 (tipo 546, SVG vuoto) e Bopearachchi 174v (SVG non disponibile). La variante 174var è distinta. I 21 simboli figurati ALTAR sono una selezione. I nessi RRC sono interpretazioni grafiche delle sequenze codificate. La copertura tecnica non certifica la lettura numismatica di ogni esemplare.

Le licenze dei font di base e i crediti sono nella cartella licenze e in web/CREDITI.txt.
