# RESTORE POINT R2.9 — walidacja współczynnika TLE2074 i podpisanej odpowiedzi

Date: 2026-12-06
Branch: cab-fender-twin-bassman
HEAD at checkpoint creation: f705dc513ae476afc3e13b374449c0beacb21a09
Previous checkpoint: RESTORE_POINT_R2.8_2026-12-06.md

## Zapisane postępy
- Wariant historycznego modelu Boyle'a TLE2074 z FB=5.607E6 przechodzi podstawowy test wtórnika w ngspice 45.2: gain około 0.999985 @1kHz; transient około ±1V przy wejściu ±1V.
- Wariant FB=5.607E-6 nie przechodzi: gain około 0.000334 @1kHz.
- Pełny idealny baseline R0.3 oraz LF network przeszły walidację w CI run 47709980732.
- Kosztorys aktywnych układów zapisany w `CAB_FENDER_OPAMP_COST_AUDIT_R0.1.md`.
- Ceny TLE2074IN, OPA2134PA i TL074CN zestawione z polskich/europejskich listingów; kwoty nie obejmują całego BOM.

## Test podpisanej odpowiedzi — stan
- Dodano wektorowy test realnej części odpowiedzi AC, aby rozstrzygnąć polaryzację pinów subcircuitu.
- Pierwsza składnia `meas ac ... FIND real(v(...))` nie była akceptowana przez ngspice; zastąpiono ją jawnymi wektorami `let A_RE = real(v(OUTA))` i pomiarem tych wektorów.
- Checker został poprawiony, aby wymagać zarówno modułu, jak i realnej części wzmocnienia.
- CI run 47710112034 (commit b840681974ce1a37e8a218a5d467385e23c328f4) jest uruchomiony; nie ma jeszcze odczytanego końcowego wyniku dla signed response.
- Nie oznaczać polaryzacji pinów jako potwierdzonej, dopóki najnowszy test nie zakończy się PASS i nie zostaną odczytane liczby.

## Ograniczenia
- Makromodel jest modelem pojedynczego kanału; nie odwzorowuje przesłuchów die-level w quadzie.
- Brak jeszcze pełnej walidacji szumu, THD, stabilności, headroomu, obciążenia i tolerancji dla każdego stopnia.
- Idealny deck R0.3 pozostaje niezmieniony; nie został zastąpiony modelem TLE2074.
- Twin 2x12 i Bassman 4x10 nie są jeszcze ukończone.

## Koszt — decyzja robocza
- TLE2074IN pozostaje najbardziej obiecującym kompromisem koszt/parametry w DIP-14.
- 5 sztuk obsługuje 20 aktywnych kanałów; 6 sztuk to wariant z rozdzieleniem modułów i czterema zapasowymi kanałami.
- OPA2134PA jest znacznie droższy i pozostaje fallbackiem do krytycznych stopni, jeśli testy pokażą realną potrzebę.
- TL074CN jest tylko tanim punktem odniesienia, nie zatwierdzonym zamiennikiem.

## Następny krok
Odczytać run 47710112034; jeśli realna część działa, zamknąć mapę wejść modelu i rozpocząć testy per-stage. Jeśli nie, rozdzielić problem modelu od funkcji ngspice i nie podłączać go do torów PEQ.
