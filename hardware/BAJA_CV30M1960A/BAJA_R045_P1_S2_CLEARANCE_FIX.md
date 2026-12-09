# BAJA R045 — korekta rozmieszczenia złączy P1/S2/P2

Data: 2026-12-09

## Korekta po pierwszym DRC

Pierwsza próba usunięcia kolizji P1/S2 przez przesunięcie P1 na (88, 121) mm była błędna: P1 wszedł w obszar P2. DRC z przebiegu #38 wykazał:
- zwarcia LEVEL_TOP ↔ MID_IN oraz LEVEL_WIPER ↔ MID_IN,
- kolizje apertur maski P1/P2,
- otwory P1/P2 nachodzące na siebie.

## Poprawka

- S2 pozostaje w punkcie bazowym (72, 121) mm.
- P2 pozostaje w punkcie bazowym (85, 121) mm.
- P1 ustawiono na (62, 121) mm.
- Zachowano oryginalne numery padów i przypisania sieci P1/S2/P2.
- Usunięto prefiks nieistniejącej biblioteki footprintów `BAJA:` z nazw footprintów osadzonych w PCB, aby KiCad nie zgłaszał fałszywych ostrzeżeń o brakującej bibliotece.

## Walidacja

- Poprawka PCB: commit `1afecf98aa13e6cb7532fabacd74c6f9011c47d6`.
- Ponowny routing i DRC: GitHub Actions run #40, ID `48420703859`.
- Wynik tego przebiegu musi potwierdzić brak zwarć P1/S2/P2, brak niepodłączonych padów oraz brak naruszeń reguł produkcyjnych.
- Do czasu czystego DRC plik pozostaje kandydatem, nie jest zatwierdzony do produkcji.
