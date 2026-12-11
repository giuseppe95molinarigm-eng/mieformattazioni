# Murder in Tamsin Falls
### 50 Cozy Murder Mystery Logic Puzzles — *A Tamsin Falls Casebook · Book One* — Documento di progetto

Frase di copertina: **"50 cases. One year. One hidden killer."**

> Convenzione del documento: le note di lavoro sono in italiano; tutto ciò che finirà nel libro (testi di presentazione, schede dei personaggi, titoli, pagine dei casi) è in inglese americano. I tre casi campione impaginati sono in `samples/Tamsin_Falls_Sample_Cases.pdf`; le verifiche di unicità sono in `verification/`.

---

## 0. Scelte di fondo

| Voce | Decisione | Perché |
|---|---|---|
| Canale | Solo librerie fisiche, tramite ShelfPublisher (niente KDP) | ShelfPublisher pubblica con il proprio marchio (Orbita Media), fornisce l'ISBN e inserisce il libro nei cataloghi dei grossisti da cui ordinano le librerie. |
| Formato | 8.5 × 11 in (Letter), paperback, interno in bianco e nero, senza bleed | Tra i formati offerti da ShelfPublisher (A5, 5×8, 5.25×8, 6×9, 6.14×9.21, 8.5×8.5, A4, 8.5×11; l'8×10 non c'è). Massimo 400 pagine nei formati grandi. Griglie e linee del tempo restano grandi e scrivibili. |
| Margini | interno 0.85 in, esterno 0.6 in, alto 0.6 in, basso 0.75 in | Ampi per un volume di ~280 pagine; le griglie non finiscono nella piega. Da verificare con il modello di ShelfPublisher. |
| Pagine stimate | ~280 | 50 casi × 2–4 pagine + soluzioni (~1 pagina ciascuna) + apparati. |
| Struttura narrativa | Un anno a Tamsin Falls, in quattro stagioni + finale | La difficoltà cresce con le stagioni; il lettore vive il paese mese dopo mese. |
| Ruolo del lettore | "You": nipote della defunta Winifred "Winnie" Marsh, arrivato/a in paese per sistemare l'eredità | Seconda persona, genere neutro; dà un motivo per indagare e prepara il finale. |
| Difficoltà | Da 1 a 4 foglie d'acero (finale: 5) | Icona propria del libro, non le solite lenti d'ingrandimento. |
| Soluzioni | In fondo al libro, sezione *Case Files Closed*, una per caso, con il ragionamento passo per passo | Come richiesto; nessuna soluzione è visibile girando pagina. |

**Identità grafica (interno), allineata alla copertina definitiva.** Maiuscole romane spaziate in *Cinzel* (testate, etichette, piè di pagina), titolo e numeri dei casi in *Cinzel Decorative* come "MURDER" in copertina, frasi di lancio e domande in *Playfair Display* corsivo, testo in *Libre Baskerville*, prove e appunti di polizia in *Special Elite* (dattiloscritto), etichette piccole di mappe e griglie in *Work Sans*. Ornamenti ripresi dalla copertina in bianco e nero: rametti di alloro (come attorno a "IN"), pennellata sotto i titoli (la striscia rossa), targhe con angoli rientranti e doppio filetto (come il riquadro "50 Cozy Murder Mystery Logic Puzzles"). Tutti i font sono OFL/Apache, quindi utilizzabili in un libro commerciale (licenze in `layout/fonts/`). Ogni caso ha una testata con numero, stagione, luogo, icona del tipo di deduzione e foglie di difficoltà; le prove sono presentate come "schede" con il bordo tratteggiato, come un fascicolo. Palette per la copertina (da sviluppare): rosso acero `#A63A24`, verde abete `#2F4A3A`, carta crema `#F6EFE2`, inchiostro `#2B2522`, senape `#C9952B`.

**Tipi di deduzione** (ognuno con la sua icona in testata):

| Codice | Tipo | Strumento stampato |
|---|---|---|
| GRID | Griglia logica | Griglia a blocchi (persone × 2–4 categorie) |
| TIMELINE | Ricostruzione cronologica | Striscia oraria a tacche di 5 minuti, una riga per persona |
| ALIBI | Confronto tra alibi | "Alibi Board": persone × fasce orarie da annerire |
| MAP | Posizioni di persone/oggetti | Pianta o mappa con caselle da riempire |
| WITNESS | Testimonianze vere e false | Tabella "se mente X…" con ipotesi da spuntare |
| EVIDENCE | Catena di prove/oggetti | Scheda di collegamento tra reperti |

