# RESTORE POINT R2.8 — TLE2074 model smoke-test PASS i kosztorys aktywnych

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R2.7_2026-12-06.md
Successful CI run: 47709980732
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47709980732
Successful run commit: 2d75911c9ffe942881d915ffb842e859f8ce6f34

## Osiągnięty wynik
- Ngspice 45.2 uruchomił historyczny Boyle macro-model TLE2074.
- Wariant FB=5.607E6 daje unity follower: gain około 0.999985 przy 1 kHz (oba testowane kierunki pinów dawały moduł bliski 1).
- Wariant FB=5.607E-6 daje gain około 0.000334 i jest odrzucony.
- Główny plik `TLE2074_LEGACY_BOYLE_SINGLE_CHANNEL_R0.1.lib` zawiera wariant E6.
- Osobny smoke test z AC i transient zakończył się PASS.
- Bazowe testy driver array i LF filtrów przeszły.
- Pełny idealny PEQ R0.3 oraz dense ideal-network LF validation przeszły w tym samym CI run.

## Ważne ograniczenia
- Test dotyczy jednego kanału. Nie dowodzi przesłuchu die-level w quadzie.
- Dotychczasowy test porównywał moduł wzmocnienia, więc nie rozstrzyga jeszcze jednoznacznie polaryzacji/ kolejności wejść subcircuitu; signed/real response test jest uruchomiony osobno.
- Nie wykonano jeszcze AC/THD/noise/stability/overload testów wszystkich rzeczywistych stopni PEQ.
- PEQ R0.3 nadal jest idealnym VCVS baseline, a nie pełnym układem z TLE2074.
- Nie wolno uznać dwóch symulatorów za ukończone.

## Koszty
- Wstępny koszt TLE2074IN: 5 szt. = 21.301 EUR brutto; 6 szt. = 25.5612 EUR brutto według DigiKey DE.
- OPA2134PA: 10 szt. = ok. 410.45 PLN brutto według DigiKey PL.
- TL074CN: 5 szt. = ok. 20 PLN brutto, ale nie jest zatwierdzonym zamiennikiem jakościowym.
- Kwoty bez wysyłki, podstawek, pasywów, zasilania, PCB i mechaniki.
- Aktualny kosztorys: `CAB_FENDER_OPAMP_COST_AUDIT_R0.1.md`.

## Następny etap
1. Odczytać wynik signed-response testu i potwierdzić pin order.
2. Przeprowadzić AC/OP/transient per-stopień dla TLE2074.
3. Dodać realne modele do oddzielnych kopii testowych bloków, pozostawiając R0.3 bez zmian.
4. Sprawdzić 5 vs 6 obudów pod kątem wspólnych szyn i package crosstalk; model single-channel nie może rozstrzygnąć przesłuchu.
5. Uzupełnić pełny kosztorys komponentów i koszt płytki.

Status: model single-channel basic smoke test PASS; rzeczywista walidacja całej karty nadal otwarta.
