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


# [22] Hameed et al. 2019, 33-bus system, validation Test 3: lines and loads from its ref. [33]
# (Baran & Wu 1989, Table 1, 12.66 kV; node k there is bus k+1 here), droop gains from Table II,
# results from Table IV (PSCAD/EMTDC column). Loads are constant PQ (Table IV load columns stay at
# their nominal values). The paper prints no power base; Table IV loads in p.u. equal Baran & Wu's
# kW / 500 kVA, and the line impedances are taken on that same base. Droop (5), (6): Δf/m_p and
# ΔV/n_q in p.u. with zero nominal powers (Table IV P_G sharing is in the ratio 1/m_p only from
# zero), f* = V* = 1 p.u. The result is in p.u. of ω_b, so ω_b only scales.
H22_SB, H22_VB, H22_WB = 500e3, 12.66e3 / math.sqrt(3), 2 * math.pi * 50
H22_BW = (  # receiving node, sending node, r Ω, x Ω, P_L kW, Q_L kvar
    (0, 1, 0.0922, 0.0470, 100, 60),
    (1, 2, 0.4930, 0.2511, 90, 40),
    (2, 3, 0.3660, 0.1864, 120, 80),
    (3, 4, 0.3811, 0.1941, 60, 30),
    (4, 5, 0.8190, 0.7070, 60, 20),
    (5, 6, 0.1872, 0.6188, 200, 100),
    (6, 7, 0.7114, 0.2351, 200, 100),
    (7, 8, 1.0300, 0.7400, 60, 20),
    (8, 9, 1.0440, 0.7400, 60, 20),
    (9, 10, 0.1966, 0.0650, 45, 30),
    (10, 11, 0.3744, 0.1238, 60, 35),
    (11, 12, 1.4680, 1.1550, 60, 35),
    (12, 13, 0.5416, 0.7129, 120, 80),
    (13, 14, 0.5910, 0.5260, 60, 10),
    (14, 15, 0.7463, 0.5450, 60, 20),
    (15, 16, 1.2890, 1.7210, 60, 20),
    (16, 17, 0.7320, 0.5740, 90, 40),
    (1, 18, 0.1640, 0.1565, 90, 40),
    (18, 19, 1.5042, 1.3554, 90, 40),
    (19, 20, 0.4095, 0.4784, 90, 40),
    (20, 21, 0.7089, 0.9373, 90, 40),
    (2, 22, 0.4512, 0.3083, 90, 50),
    (22, 23, 0.8980, 0.7091, 420, 200),
    (23, 24, 0.8960, 0.7011, 420, 200),
    (5, 25, 0.2030, 0.1034, 60, 25),
    (25, 26, 0.2842, 0.1447, 60, 25),
    (26, 27, 1.0590, 0.9337, 60, 20),
    (27, 28, 0.8042, 0.7006, 120, 70),
    (28, 29, 0.5075, 0.2585, 200, 600),
    (29, 30, 0.9744, 0.9630, 150, 70),
    (30, 31, 0.3105, 0.3619, 210, 100),
    (31, 32, 0.3410, 0.5302, 60, 40),
)
H22_PSCAD = (  # Table IV, buses 1..33: |V| p.u., angle deg
    (0.9882, 0.0), (0.9874, 0.0261), (0.9848, 0.1689), (0.9838, 0.2450), (0.9832, 0.3217),
    (0.9812, 0.4945), (0.9795, 0.4547), (0.9788, 0.5133), (0.9789, 0.6034), (0.9795, 0.7029),
    (0.9798, 0.7166), (0.9804, 0.7405), (0.9834, 0.9118), (0.9812, 0.8429), (0.9799, 0.8099),
    (0.9786, 0.7896), (0.9767, 0.7221), (0.9762, 0.7137), (0.9868, 0.0151), (0.9832, -0.0531),
    (0.9825, -0.0728), (0.9819, -0.0935), (0.9838, 0.2032), (0.9825, 0.2741), (0.9845, 0.3875),
    (0.9805, 0.5043), (0.9796, 0.5186), (0.9761, 0.5343), (0.9739, 0.5569), (0.9733, 0.5840),
    (0.9765, 0.4726), (0.9782, 0.4518), (0.9812, 0.4706),
)  # fmt: skip


def test_hameed_2019_33_bus_test_3() -> None:
    buses = tuple(str(i) for i in range(1, 34))
    lines = tuple(Line(f"B{s}", str(r + 1), str(s + 1), ro, xo) for r, s, ro, xo, _, _ in H22_BW)
    loads = tuple(Load(str(s + 1), p * 1e3, q * 1e3) for _, s, _, _, p, q in H22_BW)
    invs = tuple(
        Inverter(f"DG{b}", b, mp * H22_WB / H22_SB, nq * H22_VB / H22_SB, H22_WB, H22_VB, H22_SB)
        for b, mp, nq in (
            ("1", 0.0010, 0.005),
            ("6", 0.0010, 0.050),
            ("13", 0.0010, 0.050),
            ("25", 0.0010, 0.050),
            ("33", 0.0015, 0.015),
        )
    )
    res = solve_m1(Network(buses, lines, loads, invs))
    assert res.status is Status.FEASIBLE and res.omega_rad_s is not None
    assert res.omega_rad_s / H22_WB == pytest.approx(0.9984, abs=10 * 1e-4)
    # Paper's own MBFS-versus-PSCAD agreement: 0.0001 p.u. and 0.0006 deg (Table IV).
    dv, da = errors(res, H22_VB, dict(zip(buses, H22_PSCAD, strict=True)), buses)
    assert dv <= 10 * 0.0001 and da <= 10 * 0.0006
