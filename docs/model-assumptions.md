# VoltNexX PRNC 1 — Model assumptions

- Balanced three-phase system, using line-to-line RMS voltage.
- Unity power factor is assumed for the requested-current estimate:
  I = P / (sqrt(3) * V_LL).
- Grid voltage and frequency are prescribed disturbance inputs.
- Current demand is limited by a configurable current-reference limit.
- Current follows a first-order lag using an exponential discrete-time update.
- Switching harmonics, PLL, dq current control, DC-link dynamics, reactive power,
  protection behaviour, and validated GFL/GFM control are not implemented.
- Unit tests validate software behaviour, not physical model accuracy.
- Do not use this educational model for equipment design, safety decisions,
  certification, or claims of grid-code compliance.