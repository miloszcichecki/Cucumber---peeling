# RESTORE POINT R2.3 — pinout PDIP-14 i alternatywna ścieżka modelu TLE2074

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Parent HEAD przed tym punktem: 0cc47ab658d872aa9342536a557b320d38938094
Poprzedni checkpoint: RESTORE_POINT_R2.2_2026-12-06.md

## Zmiana w tym etapie
- Zweryfikowano fizyczny pinout TLE2074IN N/PDIP-14 na podstawie aktualnego TI SLOS181D Rev. D, Fig. 5-4.
- Rozdzielono wyprowadzenia PDIP-14 od SOIC DW-16; warianty mają różne obudowy i pinout.
- Zidentyfikowano historyczny pięcioterminalowy Boyle macromodel z dokumentacji TI i jego kolejność: IN+, IN−, VCC+, VCC−, OUT.
- Opracowano ścieżkę kontynuacji bez konieczności pobierania przez użytkownika ZIP SLOJ114.

## Decyzje
- Docelowy układ do dalszej walidacji nadal TLE2074IN PDIP-14, warunkowo.
- Model pięciopinowy może być użyty tylko jako model pojedynczego kanału, po teście zgodności składni ngspice i sanity-checku.
- Nie wolno przypisywać mu właściwości czterokanałowej obudowy ani uznawać braku przesłuchu za PASS.
- Bazowy idealny deck R0.3 pozostaje niezmieniony.
- Nie zmieniono liczby stopni ani architektury torów Twin/Bassman.

## Otwarte
- Wprowadzenie i uruchomienie historycznego modelu jednokanałowego w ngspice.
- Porównanie AC/OP/transient idealnego decku z modelami rzeczywistych kanałów.
- Headroom, THD, stabilność, noise, obciążenie pojemnościowe, tolerancje i zasilanie.
- Wariant 5 vs 6 obudów i przesłuchy pomiędzy modułami.
- Pełna walidacja elektroakustyczna obu symulatorów.

## Źródła
- TI SLOS181D Rev. D: https://www.ti.com/lit/ds/symlink/tle2074.pdf
- TI TLE2074: https://www.ti.com/product/TLE2074
- Historyczny Boyle model: https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/08/C2060819.pdf

Status projektu po R2.3: dwa moduły nadal NIE są ukończone. To punkt przywracania etapu dokumentacji pinoutu i przygotowania modelu, nie punkt finalnego projektu.