---

## 1. Welcome to Tamsin Falls *(testo per il libro)*

**Tamsin Falls, pop. 2,317** sits in a fold of the northern hills where the Tamsin River slows down long enough to turn an old mill wheel. The town has one traffic light (which nobody obeys), one diner (which everybody visits), a weekly newspaper that prints the police log on page one, and a sugarhouse that has been boiling sap every March since before the Revolution — or so the Vickery family says.

Visitors come for the fall foliage, the covered bridge and the maple candy. They do not come for the murders. And yet, in the course of a single year, Tamsin Falls will see more trouble than its Town Meeting minutes have recorded in a century.

You arrived in September to settle the estate of your great-aunt, **Winifred "Winnie" Marsh**, who served as town clerk for forty-one years, wrote the Gazette's Sunday crossword, and died last Halloween in her armchair at 14 Bellwether Lane. Heart failure, said the certificate. She was eighty-one. Everyone agreed it was peaceful.

You inherited her house, her cat (a disapproving orange tom named Ledger), and a shoebox of notes labeled, in her neat clerk's hand, *THINGS THAT DON'T ADD UP*.

Within a week, the police chief has asked for your help. Within a year, you may find out what Winnie meant.

### Who's Who in Tamsin Falls *(testo per il libro)*

**Chief Hazel Dunmore** — 61. Twenty years with the state police before she came home to run a three-person department out of the Town Hall basement. Dry as November, does the crossword in ink, and drives a Buick older than her deputy. She doesn't believe in hunches; she believes in timetables. She brings you the cases because, as she puts it, "Winnie trained you without either of you noticing."

**Officer Benny Castellanos** — 26. Hazel's deputy, eager and earnest, the only person in town who sets his watch by the radio time signal every evening. His notebook is the source of most evidence sheets in this book: he writes everything down, photographs everything twice, and is terrified of the Grange's geese.

**Mabel Thistlewood** — 78. Retired head librarian and Winnie's best friend for sixty years. She still keeps the town weather log on the library roof, still runs the Tuesday Book Club, and still knows exactly who has an overdue book and why. Knits through every interrogation and misses nothing.

**Gus Ferraro** — 55. Owner of the Copper Kettle Diner on the Green. Sets his register clock by the radio every morning ("A receipt is a promise"), serves the best pie in the county, and hears every secret in town between the counter and the coffee urn. Has strong opinions about raisins.

**Theodora "Teddy" Pruitt** — 44. Editor, publisher, reporter, photographer and delivery driver of the *Tamsin Falls Gazette*. Keeps every issue since 1891 in the back room. Thrives on scoops, feuds with the mayor, and is never, ever off the record.

**Dr. Nathan Ashby** — 50. Town doctor and county medical examiner. A birdwatcher with a gift for explaining science in one sentence — which is useful, because in this book every scientific fact you need is stated on the page, usually by him.

**Mayor Lorraine Vickery** — 58. Third-generation Vickery, heir to the Vickery Sugarhouse and the Vickery wing of Town Hall. Ambitious, polished, and allergic to bad press. Her ongoing war with Teddy Pruitt is Tamsin Falls's favorite spectator sport.

**Cornelius Fairweather** — 66. Proprietor of Fairweather Antiques & Curiosities and treasurer of the Historical Society. Silver-haired, generous, quick with a story and a cup of tea. Helps the investigation more than once. Knows the value of everything.

*And you* — the newcomer at 14 Bellwether Lane, with a shoebox of Winnie's notes and a talent you didn't know you had.

> **Nota d'autore (non per il libro).** Cornelius Fairweather è l'assassino di Winnie (vedi §3). Nei 49 casi precedenti compare sempre come figura utile e simpatica, mai come colpevole, così il finale sorprende ma resta onesto: ogni indizio contro di lui è stampato nei casi indicati.

### Places *(testo per il libro + nota sui casi che generano)*

