"""
Analisi dei cali di BTC dal 12/2015: cali oltre il 20% dal massimo, ciclo dell'halving, rimbalzi
dentro i grandi cali, stagionalita' mensile, rendimento a un anno dopo cali molto profondi.

Dati: studio/btc_giornaliero.csv (prezzi giornalieri BTC/USD di Bitstamp, API pubblica, UTC).

Uso (dalla cartella principale del repo, serve pandas):
    python3 analisi/cali_btc.py              # analisi sui dati salvati
    python3 analisi/cali_btc.py --scarica    # prima aggiorna i dati da Bitstamp
"""
import csv
import json
import sys
import time
import urllib.request
from datetime import datetime, timezone

import numpy as np
import pandas as pd

DATI = "studio/btc_giornaliero.csv"
INIZIO = datetime(2015, 12, 1, tzinfo=timezone.utc)
URL = "https://www.bitstamp.net/api/v2/ohlc/btcusd/?step=86400&limit=1000&start={start}"
HALVING = ["2016-07-09", "2020-05-11", "2024-04-20"]
SOGLIA_CALO = -0.20


def scarica():
    giorni, start, fine = {}, int(INIZIO.timestamp()), int(time.time())
    while start < fine:
        req = urllib.request.Request(URL.format(start=start), headers={"User-Agent": "gex-crypto-analisi"})
        righe = json.load(urllib.request.urlopen(req, timeout=60))["data"]["ohlc"]
        if not righe:
            break
        for r in righe:
            giorni[int(r["timestamp"])] = r
        start = int(righe[-1]["timestamp"]) + 86400
        time.sleep(1)
    with open(DATI, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "open", "high", "low", "close", "volume"])
        for ts in sorted(giorni):
            r = giorni[ts]
            w.writerow([datetime.fromtimestamp(ts, timezone.utc).date(), r["open"], r["high"], r["low"],
                        r["close"], r["volume"]])
    print(f"{len(giorni)} giorni salvati in {DATI}")


def cali(c):
    """Ogni discesa dal massimo storico: picco, minimo, profondita', durata, giorni per tornare al picco."""
    massimo = c.cummax()
    dd = c / massimo - 1
    episodi, dentro = [], False
    for t, v in dd.items():
        if not dentro and v < 0:
            dentro, picco = True, c[:t][c[:t] == massimo[t]].index[-1]
        elif dentro and v == 0:
            tratto = dd[picco:t]
            minimo = tratto.idxmin()
            episodi.append((picco, minimo, tratto.min(), (minimo - picco).days, (t - minimo).days))
            dentro = False
    if dentro:
        tratto = dd[picco:]
        minimo = tratto.idxmin()
        episodi.append((picco, minimo, tratto.min(), (minimo - picco).days, None))
    e = pd.DataFrame(episodi, columns=["picco", "minimo", "calo", "giorni_calo", "giorni_recupero"])
    e["prezzo_picco"], e["prezzo_minimo"] = c[e.picco].values, c[e.minimo].values
    return e[e.calo <= SOGLIA_CALO], dd


def main():
    if "--scarica" in sys.argv:
        scarica()
    c = pd.read_csv(DATI, parse_dates=["date"]).set_index("date").close
    print(f"{len(c)} giorni, {c.index[0].date()} .. {c.index[-1].date()}, ultimo prezzo {c.iloc[-1]:,.0f} $")

    e, dd = cali(c)
    print(f"\n== Cali oltre il {SOGLIA_CALO:.0%} dal massimo")
    for r in e.itertuples():
        rec = f"{r.giorni_recupero:.0f}" if pd.notna(r.giorni_recupero) else "in corso"
        print(f"  {r.picco.date()} {r.prezzo_picco:>9,.0f} -> {r.minimo.date()} {r.prezzo_minimo:>9,.0f}"
              f"  {r.calo:6.1%}  {r.giorni_calo:4d} gg di calo, recupero: {rec}")

    print("\n== Ciclo dell'halving (picco = massimo nei 2 anni dopo l'halving, minimo = minimo dopo il picco)")
    for i, h in enumerate(pd.to_datetime(HALVING)):
        fine_ciclo = pd.to_datetime(HALVING[i + 1]) if i + 1 < len(HALVING) else c.index[-1]
        picco = c[h:h + pd.Timedelta(days=730)].idxmax()
        minimo = c[picco:fine_ciclo].idxmin()
        rimbalzo = (c[picco:minimo] / c[picco:minimo].cummin() - 1).max()
        print(f"  halving {h.date()}: picco {picco.date()} ({(picco - h).days} gg, {c[picco] / c[h] - 1:+.0%}),"
              f" minimo {minimo.date()} ({(minimo - picco).days} gg dopo, {c[minimo] / c[picco] - 1:.0%}),"
              f" rimbalzo massimo prima del minimo {rimbalzo:+.0%}")

    print("\n== Stagionalita' mensile (rendimento del mese, %)")
    m = c.resample("ME").last().pct_change().dropna()
    s = m.groupby(m.index.month).agg(media="mean", mediana="median", positivi=lambda x: (x > 0).mean(), n="count")
    print((s * [100, 100, 100, 1]).round(1).to_string())

    print("\n== Rendimento a un anno dopo un calo profondo (giorni sovrapposti: pochi episodi indipendenti)")
    for soglia in (-0.6, -0.7):
        f = np.array([c[t + pd.Timedelta(days=365)] / c[t] - 1 for t in dd[dd <= soglia].index
                      if t + pd.Timedelta(days=365) <= c.index[-1]])
        if len(f):
            print(f"  calo <= {soglia:.0%}: {len(f)} giorni, mediana {np.median(f):+.0%},"
                  f" positivi {(f > 0).mean():.0%}, peggiore {f.min():+.0%}")
    print(f"\nOggi: {dd.iloc[-1]:.1%} dal massimo del {c.idxmax().date()} ({(c.index[-1] - c.idxmax()).days} giorni)")


if __name__ == "__main__":
    main()
