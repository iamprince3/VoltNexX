# VoltNexX

**Inverter response simulator** · Python · NumPy · Streamlit · Plotly

Explore how a simplified inverter model responds to voltage dips, frequency steps and load changes.

## Watch the walkthrough

[![Annotated VoltNexX walkthrough preview](docs/showcase/poster.png)](docs/showcase/walkthrough.mp4)

[Watch the MP4](docs/showcase/walkthrough.mp4) · [View the animated GIF](docs/showcase/walkthrough.gif) · [Evidence gallery](docs/showcase/GALLERY.md) · [Engineering case study](docs/showcase/CASE_STUDY.md)

The preview is an annotated edit of existing published screenshots and results, not a continuous screen recording.

## What is implemented

The prototype simulates prescribed disturbances, models current-limited demand, and exports waveforms and indicators as CSV or JSON.


## Run locally

From the project root, after installing the declared tools:

```text
python -m pip install -r requirements.txt
python -m pytest -q
python -m streamlit run app.py
```



These are intended entry points. Local verification for this preview: **8 passed**.

## Reproduced simulation

![Default simulation waveforms](docs/portfolio/default-waveforms.png)

Default-run outputs: voltage minimum **0.80 p.u.**, simulated current peak **17.32 A**, and configured current limit **17.32 A**. These numbers are the archived waveform/default-result summary. The separately captured UI displays a configured current limit of 18.04 A; the screenshot and numerical summary should not be treated as one run. Both are model output, not bench measurements.

## Limitations

Educational average-value/RMS simulation only. Not a switching, closed-loop controller or grid-code compliance validation.

## Credits

Portfolio project: Prince Kumar. Confirm contributor and third-party credits before selecting a license.