| Place | Description (for the book) | Casi che può generare |
|---|---|---|
| **The Town Green & Founders' Gazebo** | The heart of town, ringed by maples; host of the Harvest Fair, the Easter egg hunt and the Fourth of July. | Posizioni di persone in uno spazio aperto, impronte nella neve, eventi pubblici. |
| **Town Hall** | White clapboard, a bell tower, a basement police station and a vault of land records Winnie guarded for forty years. | Atti e firme, riunioni, blackout, cronologie di una seduta. |
| **Tamsin Falls Public Library** | Granite steps, a card catalog nobody dares remove, and Mabel's weather station on the roof. | Prestiti e date (cronologie), registri, griglie di lettori; il diario meteo come orologio "certificato". |
| **The Copper Kettle Diner** | Twelve stools, six booths, one coffee urn and a register whose receipts are as good as a sworn statement. | Scontrini come alibi, sedute al bancone (posizioni), testimoni. |
| **Hollow Pines Inn** | A rambling 1880s inn with creaking stairs, a dining room with a chiming clock, and thin walls. | Alibi incrociati, planimetrie, stanza chiusa. |
| **Harvest Hall** | The old Grange hall: pie contests, square dances, the Christmas pageant, Town Meeting. | Griglie (concorsi, banchetti), eventi affollati. |
| **Vickery Sugarhouse** | Up a single dead-end road in the sugar bush; it steams day and night in March. | Cronologie (il registro di bollitura), tracce sulla neve, visite in sequenza. |
| **The Old Mill & Covered Bridge** | A ruined mill on the Tamsin, the covered bridge, and a land claim nobody has settled since 1789. | Mappe lungo il fiume, posizioni dei pescatori, il movente del finale. |
| **Lake Tamsin** | Ice-fishing shanties in winter, a regatta and boathouse in summer. | Mappe (baracche, barche), orari di partenza e arrivo. |
| **Fairweather Antiques & Curiosities** | Forty clocks, none showing the same time; a ledger for every sale since 1979. | Orologi sfasati, registri di vendita, oggetti scomparsi. |
| **The Gazette Office** | A clattering press and a back room holding every issue since 1891. | Archivio come fonte di prove datate, cronologie di stampa. |
| **Ashby Clinic** | A two-room practice with a waiting room full of gossip. | Veleni spiegati sulla pagina, griglie di pazienti/appuntamenti. |
| **Tamsin Falls Depot** | One platform, two trains each evening to Carver Junction, and a stationmaster who stamps every ticket. | Biglietti timbrati come alibi, orari dei treni. |
| **14 Bellwether Lane (Marsh House)** | Winnie's house — and now yours. Creaky attic, a pantry of tea tins, a cat named Ledger. | Il filo rosso: diario, soffitta, il finale. |

---

## 2. Indice ragionato dei 50 casi

**Legenda.** Difficoltà: 🍁 = ~10 min · 🍁🍁 = ~20 min · 🍁🍁🍁 = ~30–40 min · 🍁🍁🍁🍁 = ~45–60 min · Finale = 🍁×5.
◆ = il caso contiene un indizio per il finale (sempre nella pagina del lettore, mai solo nella soluzione).
⭑ = caso campione già sviluppato in questa consegna.

**Distribuzione dei tipi:** GRID 11 · MAP 11 · TIMELINE 11 · ALIBI 8 · WITNESS 6 · EVIDENCE 2 · Finale 1.
Ogni stagione contiene tutti i tipi principali, e non ci sono mai due casi consecutivi dello stesso tipo.
In 43 casi c'è un omicidio da risolvere; nei 6 casi "satellite" (marcati *sat.*) la domanda riguarda un alibi, un oggetto scomparso o una testimonianza falsa, ma sempre dentro un'indagine per omicidio.

### Part One — Autumn: *The Leaves Fall* (casi 1–12)

