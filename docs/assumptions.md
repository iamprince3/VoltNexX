# Model assumptions — PRNC 1

- Balanced three-phase system represented by scalar RMS/pu quantities.
- Grid voltage and frequency are prescribed disturbance inputs.
- Current reference is estimated from requested real power and grid voltage.
- Current response uses a first-order lag and configured current limit.
- Switching harmonics, PLL dynamics, dq current control, DC-link dynamics,
  reactive-power control, detailed faults, and grid-code compliance are not
  modelled in this first version.
