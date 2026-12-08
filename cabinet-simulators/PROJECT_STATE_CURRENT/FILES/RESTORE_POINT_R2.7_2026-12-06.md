# RESTORE POINT R2.7 — korekta wyceny TLE2074IN i rozdzielenie walut

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R2.6_2026-12-06.md
Previous commit before this correction: 8424e6be886b8975da2902bd3a8edcee5b051308
Cost audit correction commit: 5844074309d73be67e9dfec097f2beb11019ed9c

## Korekta
W pierwszej wersji tabeli kosztowej wykorzystano listing DigiKey PL dla TLE2074AIN jako proxy dla TLE2074IN. To nie jest poprawne do finalnego kosztorysu, bo sufiks AIN i IN to odrębne warianty.

Zaktualizowany audyt:
- TLE2074IN: DigiKey DE 3.58 EUR netto / 4.2602 EUR brutto za sztukę.
- 5 szt.: 21.301 EUR brutto.
- 6 szt.: 25.5612 EUR brutto.
- Nie przeliczono na PLN, ponieważ kurs i przewalutowanie zależą od momentu zakupu.
- OPA2134PA: 41.0451 PLN brutto/szt. w DigiKey PL; 10 szt. = 410.451 PLN.
- TL074CN: 4.00 PLN brutto/szt. w polskim sklepie; 5 szt. = 20 PLN. Tylko punkt odniesienia kosztowego, nie zatwierdzony zamiennik.

## Status techniczny
- Kosztorys dotyczy 20 aktywnych kanałów z idealnej architektury R0.3.
- 5 quadów TLE2074 jest matematycznym minimum liczby obudów; 6 daje rozdział modułów na osobne grupy i 4 kanały rezerwy.
- Model historyczny TLE2074 nadal NIE przechodzi smoke testu; po zmianie współczynnika FB nie ma jeszcze potwierdzonego runu.
- Współczynnik FB jest niejednoznaczny w odczytach OCR źródeł. Nie używać modelu do oceny torów, dopóki test wtórnika nie przejdzie.
- Idealny deck R0.3 pozostaje nietknięty.

## Źródła cen
- TLE2074IN DigiKey DE: https://www.digikey.de/en/products/detail/texas-instruments/TLE2074IN/380927
- OPA2134PA DigiKey PL: https://www.digikey.pl/en/products/detail/texas-instruments/OPA2134PA/254686
- TL074CN sklep polski: https://www.podzespoly-elektroniczne.pl/produkt/c570c225d1-UK%C5%81-TL074CN%3BTI%3BDIP14%3BWzmacniacz-operacyjny%3BRoHS

Status: punkt przywracania korekty wyceny. Pełny koszt projektu nadal niezamknięty.
