# VoltNexX

![VoltNexX running locally](docs/portfolio/app-screenshot.jpg)

Captured locally from the running Streamlit simulator after the default disturbance run.

**Inverter response simulator** · Python · NumPy · Streamlit · Plotly

Explore how a simplified inverter model responds to voltage dips, frequency steps and load changes.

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

Default-run outputs: voltage minimum **0.80 p.u.**, simulated current peak **17.32 A**, and configured current limit **17.32 A**. This is model output, not a bench measurement.

## Limitations

Educational average-value/RMS simulation only. Not a switching, closed-loop controller or grid-code compliance validation.

## Credits

Portfolio project: Prince Kumar. Confirm contributor and third-party credits before selecting a license.
