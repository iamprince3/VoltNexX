import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from voltnexx import SimulationConfig, simulate, calculate_metrics

st.set_page_config(page_title="VoltNexX | PRNC 1", page_icon="⚡", layout="wide")

st.markdown("""
<style>
:root {--paper:#F5F0E6;--cream:#FFFCF5;--green:#28764F;
--forest:#173C2D;--amber:#D48B24;--ink:#202A25;--muted:#667269;--line:#D8CDBA;}
.stApp{background:var(--paper);color:var(--ink);}
[data-testid="stHeader"]{background:rgba(245,240,230,.96);}
.block-container{max-width:1500px;padding-top:1.3rem;padding-bottom:3rem;}
section[data-testid="stSidebar"]{background:#E9E1D2;border-right:1px solid var(--line);}
section[data-testid="stSidebar"] *{color:var(--ink);}
h1,h2,h3{color:var(--ink)!important;letter-spacing:-.4px;}
.vn-kicker{font-size:11px;font-weight:800;letter-spacing:2px;color:#98702C;}
.vn-heading{font-size:32px;font-weight:800;letter-spacing:-1px;color:var(--ink);}
.vn-sub{font-size:14px;color:var(--muted);margin-top:6px;}
.vn-card{background:var(--cream);border:1px solid var(--line);border-radius:16px;
padding:18px 20px;min-height:105px;box-shadow:0 4px 14px rgba(49,55,42,.035);}
.vn-label{font-size:11px;letter-spacing:1.4px;font-weight:800;color:var(--muted);}
.vn-value{font-size:27px;font-weight:800;color:var(--forest);margin-top:8px;}
[data-testid="stMetric"]{background:var(--cream);border:1px solid var(--line);
border-radius:14px;padding:14px;}
[data-testid="stMetricValue"]{color:var(--forest)!important;font-weight:800;}
.stButton>button[kind="primary"]{background:var(--green);color:white;
border:1px solid var(--green);border-radius:10px;font-weight:700;min-height:44px;}
.stButton>button[kind="primary"]:hover{background:var(--forest);color:white;}
.stDownloadButton>button{background:var(--cream);color:var(--forest);
border:1px solid var(--line);border-radius:9px;}
button[data-baseweb="tab"][aria-selected="true"]{color:var(--forest);
border-bottom-color:var(--green);}
hr{border-color:var(--line);}
footer{visibility:hidden;}
</style>
""", unsafe_allow_html=True)

left, right = st.columns([1.4, 1])
with left:
    logo_path = ROOT / "assets" / "voltnexx-logo.svg"
    st.markdown(
    logo_path.read_text(encoding="utf-8"),
    unsafe_allow_html=True,
)
with right:
    st.markdown("""
    <div class="vn-card"><div class="vn-kicker">PRODUCT RELEASE</div>
    <div class="vn-heading" style="margin-top:8px">PRNC 1</div>
    <b>Inverter Simulation Core</b><div class="vn-sub">Simulate · Test · Analyze</div></div>
    """, unsafe_allow_html=True)

st.write("")
st.markdown('<div class="vn-kicker">RENEWABLE ENERGY / POWER ELECTRONICS</div>', unsafe_allow_html=True)
st.markdown('<div class="vn-heading">Grid response, made measurable.</div>', unsafe_allow_html=True)
st.markdown('<div class="vn-sub">Configure disturbances and inspect a simplified inverter current response.</div>', unsafe_allow_html=True)
st.warning("Educational RMS-response model only. This is not a validated GFL/GFM controller, switching model, or grid-code compliance tool.")

with st.sidebar:
    st.markdown("## Simulation setup")
    st.caption("PRNC 1 · Scenario parameters")
    duration = st.slider("Duration (s)", 2.0, 10.0, 5.0, 0.5)
    dt_ms = st.select_slider("Time step (ms)", options=[1, 2, 5, 10, 20], value=2)
    voltage_kv = st.number_input("Line voltage (kV RMS)", min_value=0.1, max_value=100.0, value=0.4, step=0.1)
    power_kw = st.number_input("Requested power (kW)", min_value=0.1, max_value=10000.0, value=10.0, step=1.0)
    nominal_freq = st.selectbox("Nominal frequency (Hz)", [50.0, 60.0])
    dip_pu = st.slider("Voltage during dip (pu)", 0.2, 1.0, 0.8, 0.05)
    dip_start = st.slider("Dip start (s)", 0.0, 8.0, 1.0, 0.1)
    dip_duration = st.slider("Dip duration (s)", 0.0, 1.0, 0.3, 0.1)
    freq_step = st.slider("Frequency step (Hz)", -2.0, 2.0, 0.5, 0.1)
    freq_start = st.slider("Frequency step start (s)", 0.0, 8.0, 2.5, 0.1)
    load_step = st.slider("Load increase (%)", 0, 100, 20, 5)
    load_start = st.slider("Load step start (s)", 0.0, 8.0, 3.5, 0.1)
    limit_pu = st.slider("Current limit (pu)", 1.0, 2.0, 1.2, 0.1)
    tau = st.slider("Response time constant (s)", 0.01, 0.5, 0.05, 0.01)
    run = st.button("Run simulation", type="primary", use_container_width=True)

