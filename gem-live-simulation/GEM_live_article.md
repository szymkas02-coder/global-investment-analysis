# GEM w praktyce — ETF-y, podatek Belka i realna symulacja 2003–2026

*Backtest na indeksach to jedno. Co się dzieje, kiedy dodasz realne ETF-y i podatek płacony przy każdej transakcji?*

---

## Od teorii do praktyki

W poprzednim artykule przetestowałem strategię GEM na surowych danych indeksowych sięgających 1993 roku. Wynik był obiecujący: CAGR 7.61%, Max Drawdown -29.6%, Sharpe 0.68 — przy S&P500 Buy & Hold z Max DD -52.6%.

Ale tamten backtest miał dwa uproszczenia:
1. **Dane bez dywidend** (price return) — zaniżone wyniki dla obu strategii
2. **Podatek Belka naliczony jednorazowo na końcu** — nierealny, bo płacisz go przy każdej sprzedaży

W tym artykule naprawiam oba problemy. Używam **ETF-ów z total return** (dywidendy reinwestowane) i **Belki naliczanej przy każdej transakcji**. Wyniki są... wymowne.

---

## Universe i dane

| ETF | Co reprezentuje | Dywidendy | Dostępny od |
|---|---|---|---|
| SPY | S&P500 | ✅ reinwestowane | 1993 |
| EFA | MSCI EAFE (rynki rozwinięte ex-US) | ✅ reinwestowane | 2001 |
| IEF | 7-10Y US Treasuries (safe asset) | ✅ reinwestowane | 2002 |

**Okres backtestу:** styczeń 2003 – marzec 2026 (~23 lata)  
**Kapitał startowy:** $20,000  
**Podatek:** 19% Belka naliczany przy **każdej sprzedaży** od zrealizowanego zysku

---

## Algorytm (przypomnienie)

Na koniec każdego miesiąca:

1. Oblicz 12-1 momentum dla SPY i EFA: `momentum = cena(t-1) / cena(t-13) - 1`
2. Wybierz ETF z wyższym momentum
3. Jeśli jego momentum > momentum IEF → kup go; wpp → kup IEF
4. Przy zmianie pozycji: sprzedaj obecny ETF, zapłać Belkę od zysku, kup nowy

---

## Wyniki

### Kluczowe metryki (2003–2026)

| Strategia | CAGR | Max DD | Sharpe | Calmar | Win Rate | Końcowa wartość |
|---|---|---|---|---|---|---|
| GEM (Belka przy każdej sprzedaży) | **5.69%** | **-27.33%** | 0.49 | 0.21 | 58.9% | $67,862 |
| SPY Buy & Hold (brutto) | 11.88% | -50.78% | **0.75** | 0.23 | **66.4%** | $238,589 |
| SPY Buy & Hold (po Belce na końcu) | ~9.8% | -50.78% | — | — | — | $197,057 |

**Z $20,000 po ~23 latach:**
- GEM z realną Belką: **$67,862** (Belka już odliczona na bieżąco)
- SPY Buy & Hold po Belce: **$197,057** (Belka odliczona jednorazowo na końcu)

[WYKRES: nb2_plot2_equity_curves.png]

### Podatek Belka — ukryty koszt momentum

GEM zapłacił w ciągu 23 lat łącznie **$16,396 podatku Belka** — w 44 transakcjach sprzedaży. To nie jest mała kwota. Przy każdym rebalansingu z zyskiem oddajesz 19% wypracowanego zarobku, który już nie pracuje na procent składany.

SPY Buy & Hold przez ten sam czas nie sprzedał **ani razu** — Belka uderza dopiero na końcu, a przez cały czas cały zysk pracuje na procent składany.

[WYKRES: nb2_plot7_tax.png]

To jest fundamentalna przewaga Buy & Hold nad strategiami momentum w polskim systemie podatkowym: **odroczenie podatku = dłużej pracuje procent składany.**

---

## Rok po roku

[WYKRES: nb2_plot3_annual_returns.png]

