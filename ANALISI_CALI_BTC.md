# Pattern nei cali di BTC (12/2015 – 12/2026)

Analisi descrittiva del 17/12/2026, non una previsione né un consiglio di investimento.

- Dati: `studio/btc_giornaliero.csv`, prezzi giornalieri BTC/USD di Bitstamp (API pubblica), 4.035 giorni
  dal 01/12/2015 al 17/12/2026, senza buchi.
- Script: `python3 analisi/cali_btc.py` (con `--scarica` aggiorna prima i dati).

## Ciclo dell'halving

| ciclo | halving → picco | picco → minimo | calo dal picco | rialzo halving → picco |
|---|---|---|---|---|
| 2016 | 525 giorni (16/12/2017) | 364 giorni (15/12/2018) | −83% | +2.862% |
| 2020 | 546 giorni (08/11/2021) | 378 giorni (21/11/2022) | −77% | +688% |
| 2024 | 534 giorni (06/10/2025, 124.728 $) | 425 giorni finora (05/12/2026, 43.025 $) | −66% finora | +92% |

- Il picco arriva sempre 17–18 mesi dopo l'halving: è la regolarità più forte.
- Nei due cicli passati il grande calo è durato circa un anno; quello attuale è già più lungo.
- Ogni calo è stato meno profondo del precedente (−83%, −77%, −66%), e ogni rialzo meno ampio.

## Come sono fatti i grandi cali

- Prima del minimo finale c'è sempre stato un forte rimbalzo poi annullato: +67% nel 2018, +35% nel
  2022, +48% a settembre 2026.
- Dopo i due minimi passati BTC ha impiegato 716 e 469 giorni per tornare sul massimo precedente.
- Cali del 20–35% capitano più volte all'anno anche nei mercati in salita (2017, 2021, 2024–25) e si
  recuperano in 1–4 mesi.

## Dopo cali molto profondi

Nei giorni con BTC oltre il 60% sotto il massimo, un anno dopo il prezzo era più alto nel 98% dei casi
(mediana +81%). Ma quei giorni appartengono a soli **2 episodi** (2018–19 e 2022–23): non è una
statistica affidabile.

## Stagionalità mensile

Ottobre, febbraio, aprile e luglio sono stati in media i mesi migliori; agosto, settembre e dicembre i
peggiori. Con 11 osservazioni per mese è soprattutto rumore.

## Situazione al 17/12/2026

45.705 $, il 63% sotto il massimo del 06/10/2025, 437 giorni dopo il picco, +6% dal minimo del 05/12.
Durata già pari o superiore ai cali passati, profondità in linea con la tendenza a cali sempre meno
profondi. I cicli passati hanno avuto falsi minimi: con 3 esempi non si può dire se il minimo del 05/12
è quello definitivo.

## Limiti

- Solo 3 cicli: troppo pochi per una regola statistica, e la durata del calo attuale mostra già che lo
  schema può cambiare.
- Il mercato è cambiato (ETF, istituzionali, rendimenti in calo a ogni ciclo).
- Un ciclo che tutti si aspettano tende ad attenuarsi.
