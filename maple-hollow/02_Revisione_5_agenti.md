# Revisione della prima consegna — 5 revisori

| Revisore | Ruolo | Voti |
|---|---|---|
| **Prof. Edith Calloway** | Correttezza logica | Caso 3: 9 · Caso 18: 6 · Caso 34: 6 · Piano del finale: 5 |
| **Linda Kowalski** | Lettrice target | Divertimento 6 / 9 / 9 · Chiarezza 9 / 7 / 8 — ha risolto 3 casi su 3 (in 8, 20–25 e 40 minuti) |
| **Bea Thornfield** | Editor di cozy mystery | Voce 7 · Personaggi 6 · Umorismo 7 · Arco narrativo e finale 6 |
| **Marcus Reyes** | Mercato KDP | Adattamento al mercato 7 (interno 8–9; il resto dipende da copertina, sottotitolo e anteprima) |
| **Gordie Plumb** | Usabilità e stampa | Usabilità 6 · Qualità di stampa 6 |

**In sintesi:** le soluzioni sono giuste e uniche, e i casi divertono: Linda li presterebbe al suo club di lettura. Restano però alcuni appigli logici, un finale troppo facile da indovinare e problemi tecnici di stampa da correggere prima di scrivere gli altri 47 casi.

---

## A. Bloccanti (da correggere subito)

| # | Problema | Chi lo segnala | Correzione |
|---|---|---|---|
| A1 | **Font Type 3 nel PDF.** Chromium converte i font variabili (`[wght]`), con rischio di rifiuto o di stampa impastata su KDP. | Gordie | Usare i file statici Regular/Bold/Italic e ricontrollare con `pdffonts`: devono risultare TrueType/CID. |
| A2 | **Caso 18, E2.** Lo scarto di 10 minuti dell'orologio lo riferisce Prudence, che è una sospettata, e la regola 4 dice che i sospettati possono mentire. | Calloway, Linda | Aggiungere una nota di Benny: "checked Mrs. Penn's watch against mine — exactly 10 min fast". |
| A3 | **Caso 18, prove e foglio di lavoro su fronte e retro dello stesso foglio.** Il lettore deve continuare a girare pagina. | Linda, Gordie | Fissare una regola: i casi di 3 pagine iniziano su pagina dispari e i casi di 2 pagine su pagina pari. Aggiungere a `build.py` un controllo che faccia fallire la build se un foglio di lavoro non sta di fronte ai suoi indizi. |
| A4 | **Etichette delle figure da 4,4 a 6,5 pt, illeggibili in stampa.** | Gordie | Nessuna etichetta sotto i 7,5 pt stampati; pianta di Harvest Hall a tutta larghezza. |
| A5 | **Simbolo → a p. 14 in un font di ripiego.** | Gordie | Sostituirlo con un trattino oppure con un'icona SVG. |

## B. Logica (Calloway)

1. **Caso 18, E1.** Mrs. Penn guarda l'orologio *dopo* il silenzio. → Scrivere "looked at my watch that very second" e allargare all'indietro il test dello script.
2. **Caso 34, F5 e mappa.** Esiste un sentiero per motoslitte che non passa dalla strada. → Scrivere "No one else reached the sugarhouse, by road or by trail", oppure aggiungere che le tracce sulla neve lo confermano.
3. **Caso 34, F1.** Che il ritardo dell'orologio sia costante lo dice Lorraine, che è sospettata; e un orologio elettrico avrebbe potuto sfasarsi con lo sbalzo di corrente delle 9:00. → Aggiungere una nota di Benny: "Wind-up pendulum clock, no plug; Thursday's ledger shows it 15 min slow too."
4. **Finale.**
   - Mabel ha un alibi solo il 30 ottobre: serve fissare quando è avvenuto lo scambio della latta (diario: "morning cup as usual, felt grand").
   - Il giardino con la digitale non esclude chi poteva prenderla da un altro giardino. → Rendere primaria la catena di prove visita + registro + latta #212.
   - Nel caso 45 il registro può far pensare che un cliente abbia *comprato* la latta → "acquired for stock — not for sale".
5. **Correzioni minori.**
   - Caso 18, E8: "at five to nine", così coincide con la fine della telefonata alle 8:55.
   - Caso 18: aggiungere Tobias e Hal tra i non sospettati.
   - Soluzione 18, Pike: "they could see her the whole time" (la richiesta suonata a comando non dimostra che fosse lei).
   - Caso 34, F2: "the time he began each draw".
   - Script del caso 34: allineare la numerazione dei fatti F alla pagina.
   - Caso 3: aggiungere "only the finalists wore aprons".

## C. Narrativa e intrattenimento (Bea, Linda)

1. **Cornelius si indovina troppo presto.** Pesano tre cose:
   - "cup of tea" e "knows the value of everything" nel Who's Who;
   - nel caso 18, un "gentleman to appraise her furniture" in un paese con un solo antiquario;
   - è l'unico personaggio senza un difetto comico.

   → Dargli un difetto comico; scagionarlo in modo leale nel caso 30; rendere vaga la frase del caso 18; preparare tre false piste vere (Ashby ha firmato il certificato, Mabel ha la digitale, Lorraine vuole il mulino). Il caso 45 deve diventare una svolta, non la sua ovvia vittima.
2. **Metodi ripetitivi.** I veleni in cibi e bevande compaiono in 11 casi, i brindisi in 2, i blackout in 3; i casi 1 e 3 sono entrambi "chi ha versato la tazza". → Più cadute, trappole e oggetti; titoli diversi per i casi 5 e 15 ("Overdue" e "Overdue Notice").
3. **Il finale ha bisogno di una scena**, non di un elenco di prove. Idee:
   - il caso si svolge nell'anniversario e Cornelius ti offre un tè;
   - l'ultimo cruciverba di Winnie nasconde il nome dell'assassino;
   - il gatto Ledger rovescia la latta #212.