| Rok | GEM | SPY B&H | Komentarz |
|---|---|---|---|
| 2008 | **-2.8%** | -36.8% | GEM w IEF — ochrona zadziałała |
| 2009 | -3.5% | +26.4% | GEM za późno wszedł z powrotem |
| 2013 | +17.7% | +32.3% | Silny bull market, GEM w tyle |
| 2021 | +28.7% | +28.7% | Identyczne — oba w SPY |
| 2022 | **-21.2%** | -18.2% | GEM nie uciekł na czas — EFA też spadło |
| 2024 | +24.9% | +24.9% | Identyczne — oba w SPY |

Ciekawe obserwacje:
- **2022** to rok, gdzie GEM zawiódł — EFA (rynki zagraniczne) miało wyższe momentum niż SPY, ale również spadało. Strategia nie chroniła, bo żadne aktywo nie miało pozytywnego momentum absolutnego wystarczająco wcześnie.
- Wiele lat GEM i SPY mają **identyczne wyniki** (2014, 2021, 2024) — bo GEM siedział w SPY przez cały rok.

---

## Drawdown

[WYKRES: nb2_plot4_drawdown.png]

Max Drawdown GEM: **-27.33%** vs SPY: **-50.78%**. To nadal duża przewaga w zarządzaniu ryzykiem. Ale Sharpe ratio GEM (0.49) jest tu niższe niż SPY (0.75) — co jest zaskakującym odwróceniem względem NB1.

Dlaczego? Dwa powody:
1. **Krótszy okres** (23 lata zamiast 32) — mniej danych, inne warunki rynkowe
2. **Realna Belka** obniża efektywny zwrot GEM, nie wpływając na obliczenia Sharpe dla SPY brutto

[WYKRES: nb2_plot5_rolling_cagr.png]

---

## Aktualny sygnał (marzec 2026)

```
Signal:   EFA  (MSCI EAFE)
Action:   HOLD (jesteśmy już w EFA)

12-1 Momentum:
  SPY: +16.81%
  EFA: +33.79%  ← WINNER
  IEF:  +6.43%
```

W marcu 2026 rynki zagraniczne (EFA) mają momentum prawie dwukrotnie wyższe niż S&P500. Strategia siedzi w EFA i nie zmienia pozycji.

---

## Sygnały i alokacja

[WYKRES: nb2_plot1_signal_timeline.png]

Przez 23 lata strategia wykonała **89 transakcji** (44 sprzedaże). To średnio ~4 zmiany pozycji rocznie — więcej niż mogłoby się wydawać przy "miesięcznym rebalansingu". Każda z tych sprzedaży to potencjalny podatek.

---

## Wnioski — uczciwe porównanie

GEM z realistycznym podatkiem **znacznie gorzej** wypada niż w backtestach bez Belki:

| | GEM (Belka bieżąca) | SPY B&H (Belka na końcu) |
|---|---|---|
| Końcowa wartość | $67,862 | $197,057 |
| CAGR | 5.69% | ~9.8% po Belce |
| Max DD | -27.33% | -50.78% |

**Gdzie GEM nadal wygrywa:** ochrona przed dużymi krachami (2008: -2.8% vs -36.8%).  
**Gdzie GEM przegrywa:** efektywność podatkowa, CAGR, Sharpe w tym okresie.

### Trzy kluczowe wnioski:

**1. Belka to nie formalność.**  
$16,396 zapłaconego podatku przez 23 lata to pieniądze, które przestały pracować na procent składany. Przy strategiach momentum z częstym rebalansowaniem Belka jest realnym, powtarzającym się kosztem.

**2. Buy & Hold ma podatkową przewagę strukturalną.**  
Odraczasz Belkę przez cały horyzont inwestycyjny. To samo zjawisko co IKE/IKZE — tylko bez limitu kwotowego.

**3. GEM nadal chroni przed krachami.**  
Jeśli -50% drawdown jest dla ciebie nie do zaakceptowania — GEM ma sens. Płacisz za to niższym CAGR i wyższym podatkiem.

---

## Co dalej?

Kolejne artykuły z tej serii:
- **Porównanie universe'ów** — co się zmienia gdy dodamy Gold, Nasdaq, EM?
- **GEM z regularnymi dopłatami** — jak działa strategia przy comiesięcznym DCA?
- **ETF-y na IKE/IKZE** — czy GEM bez Belki wygląda inaczej?

---

*Kod: `GEM_live_simulation.ipynb` | Dane: yfinance (total return) | Nie jest to porada inwestycyjna.*
