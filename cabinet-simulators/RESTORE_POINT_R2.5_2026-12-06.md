# RESTORE POINT R2.5 — diagnostyka modelu Boyle'a TLE2074 i poprawki

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Latest known branch HEAD at checkpoint preparation: c88a598cbfbddcd8e2ddfb842228cc70d2aba3c6
Previous checkpoint: RESTORE_POINT_R2.4_2026-12-06.md

## Wynik pierwszego uruchomienia CI
Workflow run 47709409514:
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47709409514

- Driver-array: PASS.
- Low-frequency filters R0.4: PASS.
- TLE2074 legacy macro smoke test: FAIL.
- Błąd modelu: wtórnik dał gain_1k = 3.339178e-4, gain_10k = 3.333340e-3, gain_100k = 2.869628e-2. To nie jest poprawne zachowanie wtórnika.
- Log pokazał, że model wczytał się, wykonał OP/AC/transient; awaria nie wynikała z parsera modelu.
- Checker nie odczytał wyników, bo w regexie zapisano podwójnie escapowane \\s; to niezależny błąd checkera.

## Poprawki zapisane po teście
- Współczynnik członu FB modelu zmieniono z 5.607E-6 na 5.607E6 zgodnie z wariantem modelu Boyle'a pokazanym w dokumentacji TI.
- Checker poprawiono do używania właściwych tokenów regex whitespace.
- Nazwa kroku CI zaktualizowana, aby wymusić odświeżenie konfiguracji workflow.

## Status po poprawkach
- Poprawiony model i checker są zapisane na gałęzi.
- Poprawiony model NIE został jeszcze ponownie uruchomiony w ngspice; nie wolno oznaczać PASS.
- Jeśli gain nadal będzie niepoprawny, wrócić do oryginalnego tekstu modelu TI i sprawdzić współczynnik FB oraz jego składnię/semantykę w ngspice, a następnie zweryfikować kolejność wejść i pętli sprzężenia.
- Model historyczny jest pojedynczym kanałem, nie modelem quad-PDIP i nie odwzorowuje przesłuchu die-level.
- Deck bazowy R0.3 nie został zmieniony.
- W tym teście nie uruchomiono jeszcze kolejnych etapów R0.3 z powodu przerwania workflow na smoke teście.

## Następny krok
Ponownie uruchomić workflow na poprawionym HEAD i odczytać gain_1k/10k/100k oraz transient extrema. Dopiero po PASS podłączać model do testów pojedynczych bloków Twin/Bassman. Zachować idealny deck jako referencję.

## Status całego projektu
Oba moduły kabinetowe nadal NIE są ukończone. Nie ma jeszcze pełnej walidacji z rzeczywistymi modelami wzmacniaczy operacyjnych.