4. **Personaggi.**
   - Spiegare il talento del lettore con "vent'anni di estati a fare i cruciverba di Winnie".
   - Dare a Ledger un cameo in ogni caso.
   - Inserire un filo sentimentale lento tra Hazel e Gus.
   - Aggiungere un antagonista: un detective della polizia di stato.
   - Gestire con ironia i 43 morti in un paese di 2.317 abitanti.
5. **Sensibilità per il pubblico cozy americano.**
   - Caso 32: niente uovo avvelenato alla caccia dei bambini.
   - Caso 37: lega per adulti invece della Little League.
   - "Kitchen boy" → "dishwasher, 17".
   - "B.C." (le note di Benny Castellanos) si legge "Before Christ" → "Benny's note:".
   - Caso 1: "estate attorney" al posto di "notaio".
6. **Altri punti.**
   - Caso 3: chiarire che il giudice è morto e che il veleno era letale, non un sonnifero.
   - Tempi verbali: antefatto al passato, scena con "you" al presente.
   - Le 10 frasi riscritte da Bea sono nel suo rapporto (vedi la conversazione).
   - Nell'indice, le premesse dei casi 18 e 34 svelano il trucco.

## D. Mercato (Marcus)

**Concorrenti principali:** Murdle (100 casi, $18), *Murder, She Solved* (HarperCollins 2026, 120 puzzle, $19,99, parole chiave quasi identiche alle nostre), Murdoku e Gareth Moore. Il mercato è anche saturo di libri generati con l'IA.

**Punto di forza unico:** nessun concorrente trovato ha un'indagine nascosta che attraversa tutto il libro. → Dirlo nel sottotitolo e nella descrizione: *"49 cases. One year. One hidden murder."*

**Raccomandazioni:**
- **Sottotitolo** con le parole chiave: whodunit, logic grids, timelines, alibis, maps, one hidden killer.
- **Parole chiave:** mai "Murdle" nei metadati o in copertina.
- **Prezzo:** lancio a $14,99, poi $16,99. Costo di stampa ≈ $4,91 a 230 pagine; royalty ≈ $4,08 a $14,99 e ≈ $5,28 a $16,99. Distribuzione estesa disattivata.
- **Formato:** 8.5×11 in bianco e nero confermato.
- **Corpo del testo:** 11–11,5 pt invece dei 10 attuali. Il pubblico è spesso over 50.
- **Aiuti graduati "Ask Mabel"** per chi si blocca: Murdle li ha.
- **Scheda "Winnie's Shoebox"** per annotare gli indizi del finale caso per caso.
- **Tono:** niente "computer check" nelle soluzioni. Basta una frase nell'introduzione: "every case independently verified to have exactly one solution". Lo chiede anche Linda.
- **Anteprima "Look Inside":** benvenuto, mappa, personaggi, regole e il caso 1 completo.
- **Copertina:** illustrata e calda, con una fascia "50 Cases + 1 Hidden Mystery"; niente fondo nero o rosso e niente lente d'ingrandimento.
- **Serie:** progettare subito "Maple Hollow Mysteries, Book 1" e uno speciale natalizio.

## E. Stampa e usabilità (Gordie)

- **Linea del tempo del caso 34:** caselle da 5 minuti larghe solo 0,157 pollici. → Fascia oraria più stretta (7:45–10:15), tacche al minuto, linee più scure.
- **Grigi troppo chiari** (3–8%) per la stampa in bianco e nero. → Bianco puro, oppure almeno il 12–15%; linee di scrittura in #8d8782 da 0,75 pt.
- **Tabella degli alibi:** le linee delle mezz'ore sono invisibili.
- **Special Elite:** l'"1" sembra una "l". → Etichette E/F in Work Sans e niente sillabazione nei testi dattiloscritti.
- **Soluzioni:** il nome del colpevole salta all'occhio a metà pagina. → Mettere il verdetto in fondo, senza grassetto vistoso.
- **Testi sovrapposti:** "back door" su "GROUND FLOOR"; il fiume su "Harvest Hall"; il sentiero su "Vickery Sugarhouse".
- **Pagine iniziali mancanti:** frontespizio, copyright e indice.
- **Conformità KDP:** margini, assenza di bleed, griglia logica e celle da 0,34 pollici sono già a posto.

## F. Dove i revisori non sono d'accordo

- **Corpo del testo più grande (Marcus, Gordie) e casi con più spazio (Gordie).** Il libro supererebbe le 230 pagine, con più costo di stampa. Proposta: 11 pt e un prezzo di $16,99.
- **Indizio della latta nel caso 3:** Linda lo trova troppo evidente, Bea vuole nascondere di più Cornelius. Proposta: lasciare la latta, che è un indizio sul metodo e non sul colpevole, e rendere vaghi gli indizi sull'identità.

## G. Piano proposto

1. **Interventi tecnici:** A1, A4, A5, E e la regola sulle pagine affiancate (A3).
2. **Correzioni logiche:** A2 e tutta la sezione B; poi riesecuzione degli script.
3. **Revisione narrativa:** C1–C5 sull'indice e sul piano del finale, e riscrittura delle frasi dei 3 casi.
4. **Mercato:** nuovo sottotitolo, sezione "Ask Mabel", scheda "Winnie's Shoebox", corpo a 11 pt, pagine iniziali complete.