| # | Titolo | Premessa | Tipo | Diff. | Finale |
|---|---|---|---|---|---|
| 1 | **Reading of the Will** | Il notaio che deve leggerti il testamento di zia Winnie crolla dopo il caffè: quattro presenti, quattro tazze, chi ha versato la sua? | GRID | 🍁 | |
| 2 | **Last Call at the Copper Kettle** | Un cliente fisso muore nel suo séparé e Gus deve ricordare chi sedeva su quale sgabello del bancone. | MAP | 🍁 | |
| 3 | **A Slice of Spite** ⭑ | Il giudice del concorso di torte muore per il tè, non per la torta: chi indossava il grembiule rosso? | GRID | 🍁 | ◆ |
| 4 | **The Book Club Will Now Come to Order** | Un membro del club di lettura di Mabel viene trovato tra gli scaffali; due dei quattro lettori mentono su quale libro stavano leggendo. | WITNESS | 🍁 | |
| 5 | **Overdue** | Un'edizione rara sparisce dalla teca della biblioteca e il bibliotecario serale viene trovato morto: ricostruisci l'ordine delle ultime sei restituzioni. | TIMELINE | 🍁 | |
| 6 | **Death on the Covered Bridge** | Un pescatore cade dal ponte coperto; quattro pescatori lungo il Tamsin, e solo uno poteva vedere il ponte senza essere visto. | MAP | 🍁 | |
| 7 | **The Doctor Is In** | Un paziente si sente male nella sala d'attesa dell'ambulatorio Ashby; il poster del dottore sulle piante velenose spiega tutto quello che serve. | GRID | 🍁 | ◆ |
| 8 | **Scarecrow Row** | Al concorso degli spaventapasseri, dentro uno di essi c'è un uomo vero: cinque concorrenti, cinque alibi da confrontare. | ALIBI | 🍁 | |
| 9 | **Hayride to Nowhere** | Durante la gita sul carro di fieno di Halloween un passeggero viene colpito al buio: ricostruisci chi sedeva dove. | MAP | 🍁 | |
| 10 | **Stop the Presses** | Il tipografo della Gazette muore mentre la rotativa gira: il numero di copie stampate fissa l'ora esatta. | TIMELINE | 🍁 | |
| 11 | **The Card Catalog** | Un ladro di libri avvelenato in biblioteca; per trovarlo devi abbinare cinque lettori ai numeri di tessera e ai libri presi in prestito. | GRID | 🍁🍁 | ◆ |
| 12 | **Turkey Trot** | Alla corsa del Ringraziamento un corridore viene trovato al punto di ristoro: tempi di passaggio e posizioni mostrano chi ha lasciato il percorso. | TIMELINE | 🍁🍁 | |

### Part Two — Winter: *Snowbound* (casi 13–25)

| # | Titolo | Premessa | Tipo | Diff. | Finale |
|---|---|---|---|---|---|
| 13 | **First Snow** | Un corpo sul Green dopo la prima nevicata: cinque serie di impronte e un solo percorso possibile. | MAP | 🍁🍁 | |
| 14 | **Shanty Town** | Sul lago ghiacciato ci sono sei baracche da pesca e nella numero 4 c'è un morto: chi poteva raggiungerla senza passare davanti alle altre? | MAP | 🍁🍁 | |
| 15 | **Overdue Notice** *(sat.)* | Le date sulla lista dei prestiti scaduti di Mabel fanno crollare l'alibi dell'autista del bibliobus in un caso di omicidio. | TIMELINE | 🍁🍁 | ◆ |
| 16 | **All Is Calm** | Il narratore della recita di Natale muore dietro le quinte: cinque attori, cinque costumi, cinque entrate in scena. | GRID | 🍁🍁 | |
| 17 | **Secret Santa** | Una torta di frutta avvelenata allo scambio di regali dell'ufficio comunale: chi ha regalato cosa a chi? | GRID | 🍁🍁 | |
| 18 | **Room Six, Do Not Disturb** ⭑ | Un temuto critico gastronomico muore nella stanza 6 dello Hollow Pines Inn: cinque nemici, cinque alibi e un orologio fermato ad arte. | ALIBI | 🍁🍁 | ◆ |
| 19 | **The Plow Route** | Il conducente dello spazzaneve trova un'auto nel fosso con un morto dentro: il giro di sgombero dimostra quando è stata spinta fuori strada. | TIMELINE | 🍁🍁 | |
| 20 | **Carolers at the Door** | Il coro natalizio va di casa in casa e un padrone di casa viene trovato morto: chi si è staccato dal gruppo, e quando? | ALIBI | 🍁🍁 | |
| 21 | **Midnight at Town Hall** | A Capodanno le luci si spengono durante il conto alla rovescia; quando si riaccendono, il tesoriere è morto. Chi era dove? | MAP | 🍁🍁 | |
| 22 | **The Attic at Bellwether Lane** | Nella tua soffitta c'è un intruso morto; dei suoi tre complici, uno solo dice la verità. In un cassetto trovi una pagina del diario di Winnie. | WITNESS | 🍁🍁 | ◆ |
| 23 | **Sweeping Accusations** | Al torneo di curling un giocatore crolla dopo il brindisi: quattro squadre, quattro thermos, quattro turni di lancio. | GRID | 🍁🍁 | |
| 24 | **Frozen Assets** | Il direttore della Tamsin Falls Savings viene trovato nel caveau: il registro delle chiavi e cinque alibi raccontano versioni diverse. | ALIBI | 🍁🍁 | |
| 25 | **Six More Weeks** | Alla cerimonia della marmotta il guardiano dell'animale muore; dei quattro testimoni, due mentono e due no. | WITNESS | 🍁🍁 | |

