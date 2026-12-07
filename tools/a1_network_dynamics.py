"""Offline A1 diagnostic: the M4 outer droop loop with RL line and reactor currents as states (D-146).

Usage: python tools/a1_network_dynamics.py --check          self-checks only (no dynamic eigenvalues)
       python tools/a1_network_dynamics.py RECORD.mgrun.json [...]   dominant droop mode per variant

Test-only, like the L_c and constant-impedance aids (D-130 K410, D-138): the engine, M4a and the
app are unchanged and "dynamic network" stays out of the model's scope. The network equations are
the dq line model of Pogaku et al. 2007 [26] (series R-L per branch, no shunt, as PSIM layer 1);
the droop loop and constant-PQ loads are the engine's (manuscript 2.1, 2.7, 4.5; Doc 13 Eq. 13.1-13.3).
Phasors are phase RMS in a frame rotating at the equilibrium frequency w_c:
    L dI/dt = V_from - V_to - (R + j w_c L) I,     dtheta_i/dt = w_i - w_c.
Variants: QS (L dI/dt = 0, quasi-static, must reproduce M4a), A1 (L = X / w_c: steady state equals
M1, network dynamics only), A1A4 (L = X / w_nom fixed, reactance follows frequency, as PSIM builds it),
A1A4_C100 (A1A4 with the aid capacitor doubled, the D-121 aid check).
The A1 variants carry PSIM's declared load-bus aid (PSIM_STEP3_MODEL_BUILD.md §6, D2LR form): per phase
C in series with R_a from each load bus to ground, C dU/dt = (V - U)/R_a - j w_c C U, and the load
command cancels the RC branch's steady current at INV1's droop frequency w_1:
    i_load = conj(S / 3V) - (j w_1 C + w_1^2 C^2 R_a) V / (1 + w_1^2 C^2 R_a^2).
Without the aid a constant-PQ load behind pure inductors diverges (negative incremental resistance),
in this model and in PSIM (guide §6 step 3). QS has no aid, as the engine.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

if "--inner" in sys.argv:  # the outer call only re-launches under the backend venv
    import numpy as np
    from scipy.optimize import fsolve

VARIANTS = ("QS", "A1", "A1A4", "A1A4_C100")
AID = {"A1": (50e-6, 1.0), "A1A4": (50e-6, 1.0), "A1A4_C100": (100e-6, 1.0)}  # C (F), R_a (ohm)
DROOP_BAND_HZ = 25.0  # droop-loop modes of D2-LR sit at 5-12 Hz; network modes near 50 Hz


class Model:
    def __init__(self, net, omega_nom: float, variant: str) -> None:
        from mgengine.m1 import solve_m1

        self.net, self.variant = net, variant
        self.bi = {b: k for k, b in enumerate(net.buses)}
        inv = net.inverters
        self.nb = len(net.buses)
        self.inv_bus = [self.bi[i.bus] for i in inv]
        self.s_load = np.zeros(self.nb, dtype=complex)
        for ld in net.loads:
            self.s_load[self.bi[ld.bus]] += complex(ld.p_w, ld.q_var)
        br = self.branches(net)
        self.N, self.L = len(inv), len(br)
        used = {k for b in br for k in b[:2]}
        self.load_bus = [k for k in range(self.nb) if k in used and k not in set(self.inv_bus)]
        self.m = np.array([i.m_p_rad_s_per_w for i in inv])
        self.nq = np.array([i.n_q_v_per_var for i in inv])
        self.w_set = np.array([i.omega_set_rad_s for i in inv])
        self.v_set = np.array([i.v_set_v for i in inv])
        self.p_set = np.array([i.p_set_w for i in inv])
        self.q_set = np.array([i.q_set_var for i in inv])
        self.tau_p = np.array([float(i.tau_p_s) for i in inv])
        self.tau_q = np.array([float(i.tau_q_s) for i in inv])
        self.fr, self.to = [b[0] for b in br], [b[1] for b in br]
        self.R, self.X = np.array([b[2] for b in br]), np.array([b[3] for b in br])
        self.m1 = solve_m1(net)
        self.w_c = float(self.m1.omega_rad_s)
        self.Lh = self.X / (omega_nom if variant.startswith("A1A4") else self.w_c)
        self.aid_c, self.aid_r = AID.get(variant, (0.0, 1.0))
        self.na = len(self.load_bus) if self.aid_c else 0

    def branches(self, net):
        """RL branches; a bus with no inverter, no load and two branches joins them in series
        (one current through both, exact; KCL there would leave an index-2 DAE)."""
        br = [[self.bi[ln.from_bus], self.bi[ln.to_bus], ln.r_ohm, ln.x_ohm] for ln in net.lines]
        free = [k for k in range(self.nb) if k not in self.inv_bus and self.s_load[k] == 0]
        for k in free:
            at = [b for b in br if k in b[:2]]
            if len(at) != 2:
                raise ValueError(f"bus {net.buses[k]}: no load, no inverter, {len(at)} branches")
            a = at[0][0] if at[0][1] == k else at[0][1]
            c = at[1][1] if at[1][0] == k else at[1][0]
            br = [b for b in br if b not in at] + [[a, c, at[0][2] + at[1][2], at[0][3] + at[1][3]]]
        return br

    # z = [theta(N), Pf(N), Qf(N), I(L), U(na), V_load(nl)], complex parts as (re..., im...)
    def unpack(self, z):
        N, L, na, nl = self.N, self.L, self.na, len(self.load_bus)
        th, pf, qf = z[:N], z[N : 2 * N], z[2 * N : 3 * N]
        k = 3 * N
        out = []
        for n in (L, na, nl):
            out.append(z[k : k + n] + 1j * z[k + n : k + 2 * n])
            k += 2 * n
        return (th, pf, qf, *out)

    def rhs(self, z, w_c: float):
        """[dtheta, dPf, dQf, L dI/dt, C dU/dt, load-bus current balance], complex as (re, im)."""
        th, pf, qf, i_l, u, v_l = self.unpack(z)
        V = np.zeros(self.nb, dtype=complex)
        V[self.inv_bus] = (self.v_set - self.nq * (qf - self.q_set)) * np.exp(1j * th)
        V[self.load_bus] = v_l
        i_net = np.zeros(self.nb, dtype=complex)  # current leaving each bus into the lines
        np.add.at(i_net, self.fr, i_l)
        np.add.at(i_net, self.to, -i_l)
        s_inv = 3.0 * V[self.inv_bus] * np.conj(i_net[self.inv_bus]) + self.s_load[self.inv_bus]
        w = self.w_set - self.m * (pf - self.p_set)
        dl = V[self.fr] - V[self.to] - (self.R + 1j * w_c * self.Lh) * i_l
        lb = self.load_bus
        i_load = np.conj(self.s_load[lb] / (3.0 * v_l))
        du = np.zeros(0, dtype=complex)
        if self.na:
            c, r, w1 = self.aid_c, self.aid_r, w[0]
            i_load = (
                i_load
                + (v_l - u) / r
                - (1j * w1 * c + w1**2 * c**2 * r) * v_l / (1 + (w1 * c * r) ** 2)
            )
            du = (v_l - u) / r - 1j * w_c * c * u
        bal = i_net[lb] + i_load
        return np.concatenate((w - w_c, (s_inv.real - pf) / self.tau_p, (s_inv.imag - qf) / self.tau_q,
                               dl.real, dl.imag, du.real, du.imag, bal.real, bal.imag))  # fmt: skip

    def m1_point(self):
        """z at the M1 operating point (angles in the M1 reference, currents from Ohm's law at X)."""
        V = np.array(self.m1.v_v) * np.exp(1j * np.array(self.m1.theta_rad))
        i_l = (V[self.fr] - V[self.to]) / (self.R + 1j * self.X)
        th = np.angle(V[self.inv_bus])
        pf = self.p_set + (self.w_set - self.w_c) / self.m
        qf = self.q_set + (self.v_set - np.abs(V[self.inv_bus])) / self.nq
        v_l = V[self.load_bus]
        u = (
            v_l / (1 + 1j * self.w_c * self.aid_c * self.aid_r)
            if self.na
            else np.zeros(0, dtype=complex)
        )
        return np.concatenate((th, pf, qf, i_l.real, i_l.imag, u.real, u.imag, v_l.real, v_l.imag))

    def equilibrium(self):
        """Solve rhs = 0 with theta_1 fixed and w_c unknown; A1 and QS start and end at M1."""
        z0 = self.m1_point()

        def fun(u):
            z = np.concatenate((z0[:1], u[:-1]))
            return self.rhs(z, u[-1])

        u = fsolve(fun, np.concatenate((z0[1:], [self.w_c])), xtol=1e-13)
        res = float(np.max(np.abs(fun(u))))
        if not res < 1e-6:  # W, VAR, V and A rows: far below any compared quantity
            raise RuntimeError(f"no equilibrium: residual {res:.3g}")
        return np.concatenate((z0[:1], u[:-1])), float(u[-1])

    def eigenvalues(self):
        from mgengine.m4 import fd_jacobian

        z, w_c = self.equilibrium()
        J = fd_jacobian(lambda v: self.rhs(v, w_c), z)
        N, L, na = self.N, self.L, self.na
        dyn = list(range(3 * N, 3 * N + 2 * L + 2 * na))  # line currents, aid voltages
        alg = list(range(3 * N + 2 * L + 2 * na, z.size))
        qs = self.variant == "QS"
        nx = 3 * N + (0 if qs else len(dyn))
        order = list(range(3 * N)) + (alg + dyn if qs else dyn + alg)
        J = J[np.ix_(order, order)]
        scale = np.ones(z.size)
        if not qs:  # L dI/dt and C dU/dt rows -> derivatives
            scale[3 * N : nx] = 1.0 / np.concatenate((self.Lh, self.Lh, [self.aid_c] * 2 * na))
        J = J * scale[:, None]
        A = J[:nx, :nx] - J[:nx, nx:] @ np.linalg.solve(J[nx:, nx:], J[nx:, :nx])
        eig = np.linalg.eigvals(A)
        return eig[np.abs(eig) > 1e-6 * np.max(np.abs(eig))], z, w_c  # drop the rotation mode


def droop_mode(eig):
    band = [e for e in eig if abs(e.imag) / (2 * np.pi) < DROOP_BAND_HZ and e.imag >= 0]
    return max(band, key=lambda e: e.real)


def load(path: Path):
    from mgapp.adapters.real_engine.convert import network, omega_nom
    from mgapp.domain.entities import ProjectSnapshot

    snap = ProjectSnapshot.model_validate(json.loads(path.read_text(encoding="utf-8"))["snapshot"])
    return network(snap), omega_nom(snap)


def check(path: Path) -> None:
    """QS reproduces M4a (relative angles, rotation mode dropped); A1 equilibrium equals M1."""
    from mgengine.m2 import Limits
    from mgengine.m4 import solve_m4a

    net, w_nom = load(path)
    eng = np.sort_complex(np.array(solve_m4a(net, Limits(), w_nom).eigenvalues))
    qs = np.sort_complex(Model(net, w_nom, "QS").eigenvalues()[0])
    assert eng.size == qs.size and np.allclose(qs, eng, rtol=1e-5, atol=1e-6), (eng, qs)
    a1 = Model(net, w_nom, "A1")
    z, w_c = a1.equilibrium()
    assert abs(w_c - a1.w_c) < 1e-9 and np.allclose(z, a1.m1_point(), atol=1e-6), (
        "A1 equilibrium != M1"
    )
    print(f"ok  {path.name}: QS = M4a ({eng.size} eigenvalues), A1 + aid equilibrium = M1")


def inner(argv: list[str]) -> int:
    rec = Path(__file__).resolve().parent.parent / "validation" / "records"
    if argv[:1] == ["--check"]:
        for p in [rec / "d2-lr_M1.mgrun.json", *sorted(rec.glob("BT_km1_*_M1.mgrun.json"))]:
            check(p)
        return 0
    rows = []
    for a in argv:
        net, w_nom = load(Path(a))
        row = {"record": Path(a).name}
        for v in VARIANTS:
            eig = Model(net, w_nom, v).eigenvalues()[0]
            d = droop_mode(eig)
            row[v] = {"sigma_per_s": float(d.real), "freq_hz": float(d.imag / (2 * np.pi)),
                      "max_real_per_s": float(max(eig.real))}  # fmt: skip
        rows.append(row)
        print(json.dumps(row))
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["--inner"]:
        return inner(argv[1:])
    import subprocess

    from _common import BACKEND, uv

    args = [a if a.startswith("--") else str(Path(a).resolve()) for a in argv]
    cmd = [
        uv(),
        "run",
        "--project",
        str(BACKEND),
        "python",
        str(Path(__file__).resolve()),
        "--inner",
        *args,
    ]
    return subprocess.call(cmd, cwd=BACKEND)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
