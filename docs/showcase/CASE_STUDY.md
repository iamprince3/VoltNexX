# VoltNexX | Engineering case study

**Prince Kumar · Renewable-inverter response simulation**

## The problem

A grid-voltage dip can raise the current demand for a given active-power target. VoltNexX is a local educational simulation for inspecting a prescribed disturbance, a simplified current response and the effect of a configured limit. It makes the assumptions and outputs available for review rather than claiming a real inverter ride-through test.

## Architecture and flow

![Repository workflow diagram](../portfolio/workflow.svg)

1. Choose the disturbance and inverter settings in the Streamlit sidebar.
2. Run the scenario to generate voltage, frequency and modeled current series.
3. Inspect the Plotly waveforms and indicators together, noting the selected configuration.
4. Export CSV or JSON if needed; preserve the configuration with the outputs so different runs are not conflated.

| Evidence | What it establishes |
| --- | --- |
| Published Streamlit capture | A local application view and its scenario controls. The capture shows 18.04 A peak current demand and 17.32 A peak simulated current; demand and modeled output are distinct indicators. |
| Published waveform and README result | The archived default-run summary reports 0.80 p.u. minimum voltage and 17.32 A modeled peak current, with 17.32 A as the configured limit in that summary. |
| Verification | The project README records 8 tests passing for the prior preview. A fresh simulation test was not performed for this documentation update. |

The UI demand (18.04 A) is not the configured clamp. The archived default-run summary records a 17.32 A configured limit and 17.32 A modeled output. This is evidence about the simulated scenario only.

## Engineering boundary

The approximation is an average-value/RMS educational model. It does not model semiconductor switching, demonstrate a closed-loop inverter controller, qualify hardware or establish grid-code compliance. Current and voltage outputs are simulated. For modeling detail see the [assumptions](../assumptions.md) and [model notes](../model-assumptions.md).

[Evidence gallery](GALLERY.md) · [Run locally](../../README.md#run-locally)