### Part Three — Sugaring Season: *Mud & Maple* (casi 26–37)

| # | Titolo | Premessa | Tipo | Diff. | Finale |
|---|---|---|---|---|---|
| 26 | **The Garden Club Map** | La presidente del Garden Club è avvelenata con una pianta del suo stesso club: la mappa dei giardini mostra chi coltiva cosa. | MAP | 🍁🍁🍁 | ◆ |
| 27 | **Mud Season** | Un'auto impantanata, un uomo morto a un chilometro di distanza e quattro serie di tracce di pneumatici nel fango di aprile. | TIMELINE | 🍁🍁🍁 | |
| 28 | **Point of Order** | Il moderatore dell'assemblea cittadina muore durante il voto per alzata di mano; il conteggio dei voti rivela chi ha lasciato la sala. | GRID | 🍁🍁🍁 | |
| 29 | **The Bus to Carver Junction** | Un passeggero muore sulla gita in pullman della biblioteca: i fogli firme delle gite (anche quelle passate) incastrano chi ha mentito sull'orario di risalita. | ALIBI | 🍁🍁🍁 | ◆ |
| 30 | **Forty Clocks** | Un cliente muore nel negozio di Fairweather, dove non ci sono due orologi che segnano la stessa ora; Cornelius ti aiuta a sincronizzarli. | TIMELINE | 🍁🍁🍁 | |
| 31 | **April Fools** | Una guerra di scherzi tra vicini finisce con un morto; ogni sospettato fa tre affermazioni, e solo il colpevole ne dice due false. | WITNESS | 🍁🍁🍁 | |
| 32 | **The Egg Hunt** | Un uovo di cioccolato avvelenato alla caccia di Pasqua: la mappa del Green e l'ordine di raccolta dicono chi l'ha nascosto. | MAP | 🍁🍁🍁 | |
| 33 | **From the Archives** *(sat.)* | La morte di un ex direttore di giornale rivale porta Teddy a riaprire l'archivio; i ritagli datati smontano un alibi. | EVIDENCE | 🍁🍁🍁 | ◆ |
| 34 | **The Last Boil** ⭑ | Il vecchio Amos Vickery muore nella sua sugarhouse; cinque visitatori quella sera e un registro di bollitura scritto con un orologio che va indietro. | TIMELINE | 🍁🍁🍁 | |
| 35 | **The Seed Swap** | Allo scambio di semi un bulbo velenoso scambiato per una cipolla: cinque giardinieri, cinque buste, cinque etichette. | GRID | 🍁🍁🍁 | |
| 36 | **Rummage Sale** *(sat.)* | Una scatola sparisce al mercatino di beneficenza: dentro c'era la prova di un omicidio. Chi ha potuto prenderla? | ALIBI | 🍁🍁🍁 | |
| 37 | **Opening Day** | L'allenatore della Little League muore in panchina alla prima partita: posizioni in campo, ordine di battuta e una borraccia. | MAP | 🍁🍁🍁 | |

### Part Four — Summer: *Lakeside* (casi 38–49)

