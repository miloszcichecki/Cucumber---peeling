# RESTORE POINT R2.1 — preferowany quad DIP i redukcja liczby obudów
Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: R2.0
Engineering note: OPAMP_DIP_QUAD_CANDIDATE_AUDIT_R0.2.md

## Zakres
Wyłącznie karta nr 1: Fender Twin Reverb 2x12 i Tweed Bassman 4x10. Pozostałe sześć profili / trzy karty poza bieżącymi obliczeniami.

## Korekta strategii
Priorytet: jakość audio. Nie usuwać potrzebnego stopnia dla oszczędności. Redukować liczbę obudów przez stosowanie poczwórnych wzmacniaczy DIP-14, jeśli przejdą walidację.

## Nowy kandydat wiodący
TI TLE2074IN, quad JFET, PDIP-14:
- 4 kanały na układ.
- GBW typ. 10 MHz.
- Slew rate typ. 40 V/us.
- Noise 12 nV/√Hz typ. (product detail; dokładne warunki i warianty sprawdzić w datasheet).
- Zasilanie całkowite 4.5–38 V; zakres ±12 V mieści się w nim.
- Typowy pobór prądu 1.625 mA/kanał.
- TI ACTIVE; dostępny PDIP-14.
- TI podaje oficjalny model PSpice TLE2074/TLE2074A, SLOJ114.ZIP. Model nie został jeszcze pobrany/rozpakowany; kolejność pinów i zgodność ngspice pozostają OPEN.

## Liczba obudów — tylko arytmetyka topologii
Aktualny idealny deck: Twin 10 kanałów + Bassman 10 kanałów = 20 kanałów.
- OPA2134PA (dual): 10 obudów.
- TLE2074IN (quad): 5 obudów przy łącznym pakowaniu kanałów.
- Wariant zachowawczy dla izolacji modułów: 3 układy dla Twin + 3 dla Bassman = 6 obudów.
- Wariant docelowy minimalnego kosztu: 5 układów, w tym jedna obudowa ma po 2 kanały Twin i Bassman. Wolno go zatwierdzić dopiero po teście przesłuchów i sprzężeń przez wspólne zasilanie. Jeśli wynik audio gorszy, pozostaje 6 układów.

## Wstępne obliczenia
Dla warunkowego poziomu 2.56 Vpk:
- SR @ 10 kHz = 0.16085 V/us; nominalny zapas TLE2074 = 248.7×.
- SR @ 20 kHz = 0.32170 V/us; nominalny zapas = 124.3×.
To nie zastępuje testu THD, stability, headroom i overload recovery.

Prąd spoczynkowy: 20 × 1.625 mA = 32.5 mA. Szacowana moc spoczynkowa przy ±12 V: 24 V × 32.5 mA = 0.780 W łącznie. Do ponownego sprawdzenia po realnym modelu i thermal design.

## Kandydaci odrzucone / rezerwowe
- TL074CP: PDIP-14, ale 3 MHz i 37 nV/√Hz — gorszy kompromis audio.
- MC33079N: bardzo dobre audio quad DIP, lecz DIP order code listed obsolete; active ST offerings surfaced only in SO-14. Nie wybierać dla seryjnej, serwisowalnej płytki.
- OPA2134PA: zachować jako lepszy szumowo dual DIP fallback, jeśli TLE2074 nie przejdzie testów audio.
- OPA4134: tylko SOIC-14, odpada ze względu na montaż.

## Status
- Kanały idealnej topologii: 20, audyt wykonany.
- TLE2074IN jako wiodący kandydat do testów: WYBRANY WARUNKOWO.
- Pięć obudów: cel optymalizacji, nie final BOM.
- Sześć obudów: bezpieczniejsza alternatywa separacji modułów.
- Model TI pobrany/uruchomiony: NIE.
- Pin order, OP/AC/transient, stability, crosstalk, noise/THD, clipping, tolerance corners: OPEN.
- Twin i Bassman: NIEZAMKNIĘTE.

## Następny etap
Uzyskać oficjalny model SLOJ114.ZIP, odczytać .SUBCKT i przetestować go. Potem podmieniać idealne stopnie etapami. Każdy etap z osobnym punktem kontrolnym. Nie projektować buforów ani selektora.
