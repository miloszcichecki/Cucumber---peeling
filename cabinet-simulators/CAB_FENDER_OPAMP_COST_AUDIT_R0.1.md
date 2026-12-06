# AUDYT KOSZTÓW — obsada wzmacniaczy operacyjnych CAB FENDER R0.1

Data wyceny: 2026-12-06
Waluta: PLN, ceny detaliczne w Polsce, VAT 23% tam gdzie sprzedawca pokazuje ceny brutto.
Zakres: wyłącznie 20 kanałów aktywnych w dwóch modułach Twin 2x12 + Bassman 4x10. Bez buforów/selekcji, złączy, PCB, obudowy, wysyłki i pasywów.

## 1. Porównanie kosztu obsady 20 kanałów

| Kandydat | Kanały / obudowę | Liczba obudów | Cena jednostkowa brutto | Koszt brutto obsady | Status |
|---|---:|---:|---:|---:|---|
| TLE2074IN PDIP-14 | 4 | 5 | 21,61 zł | 108,06 zł | preferowany jakościowo/kosztowo; dostępność i cena DigiKey PL |
| TLE2074IN PDIP-14, osobne grupy modułów | 4 | 6 | 21,61 zł | 129,67 zł | wariant ostrożniejszy, 4 wolne kanały |
| OPA2134PA PDIP-8 | 2 | 10 | 41,05 zł | 410,45 zł | audio fallback, koszt wysoki |
| TL074CN PDIP-14 | 4 | 5 | 4,00 zł | 20,00 zł | tani benchmark, nie zatwierdzony jakościowo |

Źródła:
- TLE2074IN DigiKey PL: 17,57 zł netto / 21,6111 zł brutto przy 1 szt.; stan pokazany 334 szt. https://www.digikey.pl/en/products/detail/texas-instruments/TLE2074AIN/1676874 (uwaga: ta strona jest wariantem AIN, a nie IN; bazowy IN ma osobną stronę DigiKey z ceną w EUR, więc przed BOM należy potwierdzić dokładny sufiks i cenę końcową).
- TLE2074IN DigiKey DE: 3,58 EUR netto / 4,2602 EUR brutto przy 1 szt., 915 szt. https://www.digikey.de/en/products/detail/texas-instruments/TLE2074IN/380927
- OPA2134PA DigiKey PL: 33,37 zł netto / 41,0451 zł brutto przy 1 szt., 2342 szt. https://www.digikey.pl/en/products/detail/texas-instruments/OPA2134PA/254686
- TL074CN sklep polski, 4,00 zł brutto; strona pokazuje produkt TI DIP14: https://www.podzespoly-elektroniczne.pl/produkt/c570c225d1-UK%C5%81-TL074CN%3BTI%3BDIP14%3BWzmacniacz-operacyjny%3BRoHS

Ceny są migawką rynkową, nie ofertą ani gwarancją dostępności. Warianty sufiksów (TLE2074IN vs TLE2074AIN) nie mogą być zamieniane w BOM bez sprawdzenia grade'u, temperatury i modelu.

## 2. Wniosek ekonomiczny

- 5× TLE2074IN: ok. 108 zł brutto przy cenie DigiKey DE przeliczonej na PLN będzie zależne od kursu, a nie 108 zł dokładnie; do BOM przyjąć cenę z lokalnego koszyka. Przy cenie PL dla AIN 21,61 zł brutto orientacyjny koszt pięciu sztuk to 108,06 zł.
- 6× TLE2074IN: orientacyjnie 129,67 zł brutto.
- 10× OPA2134PA: 410,45 zł brutto.
- 5× TL074CN: ok. 20 zł brutto, ale niższe GBW, SR i wyższy szum oznaczają ryzyko pogorszenia realizacji filtrów i jakości audio; nie uznajemy go za równoważny zamiennik bez ponownego testu.

Ekonomicznie TLE2074 jest obecnie najbardziej obiecującym kompromisem. OPA2134 należy traktować jako rezerwę dla krytycznych stopni, jeśli pomiary/analiza wykażą potrzebę, a nie jako automatyczną obsadę wszystkich 20 kanałów.

## 3. Ważna korekta budżetu prądowego

TI product page podaje typowy Iq 1,625 mA/kanał; przy 20 kanałach daje to 32,5 mA, przy 24 kanałach (6 quadów) 39 mA. Jednocześnie listingi dystrybutorów i tabele starszych datasheetów mogą używać innych warunków/kolumn pomiarowych. Budżet zasilania nie może być zamknięty na podstawie samego parametru typowego. Przed finalnym projektem należy potwierdzić maksymalny prąd na kanał/układ w aktualnym datasheet dla wybranej wersji TLE2074IN/AIN i warunków ±12 V, a następnie dodać margines.

## 4. Koszty nieuwzględnione — wymagają BOM

- 20–24 podstawki DIP-14/DIP-8 nie są potrzebne; przy 5 lub 6 quadach: 5/6 podstawek DIP-14. Cena zależy od jakości styku i producenta.
- Pasywy THT: rezystory 1%, kondensatory foliowe/C0G i elektrolityczne; ich koszt zależy od finalnych wartości i liczby pozycji BOM.
- Zasilanie ±12 V: regulator/filtracja/zabezpieczenia i zasilacz zewnętrzny lub moduł wejściowy; nie wyceniać bez zamkniętego budżetu prądowego.
- PCB, złącza, mechanika i montaż.
- Wysyłka i minimalna wartość zamówienia mogą zmienić koszt całkowity bardziej niż różnica ceny jednego układu.

## 5. Reguła wyboru

Nie wybierać najtańszego elementu wyłącznie na podstawie ceny sztuki. Wymagane PASS: szum całego toru, headroom, THD/transient, stabilność, zakres common-mode, obciążenie i tolerancje. Koszt optymalizować dopiero na poziomie pełnej obsady i zamówienia, z uwzględnieniem dostępności w jednym lub dwóch polskich sklepach.
