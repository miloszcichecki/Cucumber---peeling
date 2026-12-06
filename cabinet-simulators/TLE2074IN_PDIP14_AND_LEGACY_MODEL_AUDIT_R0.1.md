# TLE2074IN — pinout obudowy PDIP-14 i mapa modelu jednokanałowego R0.1

Data: 2026-12-06
Branch: `cab-fender-twin-bassman`
Układ: TLE2074IN, obudowa N / PDIP-14.

## 1. Potwierdzony pinout fizyczny

Na podstawie TI datasheet SLOS181D, Rev. D, styczeń 2026, Fig. 5-4 (top view). Pin 1 przy wycięciu, numeracja przeciwnie do ruchu wskazówek zegara.

| Pin PDIP-14 | Funkcja |
|---:|---|
| 1 | 1OUT |
| 2 | 1IN− |
| 3 | 1IN+ |
| 4 | VCC+ |
| 5 | 2IN+ |
| 6 | 2IN− |
| 7 | 2OUT |
| 8 | 3OUT |
| 9 | 3IN− |
| 10 | 3IN+ |
| 11 | VCC− |
| 12 | 4IN+ |
| 13 | 4IN− |
| 14 | 4OUT |

Uwaga: wariant SOIC DW ma 16 pinów i inne wyprowadzenia (w tym dwa NC). Nie wolno przenosić pinoutu DW na PDIP N.

## 2. Mapa historycznego makromodelu jednokanałowego

TI publikuje w dokumentacji rodziny TLE207x starszy Boyle macromodel:
`.SUBCKT TLE2074 1 2 3 4 5`.
Na podstawie rysunku modelu i połączeń:
- 1 = IN+
- 2 = IN−
- 3 = VCC+
- 4 = VCC−
- 5 = OUT

To pięć terminali JEDNEGO wzmacniacza operacyjnego, nie pinout fizycznego układu quad PDIP-14. W netliście instancja kanału wymaga mapowania do wyprowadzeń odpowiedniego wzmacniacza (A/B/C/D) z tabeli powyżej.

Model ma elementy wewnętrzne JFET/diody, źródła zależne i ograniczniki. Nie jest modelem die-level czterech kanałów ani modelu przesłuchów pomiędzy kanałami. Nie modeluje wspólnego wewnętrznego sprzężenia termicznego/krzyżowego w jednej obudowie.

## 3. Parametry i ograniczenia projektowe

TI podaje dla TLE2074: 10 MHz GBW typ., 40 V/µs SR typ., 12 nV/√Hz przy 1 kHz typ., 1.625 mA/kanał typ. oraz zakres całkowitego zasilania 4.5–38 V. Dla projektu ±12 V zakres zasilania jest zgodny.

Nie traktować tych typowych parametrów jako gwarantowanych limitów każdego egzemplarza. Dla headroomu obowiązuje ograniczenie wyjścia: typowo ok. 0.8 V od szyny ujemnej i 0.9 V od dodatniej przy warunkach pomiarowych TI; wejściowy common-mode również nie jest symetryczny względem obu szyn. Nie zakładać rail-to-rail.

## 4. Źródła

- TI datasheet SLOS181D, Rev. D: https://www.ti.com/lit/ds/symlink/tle2074.pdf
- TI product page i model SLOJ114.ZIP: https://www.ti.com/product/TLE2074
- Historyczny TI datasheet z Boyle macromodelem, Fig. 72: https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/08/C2060819.pdf

## 5. Status

- Fizyczny pinout PDIP-14: POTWIERDZONY dokumentacją TI.
- Pinout SOIC DW 16-pin: inny; nie dotyczy TLE2074IN.
- Mapa historycznego subcircuitu jednokanałowego: odczytana z dokumentacji TI.
- Model oficjalnego ZIP SLOJ114: nadal niepobrany i nieuruchomiony.
- Historyczny Boyle model: nie został jeszcze przetestowany w ngspice; nie używać wyników z niego jako walidacji układu fizycznego.
- Przesłuchy die-level w quadzie: nadal wymagają danych producenta lub pomiarów.
