# Ipotesi da testare (fissate prima di guardare i dati nuovi)

Scritte il 04/11/2026. Le regole qui sotto vanno applicate **così come sono**: cambiarle dopo aver
visto i risultati rende il test inutile.

Script: `python3 analisi/gex_prezzo_fisso.py`, dalla cartella principale del repo; serve pandas.

## Perché il GEX a prezzo fisso

Sul GEX totale salvato in `data/gex_orario.csv` si è visto (3–27/10/2026) che:
- su BTC segue quasi solo il prezzo: correlazione livello/spot 0,93, variazioni a 24h/rendimento 0,97;
- non anticipa la volatilità successiva meglio del DVOL o della volatilità passata.

Il GEX a prezzo fisso si ricalcola ogni ora con **OI e IV di quell'ora**, ma con un **prezzo di
riferimento**: la mediana dello spot delle 168 ore (7 giorni) precedenti. Il forward di ogni
scadenza viene spostato nella stessa proporzione. Così il valore cambia per posizioni, IV e tempo
alla scadenza, non perché il prezzo si è mosso, e usa solo dati già disponibili in quel momento.

Nella prima settimana di dati per strike (28/10 – 04/11/2026) la correlazione tra variazioni a 24h
e rendimento a 24h scende da 0,89 a 0,02 su BTC e da 0,54 a −0,25 su ETH.

## H1: un GEX a prezzo fisso alto anticipa 24 ore più calme

**Idea.** Più gamma positiva hanno i dealer, più comprano sui ribassi e vendono sui rialzi, e il
prezzo si muove meno.

**Cosa si è visto nei giorni di scoperta (28/10 – 04/11/2026, 6 giorni).**
Questi giorni hanno generato l'ipotesi e **non** valgono come prova.

| asset | giorni | Spearman GEX a prezzo fisso / movimento 24h | p (permutazioni, una coda) |
|---|---|---|---|
| BTC | 6 | −0,83 | 0,03 |
| ETH | 6 | −0,89 | 0,02 |

Sono 6 punti in una settimana in cui il mercato si è calmato mentre il GEX saliva: una
coincidenza è del tutto possibile.

### Regole del test

- **Campione di verifica:** solo i giorni **dal 05/11/2026 in poi**.
- **Quando:** a partire da circa **40 giorni di verifica** (indicativamente metà dicembre 2026).
  Prima solo controlli descrittivi, senza conclusioni.
- **Un'osservazione al giorno per asset**, alle 08:01 UTC, subito dopo le scadenze Deribit delle 08:00.
- **Segnale:** GEX a prezzo fisso alle 08:01 (somma di `gex_netto` ricalcolato al prezzo di
  riferimento, strike entro ±30% come nel collettore).
- **Esito:** media del valore assoluto dei rendimenti orari nelle 24 ore successive, in bp.
- **Giorni esclusi:** quelli con meno di 22 ore valide nelle 24 ore prima o dopo.
- **Test principale:** Spearman tra segnale ed esito, attesa negativa, p da 20.000 permutazioni a
  una coda. **BTC** è il test principale (α = 0,05); ETH è una conferma separata.
- **Controllo:** regressione dell'esito su segnale + DVOL + volatilità media delle 24 ore prima.
  Il coefficiente del GEX deve restare negativo: serve a capire se il GEX aggiunge qualcosa a ciò
  che già dicono volatilità implicita e passata.
- **Ipotesi confermata se:** il test principale su BTC è significativo **e** il coefficiente del
  controllo resta negativo.
- **Verifica di robustezza (non decisiva):** stesso test escludendo i giorni di scadenza mensile
  Deribit (ultimo venerdì del mese), quando l'OI cambia di colpo.

### Limiti noti

- **Segno:** assume dealer lunghi sulle call e corti sulle put. Su Deribit molti clienti vendono
  call coperte, quindi la convenzione può essere sbagliata.
- **Banda ±30%:** su ETH la parte fuori banda pesa molto sul GEX netto (il 28/10: 2,0 dentro la
  banda contro 5,7 di totale). Se il test dipende da ETH, conviene allargare la banda del collettore.
- **Scadenze:** le scadenze grandi spostano molto il GEX. Il 30/10/2026 l'OI call di BTC dentro la
  banda è sceso da circa 197.000 a 129.000.
- **Un solo periodo di mercato:** la scoperta copre una settimana.

### Controllo intermedio (04/12/2026): solo descrittivo, nessuna conclusione

Script: `python3 analisi/gex_prezzo_fisso.py`, regole invariate, dati fino al 04/12/2026 21:01 UTC
(commit `8fa31bc`). Siamo sotto i 40 giorni di verifica, quindi questi numeri **non** decidono H1.

