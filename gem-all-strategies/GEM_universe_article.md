# GEM Universe Comparison — które aktywa działają najlepiej?

*60 konfiguracji, 32 lata danych, jeden wniosek: złoto i Nasdaq to potężne połączenie — ale ma swoją cenę.*

---

## Cel eksperymentu

Strategia GEM działa na zasadzie: wybierz najsilniejszy asset i trzymaj go. Ale które aktywa warto w ogóle uwzględnić? Czy więcej aktywów to lepiej? Czy lepiej uciekać do obligacji, gotówki, czy w ogóle nie uciekać?

Przetestowałem **60 konfiguracji**:
- **5 aktywów:** S&P500, Nasdaq, Gold, ExUS basket, EM basket
- **20 kombinacji:** wszystkie pary i trójki
- **3 warianty safe asset:** obligacje (syntetyczny 10Y Treasury), gotówka (0%), brak (zawsze w akcjach)

Dane: `obrobione_close.csv` — price return, 1993–2025. Kapitał startowy: $20,000. Belka 19% naliczona na końcu.

---

## Benchmark

| S&P500 Buy & Hold | CAGR | Max DD | Sharpe |
|---|---|---|---|
| | 8.63% | -52.56% | 0.631 |

To punkt odniesienia. GEM musi pobić Sharpe lub Max DD żeby miało sens — pobicie CAGR przy drastycznie wyższym ryzyku to nie sukces.

---

## Wyniki — pełna tabela

[WYKRES: nb3_plot3_cagr_heatmap.png]

60 konfiguracji posortowanych po CAGR. Kilka rzeczy od razu rzuca się w oczy.

[WYKRES: nb3_plot2_risk_return_scatter.png]

---

## Zwycięzca: Nasdaq + Gold

| Konfiguracja | CAGR | Max DD | Sharpe | Calmar | After-tax |
|---|---|---|---|---|---|
| Nasdaq+Gold \| NoSafe | **13.99%** | -47.18% | 0.791 | 0.296 | $1,005,653 |
| Nasdaq+Gold \| Cash | 12.69% | -49.03% | 0.740 | 0.259 | $703,191 |
| SP500+Nasdaq+Gold \| NoSafe | 12.35% | -52.27% | 0.715 | 0.236 | $639,700 |
| Nasdaq+Gold+ExUS \| NoSafe | 12.34% | -47.18% | 0.726 | 0.261 | $636,284 |
| Nasdaq+Gold+EM \| NoSafe | 12.28% | -47.18% | 0.723 | 0.260 | $626,521 |

**Nasdaq+Gold bez safe asset: CAGR 13.99%, Sharpe 0.791, końcowe $1,005,653 z $20,000.**

To ponad milion dolarów — i ponad dwukrotnie więcej niż S&P500 Buy & Hold w tym samym okresie.

[WYKRES: nb3_plot5_top5_equity.png]

Dlaczego Nasdaq i Gold działają razem tak dobrze? To dwa aktywa o **ujemnej korelacji w momentach kryzysu** — gdy Nasdaq spada, złoto często zyskuje (efekt safe haven). Strategia momentum naturalnie przełącza się między nimi w odpowiednich momentach.

**Ale jest haczyk:** Max Drawdown -47.18% to prawie tyle co S&P500 Buy & Hold. NoSafe oznacza brak ucieczki do bezpiecznych aktywów — w złych czasach strategia siedzi w tym co spada wolniej, ale nadal spada.

---

## Najgorsze konfiguracje

| Konfiguracja | CAGR | Max DD | Sharpe |
|---|---|---|---|
| ExUS+EM \| Cash | 3.70% | -25.40% | 0.402 |
| ExUS+EM \| NoSafe | 4.22% | -53.50% | 0.355 |
| ExUS+EM \| Bonds | 5.78% | -22.96% | 0.553 |

**ExUS+EM bez żadnego aktywa US to przepis na słaby wynik.** Rynki ex-US miały przez ostatnie 30 lat wyraźnie słabsze momentum niż US — GEM rotuje między dwoma słabymi aktywami i nie ma dokąd uciec.

---

## Safe asset ma znaczenie — ale inaczej niż myślisz

[WYKRES: nb3_plot1_cagr_by_safe.png]

| Safe mode | Średni CAGR | Max CAGR | Min CAGR |
|---|---|---|---|
| NoSafe | **9.75%** | 13.99% | 4.22% |
| Cash | 9.03% | 12.69% | 3.70% |
| Bonds | 8.71% | 10.83% | 5.78% |

