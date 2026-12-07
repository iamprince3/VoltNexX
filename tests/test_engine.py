import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pytest
from voltnexx import SimulationConfig, simulate, calculate_metrics


def test_default_run_is_finite_and_repeatable():
    a = simulate(SimulationConfig())
    b = simulate(SimulationConfig())
    assert len(a["time_s"]) > 100
    for key in ("grid_voltage_pu", "grid_frequency_hz", "current_a"):
        assert np.isfinite(a[key]).all()
        assert np.allclose(a[key], b[key])


def test_voltage_dip():
    result = simulate(SimulationConfig(voltage_dip_pu=0.7))
    assert np.isclose(result["grid_voltage_pu"].min(), 0.7)


def test_frequency_step():
    result = simulate(SimulationConfig(nominal_frequency_hz=50, frequency_step_hz=0.5))
    assert np.isclose(result["grid_frequency_hz"].max(), 50.5)


def test_current_reference_is_limited():
    result = simulate(SimulationConfig())
    assert np.max(result["current_reference_a"]) <= result["current_limit_a"] + 1e-8


def test_limit_activation_detects_unconstrained_demand():
    cfg = SimulationConfig(voltage_dip_pu=0.5, current_limit_pu=1.1)
    result = simulate(cfg)
    assert result["current_limit_active"].any()


def test_metrics():
    result = simulate(SimulationConfig())
    metrics = calculate_metrics(result)
    assert metrics["Sample count"] == len(result["time_s"])
    assert metrics["Peak simulated current (A)"] >= 0


def test_invalid_dt_raises():
    with pytest.raises(ValueError):
        simulate(SimulationConfig(dt_s=0))


def test_negative_power_raises():
    with pytest.raises(ValueError):
        simulate(SimulationConfig(power_kw=-1))