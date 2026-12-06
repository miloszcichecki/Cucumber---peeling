# Technical references

These references support component-envelope checks only. They do not validate the proposed audio topology or the transformer/PSU safety design.

1. Texas Instruments, **TL07xx Low-Noise, FET-Input Operational Amplifiers**, datasheet SLOS080W, Rev. W (July 2025): https://www.ti.com/lit/ds/symlink/tl072.pdf
   - Includes TL071/TL072/TL074 family, recommended total supply voltage, input common-mode limits, package-dependent conditions, pinouts and application guidance.
   - Re-check the exact TL074 orderable suffix and package before locking the BOM. Do not treat all TL074 suffixes/packages as electrically identical.
2. Texas Instruments, **TL074CN product page**: https://www.ti.com/product/TL074/part-details/TL074CN
   - Product listing identifies TL074CN as a 14-pin PDIP quad op amp. Inventory/availability is distributor- and date-dependent.
3. Texas Instruments, **TL072 product page**: https://www.ti.com/product/TL072
   - Candidate dual op amp for the shared V_REF buffer only; verify exact suffix/package and single-supply operating envelope.

## Design implications

- TL074 is not rail-to-rail. In +12 V / 0 V mode, V_REF ≈ +6 V does not by itself guarantee adequate input common-mode range for a large bipolar audio signal.
- The TL07xx datasheet gives package/device-dependent minimum total supply and input common-mode conditions. Check the exact ordered variant, not only the family name.
- The proposed TL072 V_REF buffer is a candidate, not an approved production part. Confirm startup, load stability, output swing, noise and total V_REF_BUS current with all cards connected.
- Component availability and pricing must be checked at procurement time. No supplier stock claim is frozen by this document.
