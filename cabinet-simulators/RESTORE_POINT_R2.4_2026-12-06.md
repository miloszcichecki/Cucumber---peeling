# RESTORE POINT R2.4 — integracja testu historycznego modelu TLE2074 w CI

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Commit bazowy etapu: d50fef49d37b26adbcd1e37dc73c18c56a783cf3
Poprzedni checkpoint: RESTORE_POINT_R2.3_2026-12-06.md

## Zapisane pliki
- `cabinet-simulators/TLE2074_LEGACY_BOYLE_SINGLE_CHANNEL_R0.1.lib` — transkrypcja historycznego modelu Boyle'a pojedynczego kanału z dokumentacji TI.
- `cabinet-simulators/TLE2074_LEGACY_BOYLE_SMOKE_TEST_R0.1.cir` — test wtórnika na ±12 V, AC i transient.
- `cabinet-simulators/validate_tle2074_legacy_smoke_r01.py` — automatyczny checker podstawowego zachowania.
- `.github/workflows/cab-fender-ngspice.yml` — dodany krok uruchamiający smoke test przed idealnym PEQ R0.3.

## Ważne ograniczenia
- Model źródłowy jest historycznym pięciopinowym modelem jednego kanału, a nie modelem quad-PDIP.
- Test ma dopiero potwierdzić, czy składnia modelu działa w ngspice oraz czy podstawowy wtórnik zachowuje się poprawnie.
- W chwili utworzenia punktu workflow run 47709409514 był w toku; brak jeszcze wyniku PASS/FAIL dla nowego kroku.
- Nie oznaczać modelu jako zweryfikowanego, dopóki workflow nie zakończy się sukcesem i nie zostaną przejrzane logi.
- Brak w tym modelu die-level przesłuchów między kanałami.
- Idealny deck CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.3.cir nie został zmieniony.

## Przywrócenie
Aby wrócić do poprzedniego, stabilnego etapu, użyć checkpointu R2.3. Ten punkt R2.4 zachowuje nową ścieżkę testową do dalszej diagnostyki.

## Status całego projektu
Twin 2x12 i Bassman 4x10 nadal nie są ukończone. Nie wykonano jeszcze walidacji całego toru z rzeczywistymi modelami wzmacniaczy operacyjnych.
