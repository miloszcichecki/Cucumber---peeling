# MAINBOARD 1 → MAINBOARD 2 interface contract R0.1

Date: 2026-12-08
Branch: `cab-fender-twin-bassman`

## Direction and ownership

This is a one-way audio interface. MAINBOARD 1 completes the cabinet/speaker simulation selection. The 1P8T selector common `CAB_SELECTED` leaves MAINBOARD 1 and enters MAINBOARD 2 directly. MAINBOARD 2 owns all microphone modules, microphone selection/manipulation, final output driver and system OUTPUT jack.

There is no audio return from MAINBOARD 2 to MAINBOARD 1. Do not place MIC_OUT, system OUTPUT or a post-microphone return connector on MAINBOARD 1.

## Inter-board connections

| MAINBOARD 1 source | Signal | MAINBOARD 2 destination |
|---|---|---|
| J_MIC_IN.1 | CAB_SELECTED | MIC audio input |
| J_MIC_IN.2 | AGND | MIC audio reference |
| J_PWR_OUT.1 | +12V | MAINBOARD 2 positive rail |
| J_PWR_OUT.2 | PWR_0V | MAINBOARD 2 power return |
| J_PWR_OUT.3 | -12V | MAINBOARD 2 negative rail |

AGND is the audio reference conductor and is not substituted for PWR_0V. The inter-board cable/connector current rating and wire gauge must be checked against the combined load before release.

## CAB selector contract

Four physical CAB cards, each with two independent simulations, provide eight distinct outputs. The external 1P8T break-before-make selector chooses one output. Its common is `CAB_SELECTED`. No selector input switching, summing, or post-selector return to MAINBOARD 1 is permitted.
