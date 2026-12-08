# RESTORE POINT R1.9 — wybór wzmacniacza w obudowie przewlekanej
Data: 2026-12-06
Branch: cab-fender-twin-bassman
Bazowy HEAD przed zmianą: 06db2754f8b9d1f931b98118662bb3ae52a6f5ff

## Decyzja konstrukcyjna
OPA1679 w SOIC-14 przestaje być kandydatem do bezpośredniego montażu na płytce. Użytkownik nie lutuje SMD i wymaga elementów, które można włożyć do zwykłych podstawek DIP.

Nowy główny kandydat do walidacji: **Texas Instruments OPA2134PA (PDIP-8, Through Hole)**.
- 2 wzmacniacze operacyjne w jednym układzie.
- GBW typ. 8 MHz.
- Slew rate typ. 20 V/µs.
- Szum napięciowy typ. 8 nV/√Hz przy 1 kHz.
- Zasilanie całkowite 5–36 V, czyli ±2.5 V do ±18 V; zgodne zakresowo z projektowanym ±12 V.
- Architektura wejścia FET, niski prąd polaryzacji.
- Stabilny przy wzmocnieniu jednostkowym.
- TI podaje szeroki zakres wyjściowy, ale nie rail-to-rail; do budżetu headroom przyjmować minimum 1 V marginesu od szyn zgodnie z opisem katalogowym i zweryfikować dla obciążenia w konkretnym układzie.
- Oficjalny model rodziny OPAx134: PSpice Rev. F, SBOM042F.ZIP (30 KB); TI podaje także TINA-TI SPICE model SBOM264F.ZIP (11 KB).

## Uzasadnienie
OPA2134PA spełnia najważniejszy wymóg montażowy: PDIP-8, rozstaw 2.54 mm, zwykła podstawka DIP-8. Nie wymaga adaptera SMD.
W odróżnieniu od OPA4134, który jest poczwórny, ale dostępny w SOIC-14, OPA2134 jest dostępny w PDIP-8.
OPA2134 ma mniejsze GBW niż OPA1679 (8 MHz vs 16 MHz), ale nadal jest wielokrotnie szybszy od częstotliwości roboczych filtrów kabinetowych (najwyższe korekcje w obecnym projekcie są w okolicy kilku kHz). To jest uzasadnienie do testów, nie dowód stabilności filtrów o wysokim Q.

## Wstępny wpływ na architekturę
Dotychczasowe idealne modele VCVS pozostają punktem odniesienia i nie są zmieniane.
Audyt istniejącego decku R0.3 wykazał 20 kanałów idealnych wzmacniaczy dla DWÓCH profili na BIEŻĄCEJ karcie: 10 dla Twin i 10 dla Bassman. Nie jest to liczba dla wszystkich ośmiu profili projektu. Przy zachowaniu obecnej topologii i użyciu podwójnego OPA2134PA oznacza to arytmetycznie 10 układów DIP-8 na tę jedną kartę. Jest to wyłącznie liczba wynikająca z obecnej topologii idealnej; nie jest zatwierdzonym BOM. Należy jeszcze sprawdzić, czy stopnie można zredukować lub współdzielić bez pogorszenia niezależności, impedancji i odpowiedzi obu filtrów.
Zasilanie ±12 V mieści się w dopuszczonym zakresie zasilania OPA2134.
Nie projektować buforów, selektora ani dodatkowej architektury poza dwoma modułami kolumn.

## Warunki zamknięcia walidacji OPA2134
1. Pobrać oficjalny model TI OPAx134 (SBOM042F lub SBOM264F) i zachować oryginalny plik źródłowy.
2. Odczytać rzeczywistą linię .SUBCKT i ustalić kolejność pinów modelu; nie zakładać jej na podstawie fizycznego pinoutu PDIP.
3. Uruchomić testy modelu w używanym silniku ngspice: punkt pracy, AC, transient, obciążenie i odzyskiwanie po przesterowaniu.
4. Podmienić idealne VCVS na OPA2134 etapami, osobno Twin i Bassman.
5. Zweryfikować stabilność, margines pasma, slew rate, clipping/headroom, tolerancje RC i temperaturę.
6. Dopiero po PASS zatwierdzić OPA2134PA jako element BOM/PCB.

## Status
- OPA2134PA PDIP-8 jako kandydat do walidacji: WYBRANY.
- Oficjalna dostępność modelu TI: POTWIERDZONA NA STRONIE TI; plik modelu nie został jeszcze pobrany ani zaimportowany.
- Model .SUBCKT / kolejność pinów: OTWARTE.
- Walidacja ngspice: OTWARTE.
- Stabilność rzeczywistych filtrów i marginesy: OTWARTE.
- Audyt topologii bieżącej karty: 10 kanałów Twin + 10 kanałów Bassman = 20 kanałów idealnych; 10 × OPA2134PA tylko jeśli topologia pozostanie bez zmian. Optymalizacja liczby stopni: OTWARTA.
- Pozostałe 6 profili na przyszłych kartach nie są wliczane do tej liczby.
- Oba symulatory kolumn: NIE SĄ JESZCZE ZAMKNIĘTE.

## Źródła
- TI OPA2134 product page: https://www.ti.com/product/OPA2134
- TI OPAx134 datasheet: https://www.ti.com/lit/ds/symlink/opa2134.pdf
- TI official PSpice model listed as SBOM042F.ZIP (Rev. F) and TINA-TI SPICE model SBOM264F.ZIP.
- Mouser Polska OPA2134PA listing, PDIP-8: https://www.mouser.pl/pl/ProductDetail/Texas-Instruments/OPA2134PA
- Mouser product listing indicates OPA2134PA PDIP-8 and current stock display; stock/price must be rechecked before BOM procurement.

## Następny etap
Zdobyć i rozpakować autentyczny model TI OPAx134, odczytać .SUBCKT, wykonać test jednostkowy w ngspice i utworzyć kolejny punkt przywracania po uzyskaniu PASS/FAIL.


## Korekta po uwadze użytkownika
Projekt docelowy ma łącznie osiem profili kolumn, po dwa na każdej z czterech kart. Obecna gałąź i obecne obliczenia dotyczą wyłącznie pierwszej karty z dwoma profilami (Twin + Bassman). Liczby kanałów nie mnoży się przez osiem. Szczegółowy audyt liczenia stopni znajduje się w `OPAMP_CHANNEL_AUDIT_R0.1.md`.
