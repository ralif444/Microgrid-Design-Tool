"""Doc 08 §4.3 sanity checks not covered elsewhere: monotonicity versus load, conjugate pairs."""

import dataclasses as dc
from itertools import pairwise

import pytest
from test_m4a import TABEL_4_8, with_tau
from test_results import OMEGA_D2, d2

from mgengine.m1 import solve_m1
from mgengine.m2 import Limits
from mgengine.m4 import solve_m4a
from mgengine.results import m1_details
from mgengine.types import Network, Status

SCALES = (0.5, 1.0, 1.5, 2.0, 2.5, 3.0)


def scaled(net: Network, k: float) -> Network:
    loads = tuple(dc.replace(ld, p_w=ld.p_w * k, q_var=ld.q_var * k) for ld in net.loads)
    return dc.replace(net, loads=loads)


def test_voltage_frequency_fall_and_loading_rises_with_load() -> None:
    v, f, loading = [], [], []
    for k in SCALES:
        net = scaled(d2(), k)
        res = solve_m1(net)
        assert res.status is Status.FEASIBLE
        v.append(res.v_v)
        f.append(res.omega_rad_s)
        loading.append([o.loading_ratio for o in m1_details(net, res, OMEGA_D2).inverters])
    for a, b in pairwise(v):
        assert all(vb < va for va, vb in zip(a, b, strict=True))  # every bus voltage falls
    assert all(b < a for a, b in pairwise(f))
    for a, b in pairwise(loading):
        assert all(lb > la for la, lb in zip(a, b, strict=True))


@pytest.mark.parametrize("net", [TABEL_4_8, with_tau(d2())], ids=["tabel_4_8", "d2"])
def test_eigenvalues_come_in_conjugate_pairs(net: Network) -> None:
    r = solve_m4a(net, Limits(), net.inverters[0].omega_set_rad_s)
    assert r.status is Status.FEASIBLE and r.eigenvalues
    scale = max(abs(e) for e in r.eigenvalues)
    for e in r.eigenvalues:
        if abs(e.imag) > 1e-9 * scale:
            assert min(abs(o - e.conjugate()) for o in r.eigenvalues) < 1e-9 * scale
    assert sum(e.imag > 1e-9 * scale for e in r.eigenvalues) == sum(
        e.imag < -1e-9 * scale for e in r.eigenvalues
    )
    assert any(abs(e.imag) > 1e-9 * scale for e in r.eigenvalues)  # the check is not vacuous