| # | Titolo | Premessa | Tipo | Diff. | Finale |
|---|---|---|---|---|---|
| 38 | **Under the Black Light** | Il curatore della Historical Society muore durante l'allestimento; il test con la lampada UV spiegato dal dottor Ashby rivela un falso. | EVIDENCE | 🍁🍁🍁🍁 | ◆ |
| 39 | **Fourth of July** | Il botto finale dei fuochi copre uno sparo? Gli orari dei sette scoppi e le distanze dei testimoni dicono di no. | TIMELINE | 🍁🍁🍁🍁 | |
| 40 | **The Regatta** | Una barca a vela rientra con il timoniere morto: rotte, boe e vento ricostruiscono quale barca l'ha avvicinata. | MAP | 🍁🍁🍁🍁 | |
| 41 | **Dead Letter Office** | L'ufficiale postale muore tra le lettere non recapitabili; cinque testimoni, due bugiardi, e una busta mai spedita firmata "W. Marsh". | WITNESS | 🍁🍁🍁🍁 | ◆ |
| 42 | **The County Fair** | Al concorso del bestiame un giudice muore: griglia 5×5 con allevatori, animali, recinti, premi e orari. | GRID | 🍁🍁🍁🍁 | |
| 43 | **Camp Pinecrest Reunion** | Una rimpatriata di ex campeggiatori, un morto al pontile e sei alibi che si coprono a vicenda in catena. | ALIBI | 🍁🍁🍁🍁 | |
| 44 | **The Strawberry Social** | La regina della festa delle fragole muore; ogni sospettato accusa un altro, e il numero dei bugiardi è l'unico indizio. | WITNESS | 🍁🍁🍁🍁 | |
| 45 | **The Ledger** | Il restauratore che lavora per Fairweather viene trovato morto in laboratorio: le date del registro delle vendite ricostruiscono la sua ultima settimana. | TIMELINE | 🍁🍁🍁🍁 | ◆ |
| 46 | **Heat Wave** | Blackout durante l'ondata di caldo: nella gelateria qualcuno muore al buio, e il ghiaccio sciolto nei bicchieri dice dove sedeva ciascuno. | MAP | 🍁🍁🍁🍁 | |
| 47 | **The Old Mill Claim** *(sat.)* | Un costruttore vuole il terreno del vecchio mulino e muore il giorno dell'asta; il caso ruota intorno all'alibi del suo socio. | ALIBI | 🍁🍁🍁🍁 | ◆ |
| 48 | **Lights Out at the Drive-In** | Durante la doppia proiezione al drive-in un uomo muore in macchina: la durata dei film e gli intervalli fissano tutto. | TIMELINE | 🍁🍁🍁🍁 | |
| 49 | **The Founders' Day Gala** | Al gran galà un'ospite crolla durante il brindisi: griglia 5×5 a più livelli. A fine serata il dottor Ashby annuncia che vuole riaprire il fascicolo di Winnie Marsh. | GRID | 🍁🍁🍁🍁 | |

### Finale

| # | Titolo | Premessa | Tipo | Diff. |
|---|---|---|---|---|
| 50 | **Things That Don't Add Up** | Un anno dopo, il fascicolo di Winifred Marsh viene riaperto. Chi l'ha uccisa, come e perché? Per risolverlo devi tornare ai 13 casi segnati ◆. | Sintesi (EVIDENCE + ALIBI + GRID) | 🍁🍁🍁🍁🍁 |

---

## 3. Il filo del finale: cosa nascondono i casi ◆