- **Osservazioni:** 27 giorni di verifica per asset (05/11 – 03/12/2026, alle 08:01 UTC).
  Esclusi per la regola delle 22 ore il 20/11 e il 21/11: mancano le ore delle 20:01 e 21:01 UTC
  del 20/11 nei dati orari. Il 04/12 non conta ancora perché le 24 ore successive non sono finite.
- **Serie oraria:** 900 ore per asset. Correlazione tra variazioni a 24h e rendimento a 24h:
  BTC 0,40 col GEX vero e −0,13 a prezzo fisso; ETH 0,50 e −0,10.

| asset | campione | giorni | Spearman GEX a prezzo fisso / movimento 24h | p (una coda) | coefficiente GEX con DVOL e vol. passata |
|---|---|---|---|---|---|
| BTC | scoperta | 7 | −0,79 | 0,023 | |
| BTC | verifica | 27 | −0,20 | 0,164 | +0,048 |
| ETH | scoperta | 7 | −0,93 | 0,003 | |
| ETH | verifica | 27 | −0,14 | 0,236 | −0,94 |

- **Lettura descrittiva:** nella verifica la correlazione è nella direzione attesa ma molto più
  debole che nella scoperta e non significativa. Su BTC, a parità di DVOL e volatilità passata, il
  coefficiente del GEX è già positivo, cioè contrario all'ipotesi.
- **Prossimo passo:** il test formale si fa con circa **40 giorni di verifica**, attesi intorno al
  **16–17/12/2026** se la raccolta non ha altri buchi (il 40° giorno utile è il 16/12 alle 08:01
  UTC, valutabile dopo le 08:01 del 17/12). Le regole restano quelle fissate sopra.

## Studio storico Tardis (81 primi del mese, 03/2020 – 11/2026)

Fatto il 07/11/2026 dopo aver fissato H1, quindi **non** sostituisce il test di H1: usa dati
diversi (un giorno al mese, fotografia alle 01:00 UTC, movimento nelle 23 ore dopo, GEX al prezzo
del momento) e serve a capire se l'idea regge su più anni.

- Dati: `studio/tardis_giornaliero.csv`, scaricati con `analisi/studio_tardis.py` e il workflow
  `studio_tardis.yml` dai file gratuiti di Tardis.dev (primo giorno di ogni mese).
- Analisi: `python3 analisi/studio_tardis_analisi.py`, dalla cartella principale del repo.

### Correlazioni (Spearman, p da permutazioni a una coda)

| misura | BTC semplice | BTC a parità di IV e tempo | ETH semplice | ETH a parità di IV e tempo |
|---|---|---|---|---|
| GEX normalizzato | 0,00 | −0,12 (p 0,14) | −0,09 | −0,27 (p 0,008) |
| GEX totale | −0,31 | −0,23 (p 0,02) | −0,33 | −0,24 (p 0,02) |
| GEX fino a 7 giorni | −0,10 | −0,14 (p 0,11) | −0,10 | −0,20 (p 0,035) |
| IV ATM 30g | +0,61 | | +0,61 | |

- Con 6 test la soglia di Bonferroni è circa 0,008: regge, al limite, solo ETH con il GEX normalizzato.
- L'effetto compare solo negli anni recenti. A parità di IV e tempo, BTC GEX totale vale +0,04 tra
  03/2020 e 06/2023 e −0,35 tra 07/2023 e 11/2026; ETH GEX normalizzato vale −0,03 e −0,32.
- Il segno del GEX da solo non distingue niente: con GEX negativo il movimento medio è quasi uguale
  agli altri giorni (BTC 39 contro 38 bp, ETH 50 contro 49 bp).
- Su 53 mesi (03/2020 – 07/2024) il GEX a parità di IV e tempo era circa zero: il risultato
  dipende dal periodo.

### Previsione fuori campione (57 mesi, 03/2022 – 11/2026)

Ogni mese si stima log(movimento) solo sui mesi precedenti e si prevede il mese.

| modello | BTC: errore rispetto a solo IV | ETH: errore rispetto a solo IV |
|---|---|---|
| media | 37% peggio | 49% peggio |
| IV + GEX normalizzato | uguale (p 0,51) | 2,5% meglio (p 0,31) |
| IV + GEX normalizzato + GEX fino a 7 giorni | 1,7% peggio | 1,2% peggio |

**Conclusione.** Un piccolo legame tra GEX e movimento forse esiste, più chiaro su ETH e dal 2023,
ma è troppo debole per migliorare una previsione basata sulla IV. Ci si aspetta quindi che anche
H1 dia esito negativo; il test di H1 resta comunque da fare con le regole fissate sopra.

## Idee secondarie

- **Flusso di posizioni:** variazione a 24h del GEX a prezzo fisso come misura di posizioni aperte e
  chiuse, da confrontare con la direzione del prezzo. Da sviluppare.
