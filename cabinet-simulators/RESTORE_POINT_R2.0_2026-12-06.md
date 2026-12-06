# RESTORE POINT R2.0 — korekta budżetu kanałów i kandydaci DIP
Data: 2026-12-06
Branch: cab-fender-twin-bassman
Zakres: wyłącznie pierwsza karta — Twin Reverb 2x12 + Bassman 4x10.
Poprzedni punkt: R1.9 (skorygowany).
Audyt: OPAMP_CHANNEL_AUDIT_R0.1.md

## 1. Korekta R1.9
R1.9 zostało poprawione: liczba kanałów dotyczy tylko dwóch profili na bieżącej karcie. Docelowe osiem profili rozłożone jest po dwa na czterech kartach; pozostałych sześciu profili nie dolicza się do bieżącej karty.

## 2. Zweryfikowany licznik topologii obecnego decku
Zliczenie wszystkich źródeł E-ideal-opamp w CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.3.cir:
- Twin: 10 kanałów (2 LF + splitter + inverter + 4 MFB + summer + LP2).
- Bassman: 10 kanałów (3 LF + inverter + 4 MFB + summer + LP2).
- Bieżąca karta razem: 20 kanałów.
- OPA2134PA jest podwójny: arytmetycznie 10 układów, jeśli zachowamy każdy obecny stopień.
To nie jest jeszcze finalna liczba BOM. Redukcja stopni wymaga ponownego sprawdzenia obciążenia i transferu.

## 3. Porównanie DIP, realnych kandydatów

| Układ | Kanały / obudowa | GBW typ. | Slew typ. | Szum 1 kHz typ. | Zasilanie | Model TI |
|---|---:|---:|---:|---:|---|---|
| OPA2134PA | 2 / PDIP-8 | 8 MHz | 20 V/µs | 8 nV/√Hz | 5–36 V całkowite | OPAx134 PSpice Rev.F SBOM042F |
| TL074CP (classic) | 4 / PDIP-14 | 3 MHz | 13 V/µs | 37 nV/√Hz | 7–30 V całkowite | TL074/A/B PSpice SLOJ068 |

Przy obecnych 20 kanałach:
- OPA2134PA: 10 × PDIP-8.
- TL074CP: 5 × PDIP-14.
To są wyłącznie arytmetyczne liczby obudów przy niezmienionej topologii.

## 4. Ocena wstępna
OPA2134PA ma lepsze parametry szumowe i większe GBW; jest pierwszym kandydatem jakościowym.
TL074CP jest realną alternatywą czterokanałową w DIP-14, która może zmniejszyć liczbę podstawek z 10 do 5. Jego GBW 3 MHz daje stosunek do najwyższej częstotliwości PEQ 6 kHz równy 500:1, ale samo to nie dowodzi stabilności MFB o wysokim Q.
Uwaga: TL074H ma lepsze parametry, ale TI pokazuje dla niego wyłącznie obudowy SMD; nie wybierać TL074H dla montażu bez SMD. Wariant do testu DIP to klasyczny TL074CP/PDIP-14.

## 5. Obliczenie wstępnego zapasu szybkości narastania
Dla sinusoidy 2.56 Vpk przy 10 kHz (górny poziom stresowy wynikający z idealnego modelu Twin w notatce syntezy; nadal warunkowy, nie jest zatwierdzonym kontraktem wejściowym):
SR wymagany = 2π f Vpk = 0.161 V/µs.
- TL074 13 V/µs: ok. 80.7× zapasu.
- OPA2134 20 V/µs: ok. 124× zapasu.
Dla 2.56 Vpk przy 20 kHz: 0.322 V/µs; odpowiednio ok. 40.4× i 62.1×.
To sprawdza jedynie slew-rate sinusoidy na wyjściu, nie stabilność, THD ani obciążenie pojemnościowe.

## 6. Status i następne bramki
- R1.9 poprawione: PASS.
- Liczba kanałów z decku R0.3: PASS jako odczyt topologii (10 + 10).
- 10 × OPA2134 lub 5 × TL074 to wyłącznie arytmetyka przy zachowaniu wszystkich stopni.
- Modele vendorowe wskazane, ale pliki ZIP nie zostały pobrane, rozpakowane ani sprawdzone.
- .SUBCKT/pin-order, zgodność ngspice, OP/AC/transient, stability, clipping, load, noise/THD, tolerance corners: OPEN.
- Nie zatwierdzać jeszcze konkretnego wzmacniacza ani BOM.
- Nie rozpoczynać buforów selektora ani kolejnych kart.

## Źródła
- TI OPA2134: https://www.ti.com/product/OPA2134
- TI TL074: https://www.ti.com/product/TL074
- TI TL074 datasheet: https://www.ti.com/lit/ds/symlink/tl074.pdf
- Channel count details: OPAMP_CHANNEL_AUDIT_R0.1.md
