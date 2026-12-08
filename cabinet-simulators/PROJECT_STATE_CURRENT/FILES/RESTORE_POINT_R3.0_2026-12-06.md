# RESTORE POINT R3.0 — TLE2074 single-channel model test PASS; pin-order still unresolved

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Latest test run: 47710112034
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47710112034
Run commit: b840681974ce1a37e8a218a5d467385e23c328f4
Previous checkpoint: RESTORE_POINT_R2.9_2026-12-06.md

## Potwierdzone wyniki ngspice 45.2
Coefficient/pin matrix:
- A_E6_NORMAL: |H|=0.9999855, Re(H)=0.9999855
- B_E6_SWAPPED: |H|=1.000014, Re(H)=1.000014
- C_EM6_NORMAL: |H|=0.0003339178, Re(H)=-1.670189e-6
- D_EM6_SWAPPED: |H|=0.0003339209, Re(H)=1.988720e-6

Wniosek:
- FB coefficient 5.607E6 jest właściwą interpretacją dla modelu w tym środowisku.
- FB coefficient 5.607E-6 jest odrzucony.
- Test signed response daje dodatnią część rzeczywistą w obu permutacjach wejść. To nie rozstrzyga jednoznacznie, który pin subcircuitu jest IN+ a który IN−; nie należy twierdzić, że ten test potwierdził pin order.
- Osobny smoke test: gain_1k=0.9999855; transient out_max≈+0.999967V, out_min≈−0.999967V przy 1Vpk wejściu. PASS.

## Walidacja zachowana
W run 47710112034 wszystkie kroki CI zakończyły się SUCCESS:
- driver array impedances,
- independent LF Twin/Bassman blocks,
- coefficient/pin diagnostic matrix,
- single-channel TLE2074 smoke test,
- ideal full-band PEQ R0.3 analytical cross-check,
- dense ideal LF validation.

To potwierdza testy bazowe i model single-channel. Nie potwierdza realnego wzmacniacza w całej sieci PEQ, THD/noise/stability, ani przesłuchu w quadzie.

## Koszty
- Wstępny kosztorys: `CAB_FENDER_OPAMP_COST_AUDIT_R0.1.md`.
- 5× TLE2074IN: 21.301 EUR brutto wg DigiKey DE; 6×: 25.5612 EUR brutto.
- 10× OPA2134PA: ok. 410.45 PLN brutto wg DigiKey PL.
- 5× TL074CN: ok. 20 PLN brutto w polskim sklepie, ale bez zatwierdzenia jakościowego.
- To tylko koszt układów aktywnych; pasywy, podstawki, zasilanie, PCB, wysyłka i mechanika są nadal poza wyceną.

## Następny krok
1. Oprzeć pin order modelu na oryginalnym rysunku subcircuitu TI, nie na tym teście.
2. Przygotować odrębne testy TLE2074: noise, AC loop gain/phase, output swing, overload recovery, transient and load capacitance.
3. Podłączać model do kopii pojedynczych bloków, nigdy nie modyfikować idealnego decku R0.3.
4. Sprawdzić obciążenie i przesłuchy pakietowe; single-channel macromodel nie może tego zamknąć.
5. Uzupełnić pełny koszt BOM i porównać oferty w Polsce.

Status: TLE2074 single-channel basic smoke test PASS; full cabinet card remains unvalidated and unfinished.
