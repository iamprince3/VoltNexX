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

Default-run outputs: voltage minimum **0.80 p.u.**, simulated current peak **17.32 A**, and configured current limit **17.32 A**. These numbers are the archived waveform/default-result summary. The separately captured UI shows 18.04 A peak current demand before limiting; this is not the configured current limit. Both are model output, not bench measurements.

## Limitations

Educational average-value/RMS simulation only. Not a switching, closed-loop controller or grid-code compliance validation.

## Credits

Portfolio project: Prince Kumar. Confirm contributor and third-party credits before selecting a license.


## Corporate technical portfolio

New professional evidence-based report and editable PowerPoint. The original SOP, source and recorded evidence remain preserved.

- **VoltNexX:** [PDF report](Documentation/Corporate_Portfolio/VoltNexX_Corporate_Portfolio.pdf) · [PowerPoint](Documentation/Corporate_Portfolio/VoltNexX_Corporate_Presentation.pptx) · [Evidence index](Documentation/Corporate_Portfolio/README.md)


## Reproduction reference index

Streamlit/requirements path; independent hardware validation pending.

- Project-specific technical documentation: [Documentation/Industrial_SOP/VoltNexX_README_SOP.md](https://github.com/iamprince3/VoltNexX/blob/4c97bc7320bc45944ff1dbcb830f36f0644c57a5/Documentation/Industrial_SOP/VoltNexX_README_SOP.md)
- Tracked visual or source artifact: [docs/portfolio/app-screenshot.jpg](https://github.com/iamprince3/VoltNexX/blob/4c97bc7320bc45944ff1dbcb830f36f0644c57a5/docs/portfolio/app-screenshot.jpg)
