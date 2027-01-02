<p align="center"><img src="assets/legendae.png" width="450" alt="Legendæ by DeaMoneta"></p>

# Legendae

**A typeface and repertory of ancient numismatic symbols and monograms**  
Lorenzo Moretti · DeaMoneta

Transcribe a coin legend, find a monogram by catalogue number and carry the result from a research database into print or a web page.

**Version 1.1.0** · [Try the keyboard and search the repertory](https://www.deamoneta.com/legendae) · [Download the fonts and guide](https://www.deamoneta.com/fonts/legendae/Legendae-1.1.0.zip)

[Italian guide](LEGGIMI.md) · [Specimen PDF](Catalogo.pdf) · [Character table](Simboli.csv) · [Citation](CITATION.cff)

## Try a legend

Download the repository ZIP, extract it and open [Tastiera.html](Tastiera.html) locally. The keyboard works offline. Open **Roman Republic** to find Latin ligatures by spelling or first RRC example. Select **Hellenistic → Alexander · Price**, search for monogram **119** and insert it alongside ΑΛΕΞΑΝΔΡΟΥ. Use **Copia legenda** to paste into a document and **Salva con ID** to keep an archival JSON copy.

Install the six [TrueType fonts](font/) for desktop publishing. If version 1.0 is already installed, add only the three `-Bold.ttf` files. The Regular files are unchanged. Select Bold in your application or set `font-weight: 700` on the web. See page 50 of the specimen for a comparison.

**Grassetto** toggles the keyboard preview, results and selected sign. Clipboard text and JSON keep the same characters and identifiers. Apply the desired weight in the destination document.

Enable standard ligatures and keep letter spacing at its default.

| Family | Use |
| --- | --- |
| DeaMoneta Legendae | Serif text and coin legends |
| DeaMoneta Legendae Crawford | Light sans-serif transcriptions inspired by Roman Republican Coinage |
| DeaMoneta Legendae Symbols | Individual marks alongside another typeface |

For the web, keep the [web directory](web/) together and load its stylesheet.

```html
<link rel="stylesheet" href="web/legendae.css">
<span class="legenda crawford" style="font-weight:700">M&#x0361;A</span>
<span class="legenda" lang="grc">ΑΛΕΞΑΝΔΡΟΥ</span>
```

## Reading the transcription

**MA** stays separate. Insert U+0361 between the letters to request **M͡A**. The [89 supported sequences](nessi.txt) include 84 Latin and five Greek ligatures. The Latin P has an open bowl. Enable stylistic set ss01 to close an isolated P. Greek Ρ remains a separate character.

Use standard Unicode for ordinary text. The [registry](registro.json) assigns stable identifiers to 1,700 Private Use Area characters. For instance, `pella:monogram.price.2` maps to U+E900. Other fonts may display an unrelated glyph there. Embed the font in PDFs and keep the JSON with the transcription. **Apri JSON** reads both `legendae/1` and earlier `tituli/1` files.

| Repertory | Signs | Lookup |
| --- | ---: | --- |
| Hellenistic · Alexander · [ANS PELLA](https://numismatics.org/pella/symbols) | 1,206 | Price monogram or coin type |
| Hellenistic · Baktria · [ANS BIGR](https://numismatics.org/bigr/symbols) | 473 | Indo-Greek and Bactrian signs |
| Hellenistic · ALTAR | 21 | Selected pictorial signs |

Roman Republic includes 84 Latin ligatures. Hellenistic adds five Greek ligatures. The 89 sequences are separate from the 1,700 registered signs. Import requires all IDs to belong to this edition.

Coverage is selective. Price 66 and Bopearachchi 174v lack usable source drawings. Keep type numbers as strings to preserve distinctions such as 10.1 and 10.10. Check uncertain readings against the coin and its published reference.

## Cite Legendae

Moretti, Lorenzo. *Legendae. An Open Typeface and Repertory of Ancient Numismatic Symbols and Monograms*. Version 1.1.0, DeaMoneta. https://github.com/DeaMoneta/Legendae

Please include the catalogue and sign identifiers used in your publication. Use **Legendae** for searches and citations. **LEGENDÆ** is the wordmark.

[Build and verification](docs/BUILD.md) · [Report a correction](CONTRIBUTING.md) · [Credits and rights](LICENSE.md)