**NoSafe wygrywa pod względem CAGR** — bo nie płaci "ceny ubezpieczenia". Ale średni Max DD dla NoSafe to -40.7% vs -43.4% dla trójek. Obligacje dają najniższe CAGR, ale też najwęższy rozstrzał wyników — mniej szans na top, ale też mniej szans na katastrofę.

Ciekawa obserwacja: **Cash jako safe asset często daje lepszy CAGR niż Bonds** — szczególnie w ostatnich latach, gdy rosnące stopy procentowe niszczyły wartość obligacji.

---

## Więcej aktywów = lepiej?

| N aktywów | Średni CAGR | Średni Max DD | Średni Sharpe |
|---|---|---|---|
| 2 | 8.71% | -40.72% | 0.62 |
| 3 | **9.62%** | -43.42% | **0.65** |

Trójki mają wyższy średni CAGR i Sharpe — ale też głębszy średni drawdown. Więcej aktywów daje większą szansę na złapanie silnego trendu, ale nie gwarantuje lepszej ochrony.

---

## Top 5 risk-adjusted: CAGR + niski DD + niska zmienność

Jeśli zależy ci nie tylko na CAGR ale też na spokojnym śnie — inna lista liderów:

[WYKRES: nb3_plot7_best_riskadjusted.png]

| Konfiguracja | CAGR | Max DD | Ann Vol | Sharpe | Calmar | Score |
|---|---|---|---|---|---|---|
| SP500+Gold \| NoSafe | 11.26% | -30.50% | 15.30% | 0.783 | 0.369 | 0.721 |
| SP500+EM \| Bonds | 9.00% | -27.24% | 12.59% | 0.761 | 0.331 | 0.719 |
| SP500+ExUS \| Cash | 7.30% | -21.19% | 11.97% | 0.663 | 0.344 | 0.716 |
| SP500+Gold \| Cash | 10.29% | -28.65% | 14.57% | 0.755 | 0.359 | 0.714 |
| SP500+ExUS+EM \| Cash | 7.90% | -23.53% | 12.44% | 0.687 | 0.336 | 0.710 |

**SP500+Gold bez safe asset** — Sharpe 0.783 (vs 0.631 dla B&H), Max DD -30.5% (vs -52.6% dla B&H), CAGR 11.26%. To najlepszy kompromis: wyższy zwrot, o połowę mniejszy drawdown, wyższe Sharpe.

**SP500+ExUS | Cash** to z kolei absolutnie najspokojniejsza jazda: Max DD tylko -21.19%, volatility 11.97% — za cenę niższego CAGR (7.30%).

[WYKRES: nb3_plot8_vol_vs_dd.png]

---

## Które aktywa najczęściej pojawiają się w top 10?

[WYKRES: nb3_plot4_asset_frequency.png]

Odpowiedź jest jednoznaczna: **Gold i Nasdaq** dominują top 10. SP500 pojawia się jako uzupełnienie. ExUS i EM w top 10 tylko gdy towarzyszy im Gold lub Nasdaq.

W bottom 10: **ExUS i EM bez US** — prawie zawsze.

---

## Wnioski

**Co działa:**
- Nasdaq + Gold = najwyższy CAGR w każdym wariancie safe asset
- SP500 + Gold = najlepszy risk-adjusted (Sharpe, Calmar, niski DD)
- Trójki aktywów średnio lepsze od par

**Co nie działa:**
- ExUS + EM bez żadnego US asset = najgorsze wyniki
- Obligacje jako safe asset = najniższy CAGR (ale najstabilniejsze wyniki)

**Główne trade-off:**
- Chcesz max CAGR? → Nasdaq+Gold, NoSafe. Ale akceptujesz -47% drawdown.
- Chcesz spokój? → SP500+Gold lub SP500+ExUS, Cash/Bonds. CAGR niższy, ale sypialnia spokojniejsza.
- Chcesz balans? → SP500+Gold, NoSafe. Najlepszy Sharpe i Calmar w całej tabeli przy CAGR 11.26%.

---

## Zastrzeżenia

- Dane to **price return** — bez dywidend. Total return faworyzowałby ExUS i EM bardziej.
- **Look-ahead bias**: wiemy teraz że Nasdaq+Gold działało. W 1993 nie było to oczywiste.
- **Podatek**: Belka naliczona jednorazowo na końcu — realistyczny tax (jak w NB2) obniżyłby wyniki wszystkich konfiguracji z częstym rebalansowaniem.

---

*Kod: `GEM_universe_comparison.ipynb` | Dane: obrobione_close.csv (price return 1993–2025) | Nie jest to porada inwestycyjna.*
