# Verifiche di unicità

Ogni script si esegue con `python3 <file>.py` (nessuna dipendenza esterna). L'output salvato è nel file `*_output.txt` accanto.

## Caso 3 — *A Slice of Spite* (GRID, 🍁)
`case03_pie_contest.py` enumera tutte le 4! × 4! × 4! = **13.824** assegnazioni di torta, tavolo e grembiule ai quattro concorrenti.
- Con gli 8 indizi: **1 sola soluzione** (Harriet Boone, tavolo 1, maple pecan, grembiule rosso).
- Togliendo un indizio qualsiasi le soluzioni diventano da 2 a 14: **ogni indizio è necessario**, nessuno è superfluo.
- Nella prima bozza c'era un nono indizio ("Wendell era accanto alla torta di zucca"): lo script l'ha trovato ridondante e l'ho tolto.

## Caso 18 — *Room Six, Do Not Disturb* (ALIBI, 🍁🍁)
`case18_hollow_pines.py` traduce ogni prova in intervalli di presenza confermata, con i tempi di spostamento fino alla stanza 6, e verifica chi poteva trovarsi nella stanza a un dato minuto.

| Ora testata | Chi poteva essere nella stanza 6 |
|---|---|
| **8:40** (orologio di Mrs. Penn corretto: E1 + E2) | **solo Simon Arkwright** |
| 8:50 (orologio letto così com'è) | Duarte, Pike, Arkwright → ambiguo |
| 9:15 (orologio della vittima, inscenato: E4) | tutti tranne Arkwright → risposta sbagliata |

Lo script controlla anche la robustezza: per **ogni minuto dalle 8:36 alle 8:44** il solo sospettato possibile resta Simon, quindi un errore di lettura di un paio di minuti non cambia la soluzione.
Gli alibi degli innocenti poggiano solo su documenti o su persone che non sono sospettate (centralino + sindaca, coniugi Larkin, scontrino + agente Castellanos). La parola di un sospettato non scagiona mai nessuno. Simon è inchiodato da tre elementi indipendenti: nessun alibi alle 8:40, la bugia sulla macchina da scrivere (E8 contro E1) e il fatto che l'orologio inscenato favorisce solo lui.

## Caso 34 — *The Last Boil* (TIMELINE, 🍁🍁🍁)
`case34_sugarhouse.py` prende in considerazione **ogni minuto di arrivo** (dalle 7:00 alle 10:20) e **ogni durata della visita** da 10 a 15 minuti per i cinque visitatori, applica tutti i fatti F1–F11 e il vincolo che le visite non si sovrappongano, poi controlla tutti i 120 ordini possibili (il criterio "earliest-finish" è esatto per questo tipo di vincoli).
- Lettura corretta (orologio indietro di 15 minuti): **1 solo ordine** — Hollis → June → Lorraine → Pete → Ada — e **1 solo visitatore** che può trovarsi con Amos dopo l'ultima spillatura delle 9:40: Ada Moreau.
- Lettura ingenua (registro preso alla lettera): l'ordine resta lo stesso, ma i sospettati diventano **2** (Pete e Ada). La trappola quindi funziona: chi non corregge l'orologio non arriva a una risposta unica.
- Finestre ricavate dallo script, riportate identiche nella soluzione: Hollis 7:45–8:28, June 8:23–8:39, Lorraine 8:46–9:14, Pete 9:23–9:38, Ada dalle 9:43.

**Convenzione esplicitata sulla pagina.** La Chief dichiara di credere a ciò che i visitatori dicono su neve, luci e sciroppo (dichiarazioni raccolte prima che chiunque sapesse dell'orologio e del registro). L'unica affermazione in dubbio è "era vivo quando sono uscito". Così il lettore sa esattamente su quali dichiarazioni può contare. Inoltre i limiti di Pete (madre) e di Ada (scontrino di Gus) vengono da testimoni non sospettati, quindi il punto decisivo regge anche se Pete o Ada mentissero su tutto.

## Parte Uno — casi 1–12 (script `caseNN_*.py`, output in `caseNN_output.txt`)
`gridlib.py` contiene gli strumenti comuni: enumera tutti i mondi possibili, conta le soluzioni e, per ogni indizio, conta quante soluzioni ci sarebbero senza di esso.

| Caso | Tipo | Spazio enumerato | Risultato |
|---|---|---|---|
| 1 Reading of the Will | GRID | 13.824 | 1 soluzione (Mortimer); ogni indizio necessario |
| 2 Last Call at the Copper Kettle | MAP | 120 disposizioni | 1 (Lyle sullo sgabello 6); ogni indizio necessario |
| 4 The Book Club… | WITNESS | 5 ipotesi di colpevole | solo con Josephine le affermazioni false sono esattamente 2 |
| 5 The Rare Book Room | TIMELINE | 720 ordini | 1 (Felix senza timbro); ogni indizio necessario |
| 6 Death on the Covered Bridge | MAP | 24 | 1; la tabella delle visuali smentisce Jasper |
| 7 The Doctor Is In ◆ | GRID | 13.824 | 1 (Fergus, aconito); 8 indizi minimi (ricerca su bitset) |
| 8 Scarecrow Row | ALIBI | buchi negli alibi, fotocamera +10 min | solo Clarabelle ha ≥ 20 min (lettura ingenua: anche Hiram) |
| 9 Hayride to Nowhere | MAP | 120 | 1 (Gwendolyn dietro Leland); ogni indizio necessario |
| 10 Stop the Presses | TIMELINE | 4 sospettati × ora | morte alle 10:15 → solo Henrietta (ingenuo 10:07 → Lorna) |
| 11 The Card Catalog ◆ | GRID | 14.400 | 1 (Hamish, scheda 0522); ogni indizio necessario |
| 12 Turkey Trot | TIMELINE | 6 corridori | solo Marguerite ha minuti persi non giustificati (ingenuo: anche Ike) |

## Alternative plausibili escluse (in sintesi)
- **Caso 3:** se si pensa che "accanto alla torta di zucca" o "tavolo dispari" ammettano più letture, la disposizione in fila dei tavoli è stampata sia nel testo sia nella pianta.
- **Caso 18:** il cuoco sembra colpevole per la dichiarazione del garzone (E9), ma E5 lo colloca in sala; Marjorie potrebbe sembrare un disco o una pianola, ma E6 dice che ha suonato una richiesta all'istante.
- **Caso 34:** gli oggetti trovati in F12 (anello, picchetto, lettera, thermos) indicano moventi, non occasioni. Il thermos di Pete è il depistaggio che premia la lettura ingenua.