if run or "vn_run" not in st.session_state:
    try:
        cfg = SimulationConfig(
            duration_s=duration, dt_s=dt_ms / 1000,
            grid_voltage_kv=voltage_kv, nominal_frequency_hz=nominal_freq,
            power_kw=power_kw, voltage_dip_pu=dip_pu,
            dip_start_s=min(dip_start, duration), dip_duration_s=dip_duration,
            frequency_step_hz=freq_step, frequency_step_start_s=min(freq_start, duration),
            load_step_fraction=load_step / 100, load_step_start_s=min(load_start, duration),
            current_limit_pu=limit_pu, response_tau_s=tau,
        )
        st.session_state.vn_run = (cfg, simulate(cfg))
    except ValueError as exc:
        st.error(str(exc))
        st.stop()

cfg, r = st.session_state.vn_run
metrics = calculate_metrics(r)

c1, c2, c3 = st.columns(3)
c1.metric("Minimum grid voltage", f'{metrics["Minimum grid voltage (pu)"]:.2f} pu')
c2.metric("Peak simulated current", f'{metrics["Peak simulated current (A)"]:.2f} A')
c3.metric("Peak current demand", f'{metrics["Peak unconstrained current demand (A)"]:.2f} A')

tab1, tab2, tab3 = st.tabs(["Grid conditions", "Current response", "Metrics & export"])
common = dict(template="plotly_white", paper_bgcolor="#FFFCF5", plot_bgcolor="#FFFCF5",
              font=dict(family="Arial, sans-serif", color="#202A25"),
              margin=dict(l=25, r=25, t=65, b=35), height=430,
              legend=dict(orientation="h", y=1.12, x=0))

with tab1:
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=r["time_s"], y=r["grid_voltage_pu"],
        name="Voltage (pu)", line=dict(color="#28764F", width=2.7)))
    fig.add_trace(go.Scatter(x=r["time_s"], y=r["grid_frequency_hz"],
        name="Frequency (Hz)", yaxis="y2", line=dict(color="#D48B24", width=2.5)))
    fig.update_layout(**common, title="Prescribed grid disturbances",
        xaxis_title="Time (s)", yaxis_title="Voltage (pu)",
        yaxis2=dict(title="Frequency (Hz)", overlaying="y", side="right"))
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=r["time_s"], y=r["current_a"],
        name="Simulated current", line=dict(color="#28764F", width=2.7)))
    fig.add_trace(go.Scatter(x=r["time_s"], y=r["current_reference_a"],
        name="Limited reference", line=dict(color="#D48B24", dash="dash")))
    fig.add_trace(go.Scatter(x=r["time_s"], y=r["current_demand_a"],
        name="Unconstrained demand", line=dict(color="#8C4356", dash="dot")))
    fig.add_hline(y=r["current_limit_a"], line_dash="dash",
        line_color="#8C4356", annotation_text="Configured current limit")
    fig.update_layout(**common, title="Current response and limit demand",
        xaxis_title="Time (s)", yaxis_title="Current (A)")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Unconstrained demand is a calculated request, not measured hardware current.")

with tab3:
    st.markdown("### Run summary")
    st.dataframe(pd.DataFrame([metrics]), use_container_width=True, hide_index=True)
    frame = pd.DataFrame({
        "time_s": r["time_s"],
        "grid_voltage_pu": r["grid_voltage_pu"],
        "grid_frequency_hz": r["grid_frequency_hz"],
        "load_multiplier": r["load_multiplier"],
        "current_demand_a": r["current_demand_a"],
        "current_reference_a": r["current_reference_a"],
        "current_a": r["current_a"],
        "current_pu": r["current_pu"],
    })
    x, y = st.columns(2)
    x.download_button("Download results · CSV", frame.to_csv(index=False).encode("utf-8"),
        file_name="voltnexx_prnc1_results.csv", mime="text/csv", use_container_width=True)
    y.download_button("Download metrics · JSON", pd.Series(metrics).to_json(indent=2).encode("utf-8"),
        file_name="voltnexx_prnc1_metrics.json", mime="application/json", use_container_width=True)

st.divider()
st.caption("VoltNexX · PRNC 1 · Model assumptions and validation limits are documented in docs/.")