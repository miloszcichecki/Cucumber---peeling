# BAJA R045 — poprawka kolizji P1/S2

Data: 2026-12-09

## Zmiana
- W raporcie poprzedniego routingu DRC wykazał kolizję footprintów S2 i P1.
- S2 pozostaje w punkcie bazowym (72, 121) mm.
- P1 przesunięto z (70, 121) mm na (88, 121) mm.
- Rozstaw baz obu złączy wynosi teraz 16 mm; footprinty 3-pin nie nakładają się geometrycznie.
- Przypisania sieci i numery padów P1/S2 nie zostały zmienione.

## Walidacja
- Zapisano zmianę jako commit 1a7512862e461fd5e7946ee1e0a601c6f7a0b284.
- Nowy przebieg GitHub Actions: 48415382307.
- Po zakończeniu ponownie sprawdzić DRC: kolizje footprintów, zwarcia, unconnected items, maskę i odstępy otworów.
- Przesunięcie usuwa tylko stwierdzoną kolizję mechaniczną; nie potwierdza jeszcze elektrycznej poprawności całej płytki.
