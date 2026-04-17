# Global Equity Momentum (GEM) — czy momentum naprawdę działa? Backtest 1993–2025

*Strategia inwestycyjna, którą można opisać jednym zdaniem — i która przez 30 lat biła rynek pod względem ryzyka.*

---

## Czym jest strategia GEM?

Wyobraź sobie, że raz w miesiącu zadajesz sobie jedno pytanie: **który rynek akcji rósł najszybciej przez ostatni rok?** A potem po prostu kupujesz ten rynek. Jeśli żaden nie rósł — uciekasz do obligacji.

To w skrócie strategia **Global Equity Momentum (GEM)**, opisana przez Gary'ego Antonacciego w książce *Dual Momentum Investing* (2014). Należy do klasy strategii momentum — jednego z najlepiej udokumentowanych anomalii rynkowych w finansach akademickich.

GEM opiera się na dwóch mechanizmach:

1. **Momentum względne** — wybieramy najlepiej performujący rynek spośród dostępnych (S&P500 vs rynki zagraniczne)
2. **Momentum absolutne** — sprawdzamy, czy w ogóle warto być w akcjach, porównując najlepszy rynek z aktywem "bezpiecznym" (obligacje lub gotówka)

---

## Jak działa algorytm?

Na koniec każdego miesiąca wykonujemy trzy kroki:

**Krok 1:** Oblicz 12-1 momentum dla każdego aktywa ryzykownego:
```
momentum(t) = cena(t-1) / cena(t-13) - 1
```
Pomijamy ostatni miesiąc celowo — krótkoterminowy efekt odwrócenia (reversal) zaburza sygnał.

**Krok 2:** Wybierz aktywo z najwyższym momentum. Porównaj je z aktywem bezpiecznym:
- Jeśli `momentum_ryzykowne > momentum_bezpieczne` → inwestuj w najlepszy rynek
- Jeśli `momentum_ryzykowne ≤ momentum_bezpieczne` → przejdź do aktywa bezpiecznego

**Krok 3:** Rebalansuj raz w miesiącu. Bez tradingu intra-day.

---

## Dane i metodologia

**Okres:** styczeń 1993 – sierpień 2025 (32 lata)  
**Aktywa ryzykowne:** S&P500 + koszyk rynków rozwiniętych ex-US (ASX200, CAC40, FTSE100, DAX, HangSeng, IBEX35, EuroStoxx50, Nikkei225)  
**Aktywo bezpieczne:** syntetyczny indeks obligacji 10Y US Treasury (zbudowany z danych FRED DGS10) *lub* gotówka (0%)  
**Kapitał startowy:** $20,000  
**Podatek:** 19% Belka, naliczany od całości zysku na końcu okresu

**Ważne zastrzeżenia metodologiczne:**
- Wszystkie dane to **price return** — bez dywidend. Wyniki są w rzeczywistości niedoszacowane: dywidendy historycznie dodają ~2% rocznie dla S&P500 i ~3% dla rynków zagranicznych
- Koszyk ExUS jest wiarygodny dopiero od 1993 roku — wcześniej zawierał głównie Nikkei225, co powodowało sztuczne skoki przy dołączaniu kolejnych indeksów
- Brak kosztów transakcyjnych i poślizgu cenowego (slippage)

---

## Wyniki

### Kluczowe metryki (1993–2025)

| Strategia | CAGR | Max Drawdown | Sharpe | Calmar | Win Rate |
|---|---|---|---|---|---|
| GEM (bezpieczny = Obligacje) | **7.61%** | -29.63% | **0.68** | 0.26 | 62.2% |
| GEM (bezpieczny = Gotówka) | 7.30% | **-21.19%** | 0.66 | **0.34** | 51.3% |
| S&P500 Buy & Hold | 8.91% | -52.56% | 0.63 | 0.17 | 64.3% |

**Końcowe wartości portfela z $20,000:**

| Strategia | Brutto | Po podatku Belka |
|---|---|---|
| GEM (Obligacje) | $201,773 | $167,237 |
| GEM (Gotówka) | $184,015 | $152,852 |
| S&P500 B&H | $294,465 | $242,316 |

### Jak to czytać?

S&P500 Buy & Hold wygrał pod względem CAGR (8.91% vs 7.61%) i końcowej wartości portfela. Ale czy naprawdę wygrał?

Kluczowa różnica jest w **maksymalnym drawdownie**: S&P500 zaliczył -52.56% (kryzys 2008) i -38.5% (COVID 2020). GEM z obligacjami — tylko -29.63%. To fundamentalna różnica psychologiczna i praktyczna: przy -52% tracisz ponad połowę kapitału i bardzo trudno nie sprzedać w panice. GEM chronił w tych momentach.

Sharpe ratio GEM (0.68) jest wyższy od S&P500 (0.63) — dostajemy zbliżony zwrot przy niższym ryzyku.

### Rozkład sygnałów (32 lata)

| Sygnał | GEM (Obligacje) | GEM (Gotówka) |
|---|---|---|
| S&P500 | 174 mies. (46%) | 197 mies. (52%) |
| ExUS | 106 mies. (28%) | 103 mies. (27%) |
| Bezpieczny | 99 mies. (26%) | 79 mies. (21%) |

Strategia spędza ok. 1/4 czasu poza rynkiem — dokładnie wtedy, kiedy rynki spadają.

### Najbardziej charakterystyczne lata

**Gdzie GEM błyszczał:**
- **2001–2002** (bańka dot-com): GEM +15%, +0% vs S&P500 -13%, -23% — obligacje ochroniły kapitał
- **2008**: GEM (Obligacje) +18.9% vs S&P500 -38.5% — historyczna ochrona
- **2022**: GEM (Gotówka) -13.3% vs S&P500 -19.4% — ograniczenie strat

**Gdzie GEM tracił do benchmarku:**
- **2009, 2019, 2020**: silne odreagowania po kryzysach — GEM wchodził za późno
- **1995–1999**: bull market, S&P500 +34%, +20%, +31%, +27%, +20% — momentum za wolno reagowało

---

## Wnioski

GEM to strategia dla cierpliwych inwestorów, którzy wolą **spokojniejszy sen** kosztem nieco niższych bezwzględnych zwrotów. Przez 32 lata:

✅ Chroniła przed największymi krachami (2001–2002, 2008)  
✅ Sharpe ratio wyższy niż B&H  
✅ Prosta mechanika — raz w miesiącu, zero subiektywnych decyzji  

❌ Nie pobija B&H w długoterminowej stopie zwrotu  
❌ Spóźnia się na wejście po krachach (koszt "ubezpieczenia")  
❌ Podatek Belka uderza mocno przy długim horyzoncie  
❌ Backtest oparty na price return — rzeczywiste wyniki z dywidendami byłyby wyższe dla obu strategii  

**Dla kogo?** Dla inwestora z horyzontem 10+ lat, który wie, że nie wytrzyma psychicznie -50% drawdownu i chce prostego, mechanicznego systemu.

---

## Co dalej?

W kolejnych artykułach sprawdzę:
- Jak zmienia się wynik przy różnych zestawach aktywów (S&P500 + Gold, Nasdaq + EM, itd.)
- Jak GEM działa z regularnymi dopłatami i polskim kontem maklerskim
- Dostępne ETF-y dla polskiego inwestora

---

*Kod źródłowy: `GEM_backtest.ipynb`*  
*Dane: obrobione_close.csv (price return), DGS10.csv (FRED)*  
*Zastrzeżenie: nie jest to porada inwestycyjna.*