**La verità (solo per l'autore).** Il 30 ottobre dell'anno precedente (giovedì) Cornelius Fairweather va a Marsh House per "valutare i mobili". Winnie, cercando nei registri comunali, ha scoperto che la *Carta di fondazione del 1789*, venduta da lui alla Historical Society, è un falso. Sulla clausola di quella carta si regge la sua rivendicazione del terreno del Vecchio Mulino, che un costruttore vuole comprare. Durante la visita Cornelius sostituisce la latta blu di camomilla di Winnie con una identica, comprata il 28 ottobre e riempita di camomilla mescolata a foglie di digitale del suo giardino. Winnie beve il suo tè, la sera vede aloni gialli intorno alle lampade e muore la notte del 31: i sintomi della digitale sembrano un'insufficienza cardiaca.

**Come lo dimostra il lettore** (il caso 50 rimanda esplicitamente a questi casi):

| Caso ◆ | Indizio stampato nella pagina del lettore | A cosa serve nel finale |
|---|---|---|
| 3 *A Slice of Spite* | Mabel: Winnie beveva solo camomilla dalla *sua* latta blu, che portava ovunque; "non ha mai bevuto un sorso del tè di nessun altro". | **Metodo.** Il veleno poteva entrare solo attraverso la latta. |
| 7 *The Doctor Is In* | Il poster del dottor Ashby: la digitale imita l'insufficienza cardiaca e provoca "aloni gialli intorno alle luci". | **Causa della morte**, insieme al caso 22. |
| 11 *The Card Catalog* | La soluzione della griglia assegna la tessera n. 0417 a Cornelius Fairweather. | **Identità** dietro un numero di tessera (serve con il 15). |
| 15 *Overdue Notice* | La lista dei prestiti scaduti mostra che la tessera n. 0417 ha preso in prestito *Poisonous Plants of the Northern Garden* dal 20 ottobre al 3 novembre. | **Premeditazione.** |
| 18 *Room Six* ⭑ | Prudence: il 30 ottobre Winnie disdisse il solito pranzo del giovedì perché "un signore veniva a valutarle i mobili". | **Occasione.** Un visitore il 30 ottobre, che si qualifica come perito. |
| 22 *The Attic* | Il diario di Winnie, 30 ottobre: "Halos — yellow — around every lamp tonight. Call Dr. A. in the morning." E inoltre: "The 1789 paper glows. It shouldn't." | **Sintomo** (con il 7) e **primo accenno al movente** (con il 38). |
| 26 *The Garden Club Map* | La digitale cresce solo in tre giardini: Thistlewood, Vickery, Fairweather. | **Mezzo.** Restringe i sospettati a tre. |
| 29 *The Bus to Carver Junction* | Il foglio firme della gita del 30 ottobre scorso: Mabel è partita alle 7 ed è rientrata alle 22. | **Esclude Mabel.** |
| 33 *From the Archives* | Ritaglio della Gazette: la sindaca Vickery è al convegno statale dei sindaci dal 27 ottobre al 1° novembre. | **Esclude Lorraine.** |
| 38 *Under the Black Light* | Il dottor Ashby: "La carta fatta prima del 1950 non si illumina sotto la luce UV". La Carta del 1789, venduta da Fairweather Antiques, si illumina. | **Movente:** la carta è falsa. |
| 41 *Dead Letter Office* | La lettera mai spedita di Winnie alla Historical Society: "I will speak to the seller myself on Thursday the 30th." | **Movente + data**, collegati. |
| 45 *The Ledger* | Il registro di Fairweather: "Oct. 28 — bought: blue tole tea tin, Victorian, item #212" e "Oct. 30 — appraisal, Marsh, 14 Bellwether Ln." | **La sostituzione della latta** e la conferma della visita. |
| 47 *The Old Mill Claim* | Il terreno del mulino vale 2 milioni di dollari, e la rivendicazione di Fairweather si regge solo sulla clausola della Carta del 1789. | **Movente economico.** |

**Prova nuova, presente solo nel caso 50:** nella dispensa di Marsh House la latta blu ha sul fondo, a penna, il numero d'inventario "#212". Senza il caso 45 il numero non dice niente.

**Unicità del finale (da verificare con uno script nella stesura completa):** tre sospettati hanno accesso alla digitale (26); Mabel (29) e Lorraine (33) hanno un alibi per il 30 ottobre; resta Fairweather. Il risultato è confermato in modo indipendente da tessera e libro (11 + 15), visita (18 + 45), latta n. 212 (45 + 50) e movente (22 + 38 + 41 + 47). Chi non ha seguito i casi trova comunque nel finale i rimandi esatti ("see Case 26"), quindi il collegamento resta verificabile sulla pagina.

---

## 4. Casi campione (vedi PDF)

| Caso | Tipo | Difficoltà | Pagine lettore | Verifica |
|---|---|---|---|---|
| 3 — A Slice of Spite | GRID | 🍁 | 2 | `verification/case03_pie_contest.py`: enumera 13.824 configurazioni → 1 soluzione; ognuno degli 8 indizi è necessario. |
| 18 — Room Six, Do Not Disturb | ALIBI | 🍁🍁 | 3 | `verification/case18_hollow_pines.py`: all'ora vera (8:40) resta un solo sospettato; all'ora "ingenua" (8:50) ne restano 3, all'ora inscenata (9:15) 4 e il colpevole sembra innocente. |
| 34 — The Last Boil | TIMELINE | 🍁🍁🍁 | 3 | `verification/case34_sugarhouse.py`: controlla ogni minuto e ogni durata → 1 solo ordine dei visitatori su 120, 1 solo sospettato. Con la lettura ingenua del registro i sospettati diventano 2. |

Dettagli delle verifiche in `verification/README.md`.
