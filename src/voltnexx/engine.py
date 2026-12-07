"""VoltNexX PRNC 1: simplified, deterministic RMS-response model.

Educational model only. Not a switching model or validated GFL/GFM controller.
"""
from dataclasses import dataclass
import numpy as np


@dataclass
class SimulationConfig:
    duration_s: float = 5.0
    dt_s: float = 0.002
    grid_voltage_kv: float = 0.4
    nominal_frequency_hz: float = 50.0
    power_kw: float = 10.0
    voltage_dip_pu: float = 0.8
    dip_start_s: float = 1.0
    dip_duration_s: float = 0.3
    frequency_step_hz: float = 0.5
    frequency_step_start_s: float = 2.5
    load_step_fraction: float = 0.2
    load_step_start_s: float = 3.5
    current_limit_pu: float = 1.2
    response_tau_s: float = 0.05


def validate_config(c: SimulationConfig) -> None:
    if not 0 < c.duration_s <= 60:
        raise ValueError("Duration must be in (0, 60] seconds.")
    if not 0 < c.dt_s <= 0.02:
        raise ValueError("Time step must be in (0, 0.02] seconds.")
    if c.duration_s / c.dt_s > 2_000_000:
        raise ValueError("Too many samples; increase the time step.")
    if c.grid_voltage_kv <= 0 or c.power_kw < 0:
        raise ValueError("Voltage must be positive and power non-negative.")
    if not 0.1 <= c.nominal_frequency_hz <= 1000:
        raise ValueError("Unsupported nominal frequency.")
    if not 0.1 <= c.voltage_dip_pu <= 1.2:
        raise ValueError("Voltage dip must be between 0.1 and 1.2 pu.")
    if c.dip_start_s < 0 or c.dip_duration_s < 0:
        raise ValueError("Dip timing cannot be negative.")
    if c.response_tau_s <= 0 or c.current_limit_pu <= 0:
        raise ValueError("Response time constant and current limit must be positive.")
    if not 0 <= c.load_step_fraction <= 2:
        raise ValueError("Load step must be between 0% and 200%.")
    for value in (c.dip_start_s, c.frequency_step_start_s, c.load_step_start_s):
        if not np.isfinite(value):
            raise ValueError("Scenario times must be finite.")


def simulate(c: SimulationConfig) -> dict:
    """Simulate prescribed grid inputs and a first-order limited current proxy.

    Unity power factor is assumed for P/(sqrt(3)*V_LL).
    Voltage/frequency are imposed disturbances, not calculated grid dynamics.
    """
    validate_config(c)
    t = np.arange(0.0, c.duration_s + c.dt_s / 2, c.dt_s)

    voltage_pu = np.ones_like(t)
    dip = (t >= c.dip_start_s) & (
        t < c.dip_start_s + c.dip_duration_s
    )
    voltage_pu[dip] = c.voltage_dip_pu

    frequency_hz = np.full_like(t, c.nominal_frequency_hz)
    frequency_hz[t >= c.frequency_step_start_s] += c.frequency_step_hz

    load_multiplier = np.ones_like(t)
    load_multiplier[t >= c.load_step_start_s] += c.load_step_fraction

    # kW / kV = A after dividing by sqrt(3) for a balanced 3-phase system.
    nominal_current_a = c.power_kw / (
        np.sqrt(3.0) * c.grid_voltage_kv
    )
    voltage_floor_pu = np.maximum(voltage_pu, 0.1)
    current_demand_a = (
        nominal_current_a * load_multiplier / voltage_floor_pu
    )
    current_limit_a = c.current_limit_pu * nominal_current_a
    limited_reference_a = np.minimum(current_demand_a, current_limit_a)

    # Exact exponential coefficient for a first-order discrete response.
    alpha = 1.0 - np.exp(-c.dt_s / c.response_tau_s)
    current_a = np.zeros_like(t)
    for k in range(1, len(t)):
        current_a[k] = current_a[k - 1] + alpha * (
            limited_reference_a[k] - current_a[k - 1]
        )

    current_pu = current_a / max(nominal_current_a, 1e-12)
    return {
        "time_s": t,
        "grid_voltage_pu": voltage_pu,
        "grid_frequency_hz": frequency_hz,
        "load_multiplier": load_multiplier,
        "current_demand_a": current_demand_a,
        "current_reference_a": limited_reference_a,
        "current_a": current_a,
        "current_pu": current_pu,
        "nominal_current_a": float(nominal_current_a),
        "current_limit_a": float(current_limit_a),
        "current_limit_active": current_demand_a > current_limit_a + 1e-9,
    }


def calculate_metrics(r: dict) -> dict:
    t = r["time_s"]
    current = r["current_a"]
    demand = r["current_demand_a"]
    limit = r["current_limit_a"]
    active = r["current_limit_active"]
    return {
        "Minimum grid voltage (pu)": float(np.min(r["grid_voltage_pu"])),
        "Maximum grid frequency (Hz)": float(np.max(r["grid_frequency_hz"])),
        "Minimum grid frequency (Hz)": float(np.min(r["grid_frequency_hz"])),
        "Nominal current (A)": float(r["nominal_current_a"]),
        "Peak simulated current (A)": float(np.max(current)),
        "Peak unconstrained current demand (A)": float(np.max(demand)),
        "Configured current limit (A)": float(limit),
        "Peak current demand (pu)": float(np.max(demand) / max(r["nominal_current_a"], 1e-12)),
        "Limit-active samples": int(np.count_nonzero(active)),
        "Limit-active duration (s)": float(np.count_nonzero(active) * (t[1] - t[0])),
        "Sample count": int(len(t)),
        "Simulation duration (s)": float(t[-1]),
    }