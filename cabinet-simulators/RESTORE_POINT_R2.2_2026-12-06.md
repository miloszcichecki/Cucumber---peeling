# RESTORE POINT R2.2 — szum, liczba obudów i bramka modelu TLE2074
Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: R2.1
Supporting note: OPAMP_NOISE_TRADEOFF_R0.1.md

## Zakres
Pierwsza karta, wyłącznie Twin Reverb 2x12 + Bassman 4x10.

## Wnioski obliczeniowe
- Zachowujemy wszystkie 20 kanałów idealnej topologii (10 Twin + 10 Bassman). Nie usuwamy stopni tylko po to, by zmniejszyć koszt.
- Quad PDIP-14 daje arytmetyczne minimum 5 obudów; dual PDIP-8 OPA2134PA daje 10.
- Dla zachowania separacji modułów wariant konserwatywny to 6 quadów (3 Twin + 3 Bassman).
- Wariant 5 quadów wymaga współdzielenia jednej obudowy przez dwa kanały Twin i dwa Bassman. Dopuszczalny tylko po teście przesłuchów i wspólnej impedancji szyn; w przeciwnym razie 6.
- Wiodący kandydat do walidacji pozostaje TLE2074IN PDIP-14: 10 MHz, 40 V/us, 12 nV/√Hz typ., 1.625 mA/kanał, ±12 V w zakresie. TI publikuje model SLOJ114.ZIP.
- TI model ZIP nie został pobrany. Starszy datasheet ma pięciopinowy model .SUBCKT TLE2074 1 2 3 4 5, czyli pojedynczy kanał, nie fizyczny model całej obudowy. Nie wolno mylić tego pinoutu z PDIP-14.
- TLE2074 ma wyższy szum napięciowy niż OPA2134 (12 vs 8 nV/√Hz), ale znacznie lepszy niż TL074 (37 nV/√Hz). Uproszczone zestawienie rezystor+opamp jest w notatce; pełny szum wyjściowy wymaga analizy całego toru.

## Liczby
- 20 × 1.625 mA = 32.5 mA typowego prądu spoczynkowego.
- Przy ±12 V: ok. 0.780 W łącznej mocy spoczynkowej IC.
- Przy 2.56 Vpk: SR wymagany 0.16085 V/us @10 kHz i 0.32170 V/us @20 kHz; typowy zapas TLE2074 248.7× i 124.3×. To nie jest test THD/stability.

## Status
- TLE2074IN jako kandydat do walidacji: WARUNKOWO WYBRANY.
- Pięć obudów: cel minimalny; nie zatwierdzono.
- Sześć obudów: wariant konserwatywny.
- Autentyczny model TI SLOJ114: niepobrany / nieuruchomiony.
- Model pin-order, pełny transient/AC/OP, noise, THD, stability, crosstalk, overload, tolerancje, termika: OPEN.
- Twin i Bassman nie są ukończone.

## Następny etap
Zdobyć model TLE2074, potwierdzić jego zewnętrzną kolejność pinów i zgodność ngspice. Zachować bazowy idealny deck bez zmian. Następnie podmieniać stopnie i porównać wariant 5 vs 6 układów. Każdy zamknięty etap otrzymuje własny punkt przywracania.


## Doprecyzowanie wariantu 5 vs 6 obudów
Przy 6 obudowach (3 na Twin, 3 na Bassman) fizycznie obecnych będzie 24 kanały. Cztery niewykorzystane kanały nie mogą pozostać z wejściami wiszącymi; trzeba je poprawnie wyciszyć/zamknąć w stabilnym układzie, a ich prąd spoczynkowy nadal płynie.
- 5 obudów / 20 aktywnych kanałów: 32.5 mA typ., około 0.780 W przy 24 V między szynami.
- 6 obudów / 24 zasilane kanały: 39.0 mA typ., około 0.936 W.
To kolejny argument kosztowo-zasilający za pięcioma układami, jeśli test audio pozwoli.

Uwaga walidacyjna: pięciopinowy model TLE2074 jest modelem pojedynczego kanału. Nie modeluje sprzężeń wewnątrz fizycznej poczwórnej obudowy. Test 5-vs-6 może więc zweryfikować wspólną impedancję zasilania i interakcję zewnętrznych połączeń, ale nie może samodzielnie udowodnić przesłuchu die-to-die. Brak danych kanał-separacji w użytym makromodelu nie może być traktowany jako dowód braku przesłuchu. Jeśli nie będzie wystarczających danych producenta lub pomiarów, wariant 6 pozostaje bezpieczniejszym układem fizycznym.
