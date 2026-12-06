"""Level-2 verification (manuscript Tabel 3.4, 4.5.2): M1 against literature cases with full data.

Pass rule (order of magnitude, 4.5.2): the engine-paper difference is at most ten times the
paper's own power-flow-versus-simulation agreement, or ten times the last printed digit where
the two printed columns agree. Data are read from the papers' tables (D-130).
"""

import math

import pytest

from mgengine.m1 import M1Result, solve_m1
from mgengine.types import Inverter, Line, Load, Network, Status


def solve_with_z_loads(
    buses: tuple[str, ...],
    lines: tuple[Line, ...],
    pq_loads: tuple[Load, ...],
    z_loads: tuple[tuple[str, float, float], ...],
    inverters: tuple[Inverter, ...],
    omega_x: float,
) -> tuple[M1Result, tuple[Load, ...]]:
    """Constant-impedance loads (bus, R Ω, L H per phase) as the PQ they draw at the solved bus
    voltage, repeated to a fixed point. The engine stays constant-PQ; X uses the nominal ω (A4)."""
    idx = {b: i for i, b in enumerate(buses)}
    v = dict.fromkeys(buses, inverters[0].v_set_v)
    for _ in range(100):
        loads = list(pq_loads)
        for bus, r, l_h in z_loads:
            x = omega_x * l_h
            k = 3 * v[bus] ** 2 / (r * r + x * x)
            loads.append(Load(bus, k * r, k * x))
        res = solve_m1(Network(buses, lines, tuple(loads), inverters))
        assert res.status is Status.FEASIBLE and res.v_v is not None
        new = {b: res.v_v[idx[b]] for b in buses}
        if max(abs(new[b] - v[b]) for b in buses) < 1e-9:
            return res, tuple(loads)
        v = new
    raise AssertionError("constant-impedance loads did not reach a fixed point")


def errors(
    res: M1Result, v_base: float, ref: dict[str, tuple[float, float]], buses: tuple[str, ...]
):
    assert res.v_v is not None and res.theta_rad is not None
    dv = max(abs(res.v_v[i] / v_base - ref[b][0]) for i, b in enumerate(buses))
    da = max(abs(math.degrees(res.theta_rad[i]) - ref[b][1]) for i, b in enumerate(buses))
    return dv, da


# [20] Abdelaziz et al. 2013, six-bus system: Table VII (data), Table I (results, phase A).
A20_W = 377.0  # ω* (rad/s), 60 Hz
A20_BUSES = ("1", "2", "3", "4", "5", "6")
A20_LINES = tuple(
    Line(f"L{a}{b}", a, b, r, A20_W * l_mh * 1e-3)
    for a, b, r, l_mh in (
        ("1", "2", 0.43, 0.318),
        ("1", "4", 0.3, 0.35),
        ("2", "5", 0.2, 0.25),
        ("2", "3", 0.15, 1.843),
        ("3", "6", 0.05, 0.05),
    )
)
A20_Z_LOADS = (("1", 6.95, 12.2e-3), ("3", 5.014, 9.4e-3))
# Eq. (9): V^a = v_od cos(ωt), so V* and the droop (8) act on the peak phase voltage; with
# V* = 127 V RMS (Table VII, V_base of Table I) the RMS droop gain is n_q/√2.
A20_NQ_RMS = 0.0013 / math.sqrt(2)
A20_PF = {  # power-flow column of Table I: |V| p.u., angle deg
    "1": (0.9601, 0.0),
    "2": (0.9725, -0.5262),
    "3": (0.9638, -2.6822),
    "4": (0.9873, -0.0722),
    "5": (0.9901, -0.4510),
    "6": (0.9694, -2.8653),
}
A20_PSCAD = {
    "1": (0.9605, 0.0),
    "2": (0.9730, -0.5270),
    "3": (0.9643, -2.6850),
    "4": (0.9877, -0.0725),
    "5": (0.9906, -0.4520),
    "6": (0.9698, -2.8690),
}


def a20(n_q: float = A20_NQ_RMS) -> M1Result:
    invs = tuple(
        Inverter(f"DG{i}", b, 9.40e-5, n_q, A20_W, 127.0, 10e3) for i, b in enumerate("456", 1)
    )
    res, _ = solve_with_z_loads(A20_BUSES, A20_LINES, (), A20_Z_LOADS, invs, A20_W)
    return res


def test_abdelaziz_2013_six_bus() -> None:
    res = a20()
    # Paper's own agreement, PF vs PSCAD: 0.0005 p.u. and 0.0037 deg (Table I).
    for ref in (A20_PF, A20_PSCAD):
        dv, da = errors(res, 127.0, ref, A20_BUSES)
        assert dv <= 10 * 0.0005
        assert da <= 10 * 0.0037


# [45] Bayat et al. 2022, 7-bus system, Case 1: Fig. 3 (lines, loads), Table A1 (droop, p.u. on
# 10 kVA, 0.4 kV, 50 Hz), Table 2 (results; PLECS and the proposed ENR agree to every digit).
B45_WB, B45_SB, B45_VB = 2 * math.pi * 50, 10e3, 400 / math.sqrt(3)
B45_BUSES = ("1", "2", "3", "4", "5", "6", "7")
B45_LINES = tuple(
    Line(f"L{a}{b}", a, b, r_mohm * 1e-3, B45_WB * l_uh * 1e-6)
    for a, b, r_mohm, l_uh in (
        ("1", "2", 192.60, 79.26),
        ("2", "3", 93.10, 21.95),
        ("2", "4", 186.21, 43.90),
        ("4", "5", 64.20, 26.42),
        ("5", "7", 186.21, 43.90),
        ("5", "6", 256.80, 105.68),
    )
)
B45_PLECS = {
    "1": (0.9738, 0.0),
    "2": (0.9706, 0.0363),
    "3": (0.9677, 0.0786),
    "4": (0.9734, -0.0034),
    "5": (0.9723, 0.0108),
    "6": (0.9765, -0.0294),
    "7": (0.9661, 0.1011),
}


def b45_inv(i: str, bus: str, m: float, n: float) -> Inverter:
    # ω = f0 − m P and V = V0 − n Q in p.u.: m_p = m ω_b/S_b, n_q = n V_b/S_b.
    return Inverter(i, bus, m * B45_WB / B45_SB, n * B45_VB / B45_SB, 1.02 * B45_WB, B45_VB, B45_SB)


def test_bayat_2022_seven_bus_case_1() -> None:
    invs = (
        b45_inv("DG1", "1", 0.0800, 0.3227),
        b45_inv("DG2", "4", 0.0400, 0.1614),
        b45_inv("DG3", "6", 0.0800, 0.3227),
    )
    l2 = (Load("7", 5e3, 1.643e3),)  # constant power
    res, loads = solve_with_z_loads(
        B45_BUSES, B45_LINES, l2, (("3", 28.880, 30.215e-3),), invs, B45_WB
    )
    assert res.omega_rad_s is not None
    assert res.omega_rad_s / B45_WB == pytest.approx(1.00048, abs=10 * 1e-5)
    dv, da = errors(res, B45_VB, B45_PLECS, B45_BUSES)
    assert dv <= 10 * 1e-4 and da <= 10 * 1e-4  # last printed digit
    l1 = loads[1]  # constant-impedance L1: 4.6822 kW, 1.5397 kvar
    assert (l1.p_w, l1.q_var) == pytest.approx((4682.2, 1539.7), abs=10 * 0.1)
