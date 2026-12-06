# RESTORE POINT R2.6 — kosztorys wstępny układów aktywnych i korekta statusu modelu

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Parent: d3a6d763dc26bdb28846eafa819c6d354df86061
Previous: RESTORE_POINT_R2.5_2026-12-06.md

## Nowy plik
- `cabinet-simulators/CAB_FENDER_OPAMP_COST_AUDIT_R0.1.md`

## Wyniki wstępnego porównania cen (PLN brutto, stan stron w dniu 2026-12-06)
- TLE2074 quad PDIP: 5 szt. — około 108 zł przy przyjętej cenie 21,61 zł/szt.; 6 szt. — około 130 zł.
- OPA2134 dual PDIP: 10 szt. — około 410 zł.
- TL074 quad PDIP: 5 szt. — około 20 zł, ale nie jest zatwierdzonym zamiennikiem jakościowym.
- Kwoty nie obejmują podstawek, pasywów, zasilania, PCB, wysyłki i mechaniki.
- Dokładny sufiks TLE2074IN vs TLE2074AIN trzeba potwierdzić przed BOM; nie zakładać, że ceny/grade są identyczne.

## Krytyczna uwaga modelowa
- Pierwszy smoke test modelu historycznego TLE2074 załadował subcircuit, ale wtórnik nie miał prawidłowego wzmocnienia: około 0,000334 przy 1 kHz.
- W późniejszej transkrypcji modelu znaleziono sprzeczne OCR źródła dla współczynnika FB (5.607E-6 kontra 5.607E6). Nie wolno uznać zmiany na E6 za potwierdzoną tylko na podstawie OCR ani uznać modelu za działający.
- Ostatni dostępny run 47709409514 był wykonany na wcześniejszym commicie d50fef49, a nie na późniejszych poprawkach. Model wymaga dalszego audytu z oryginalnym źródłem TI; do czasu poprawnego smoke testu nie wolno go podłączać do PEQ.
- Bazowy idealny deck R0.3 pozostaje niezmieniony.

## Decyzja kosztowa
TLE2074IN pozostaje kandydatem do walidacji ze względu na cztery kanały w DIP14 i niższy koszt całkowity. Nie jest jeszcze zatwierdzonym BOM. OPA2134 pozostaje droższym fallbackiem, TL074 jedynie ekonomicznym punktem odniesienia do testów.

## Otwarte
1. Rozstrzygnąć dokładny współczynnik FB z wiarygodnej kopii oryginalnego TI modelu (nie z niejednoznacznego OCR).
2. Uruchomić ponownie smoke test na ngspice 45.x i odczytać wszystkie pomiary.
3. Dokończyć AC/OP/transient/THD i testy obciążenia dla poszczególnych stopni.
4. Zamknąć budżet prądowy ±12 V z datasheet i worst-case.
5. Rozszerzyć kosztorys o pełny BOM, z podstawkami, pasywami, zasilaniem, PCB i wysyłką.

Status: kosztorys wstępny zapisany; dwa moduły nadal nieukończone.
