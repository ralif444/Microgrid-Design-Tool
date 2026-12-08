# PSIM step 3: building the layer-1 model, block by block

> Companion to `docs/PSIM_BUILD_GUIDE.md` §4 (written 2026-11-22). Steps 1 and 2 are done: the 26 REAL records are in `validation/records/` and the parameter files in `validation/out/layer1/<case>/params.txt` (and `layer2/`). This file tells you which PSIM blocks to place and how to wire them so that the schematic is the engine model of Doc 13 §2 (Eq. 13.1–13.4) and nothing else. Element names follow the PSIM 9 library; where the exact name, menu path or field in 9.1.4.400 was not verified it is marked **[check in PSIM]**: find the element with that function and note its real name in your build log.

## Ringkasan

Bangun tiga skematik (D1, D2 tanpa reaktor, D2 dengan reaktor) sekali saja, hanya memakai nama parameter dari `params.txt`. Setiap kasus cukup mengganti file parameter. Bagian 1–3 menyiapkan kontrol simulasi, file parameter, dan daftar blok. Bagian 4 membangun satu inverter (sensor, P dan Q, filter, droop, sudut, sumber tiga fase). Bagian 5–8 membangun saluran, beban daya konstan, pengukuran bus, dan frekuensi sistem. Bagian 9–11 merangkai topologi, menjalankan SS-01 sebagai uji pertama, lalu kasus berikutnya.

---

## 0. Rules for the whole build

1. **Never type a number that is in `params.txt`.** Every R, L, gain, set point, initial value, step size and time is a parameter name. The only literal numbers in the schematic are 0, 1, 2, 3 (inside `sqrt(2)`, `sqrt(3)`), the typed π constants of §3, the 50 µF load-bus aid of §6 and the simulation-control settings of §1.
2. **Names end in the element id**: `_INV1`, `_INV2`, `_LN1`, `_LR1`, `_L1`, `_B2`. Build INV1 completely, then copy it and replace `_INV1` by `_INV2` in every field (PSIM's find-and-replace or by hand; check every block).
3. **Use Labels for wiring** across the sheet (Elements → Other → Label [check in PSIM]): two nodes with the same label are connected. Label names used below: power nodes `B1a B1b B1c`, control signals `P_INV1`, `Pf_INV1`, `w_INV1`, …
4. **Probe names are the CSV column names** (§9). A wrong probe name gives `NOT_EXPORTED` in the compare.
5. **SI units everywhere**: V, A, W, VAR, Ω, H, s, rad/s. The control circuit carries plain numbers, so a power of 20 000 W is the number 20000.
6. Build **layer 1 first**. Layer 2 (guide §7) replaces only the source block of §4.6 after every layer-1 case passes.

## 1. Simulation control

Simulate → Simulation Control [check in PSIM]:

| Field | Value | Why |
|---|---|---|
| Time step | `1E-5` | Doc 13 §10, layer 1: 10⁻⁵ s or smaller |
| Total time | typed: `5` for `_M1` and TS, `4` for DR, `3` for SM | the field does not accept `t_end` (verified in 9.1.4); use the case's `t_end` from `params.txt` |
| Print time | `0` | export from the start; the initial state is compared |
| Print step | `50` | one output point every 50 steps = 0.5 ms (Doc 13 §5) [check in PSIM: the field counts time steps] |
| Load flag / save flag | off | every run starts from the M1 point in the file, not from a saved state |

Write the typed total time in the run metadata. Stage tests (§10) use `0.5`.

## 2. Parameter file

1. Place Elements → Other → Parameter File [check in PSIM] anywhere on the sheet.
2. Point it to the case file, e.g. `C:\Users\Rifky Alif\Documents\Microgrid-Design-Tool\validation\out\layer1\d1_M1\params.txt`.
3. The file starts with a `//` comment line. If PSIM rejects it [check in PSIM], do not edit the file: tell me and I change the generator.
4. A case change = point this element to another `params.txt`. Nothing else in the schematic changes.

## 3. Blocks you will need

| Function | PSIM element (library path) | Used in |
|---|---|---|
| Parameter file | Other → Parameter File | §2 |
| Label (named node) | Other → Label | everywhere |
| Ground | Power → Ground | sources, sensors |
| Resistor, inductor | Power → RLC Branches → Resistor, Inductor (or the three-phase RL branch) | §5 lines |
| Controlled voltage source | Sources → Voltage → Voltage-controlled (VCVS), gain 1; control input + to `ea/eb/ec`, input − to ground (verified) | §4.1, §4.6 |
| Controlled current source | Sources → Current → Voltage-controlled, gain 1; **the arrow is the current direction** (verified) | §6 load |
| Voltage sensor | Other → Sensors → Voltage Sensor, **gain 1** | §4.1, §6, §7 |
| Current sensor | Other → Sensors → Current Sensor, **gain 1** | §4.1, §5, §7 |
| Constant `zero` | Sources → Constant, Value `0` (fill the Value field, not only Name), label `zero` | unused math inputs |
| Math function block (expression of inputs and parameters) | Other → Function Blocks → Math Function (2-, 3-, 5- or 10-input) (verified in 9.1.4; not Sources → Voltage → Math Function, which has no inputs) | §4.2–4.6, §6–8 |
| Integrator with initial value | Control → Integrator: time constant 1, initial output = `P0_`/`Q0_`/`theta0_` name, reset flag 0 (verified) | §4.3, §4.5 |
| Summer, gain | Control → Computational Blocks → Summer, Proportional (only if you prefer them over the math block) | §4.3 |
| Step source (0 → 1 at a time) | Sources → Voltage → Step (V1 = 0, V2 = 1, T_step = `t_dist`), used as a control signal | §4.4, §4.8, §6 |
| Bidirectional switch + on/off controller | Switches → Bi-directional Switch; Other → Switch Controllers → On-Off Controller | §4.8 (TS-02) |
| Voltage probe (to SIMVIEW) | Other → Probes → Voltage Probe, node-to-ground; name = CSV column | §9 |

The math function block is used for every equation so the formulas read exactly as in Doc 13. Rules verified in 9.1.4:

- Fields: Expression f(x1..xn); leave every df/dx at 0.
- **`pi` is not defined.** `sqrt`, `sin` and Parameter File names work. Type the constants: 2π/3 = `2.094395102`, 1/(2π) = `0.1591549431`, 180/π = `57.29577951`. `atan2` is untested (fallback in §7).
- **Every input must be connected.** Wire unused inputs to the `zero` label; open inputs stop the run.
- **Sensors, not probes, feed the control circuit.** Probes only display; a current probe on an open branch gives a "floating" error. Every sensor gain is 1: a gain of 10 once gave P exactly 10 × too large.

## 4. One inverter (build INV1, then copy for INV2)

Layer 1: an ideal three-phase voltage source, no filter, no inner loop, no limiter, no virtual impedance (Doc 13 §2). Signals below are for INV1 at its own bus (B1 on D1, D2-AB, D2-LF; INV1T on D2-LR, D2S, D2H). Write the bus name you are on in place of `<bus>`.

### 4.1 Power stage and sensors

1. Three voltage-controlled voltage sources (gain 1, control − to ground), one per phase, their negative ends joined into a star point, the star point to ground.
2. From each source's positive end, a current sensor in series, then a Label `<bus>a`, `<bus>b`, `<bus>c`. **Sensor arrow from the source towards the bus**: current positive from inverter into the network (Doc 13 Eq. 13.4).
3. Three voltage sensors from `<bus>a/b/c` to ground. Outputs → labels `va_INV1`, `vb_INV1`, `vc_INV1`; current-sensor outputs → `ia_INV1`, `ib_INV1`, `ic_INV1`.

### 4.2 Active and reactive power (Eq. 13.4)

Two math blocks, inputs va, vb, vc, ia, ib, ic:

```
P_INV1 = va*ia + vb*ib + vc*ic
Q_INV1 = ((vb - vc)*ia + (vc - va)*ib + (va - vb)*ic) / sqrt(3)
```

Outputs → labels `P_INV1`, `Q_INV1`. These unfiltered values are also what you export (§9): the engine reports the network injection, not the filtered value.

### 4.3 Power filters (Eq. 13.1), with the M1 initial value

Build each as an integrator loop so the initial value is set exactly:

```
dPf = (P_INV1 - Pf_INV1) / tau_p_s_INV1     (math block, inputs P_INV1, Pf_INV1)
Pf_INV1 = integral(dPf), initial output = P0_INV1
dQf = (Q_INV1 - Qf_INV1) / tau_q_s_INV1
Qf_INV1 = integral(dQf), initial output = Q0_INV1
```

A first-order transfer-function block 1/(τs+1) is equivalent only if its initial state can be set to P0, Q0 [check in PSIM]; the integrator loop avoids the question.

### 4.4 Droop (Eq. 13.2) and the P* step

```
u_dist = step 0 → 1 at t_dist                     (one step source, shared by all blocks)
Pstar_INV1 = p_star_w_INV1 + dp_star_INV1*u_dist
Qstar_INV1 = q_star_var_INV1 + dq_star_INV1*u_dist
w_INV1 = w_star_rad_s_INV1 - mp_rad_s_per_w_INV1*(Pf_INV1 - Pstar_INV1)
V_INV1 = v_star_phase_v_INV1 - nq_v_per_var_INV1*(Qf_INV1 - Qstar_INV1)
```

`V_INV1` is the phase RMS voltage. `mp_…` and `nq_…` are already in three-phase totals (Doc 13 §3); do not multiply by 3 or √3. In every non-P* case `dp_star_INV1` is 0 in the file, so the same block serves every case.

### 4.5 Angle (Eq. 13.3, first part)

```
theta_INV1 = integral(w_INV1), initial output = theta0_INV1
```

θ grows to about 1 600 rad over 5 s; this is fine for a double-precision sine. Do not reset or wrap it.

### 4.6 Source signals (Eq. 13.3, second part)

Three math blocks, inputs `V_INV1`, `theta_INV1`, driving the three controlled sources of §4.1:

```
ea = sqrt(2)*V_INV1*sin(theta_INV1)
eb = sqrt(2)*V_INV1*sin(theta_INV1 - 2.094395102)
ec = sqrt(2)*V_INV1*sin(theta_INV1 + 2.094395102)
```

(2.094395102 = 2π/3; `pi` is not defined in the math block, §3.)

On INV2 multiply each by `(1 - trip_INV2*u_dist)` only if you use the switch-free trip of §4.8 option B.

### 4.7 Frequency output

```
f_INV1 = w_INV1 * 0.1591549431          (= 1/(2π))
```

This is the commanded frequency (not a PLL), as the engine reports it.

### 4.8 Trip (INV2, used by TS-02 only)

The engine removes INV2 at `t_dist` and keeps its bus and line or reactor in the network (Doc 13 §5, guide §4.4).

- **Option A (preferred, as the guide):** a current-zero breaker: two thyristors in anti-parallel per phase between INV2's current sensor and the node where its bus label and voltage sensors attach (B3 on D2, INV2T on D2LR), all gates driven by an On-Off Controller whose input is `on_INV2` = `1 - trip_INV2*u_dist` (§8). Gates off at `t_dist`; each thyristor stops at its next current zero, so INV2 is out within 10 ms without a spike. Declare it in `unmodelled_elements`. Built in the separate files `D2_TS02.psimsch` and `D2LR_TS02.psimsch` (§10). Run TS-02 last.
- **Option B (no switch):** multiply ea, eb, ec by `(1 - trip_INV2*u_dist)`. This shorts INV2's terminals to the star point instead of opening them, which is **not** what the engine does; use it only if option A cannot run, and declare it.

After the trip, INV2's P, Q and f are no longer meaningful: the engine reports P = Q = 0 and no frequency (the script ignores `f_INV2` after the trip).

## 5. Lines and reactors

Per line, per phase: a resistor `r_<line>` in series with an inductor `l_<line>`, between the two bus labels, e.g. LN1 phase a: `B1a — R (r_LN1) — L (l_LN1) — B2a`. No shunt element. LR1 and LR2 are built exactly the same way (`r_LR1`, `l_LR1`, …). A three-phase RL branch with the same R and L per phase is equivalent.

Inductors start at zero current unless an initial-current field exists [check in PSIM]; you may enter `I0_<line>` there only if the field takes a phase value, not an RMS one, so leave it at zero unless you are sure. On a stable design the start-up transient dies out in about 1 s.

## 6. Constant-PQ load (L1 at B2)

PSIM 9.0 has no constant-power element; if 9.1.4.400 has one, note it, but use this build so the load is the engine's load exactly at every frequency (guide §4.3).

1. Three voltage sensors `B2a/b/c` to ground → `va_B2`, `vb_B2`, `vc_B2`.
2. Load set points with the step:

```
PL = p_L1 + dp_L1*u_dist
QL = q_L1 + dq_L1*u_dist
```

3. **Load-bus aid (required, verified).** A bare current source behind a line inductor is numerically unstable in PSIM: the trapezoidal inductor plus PSIM's one-step control→power delay drove B2 to about 25 kV. Fix: **50 µF per phase from `B2a/b/c` to ground**, and cancel its 50 Hz current in the load command (last term below). This is a numerical aid of Doc 13 §10: declare it in `unmodelled_elements`.
4. Three 5-input math blocks, outputs `iLa`, `iLb`, `iLc`; x1–x3 = the bus voltages, x4 = `u_dist`, x5 = `w_INV1`. Phase a:

```
((p_L1+dp_L1*x4)*x1+(q_L1+dq_L1*x4)*(x2-x3)/sqrt(3))/(x1*x1+x2*x2+x3*x3)+x5*50e-6*(x2-x3)/sqrt(3)
```

   with x1, x2, x3 = `va_B2`, `vb_B2`, `vc_B2`. Phase b: x1, x2, x3 = `vb_B2`, `vc_B2`, `va_B2`. Phase c: `vc_B2`, `va_B2`, `vb_B2`. The first term is Eq. 13.4 inverted (Σ v·i = PL, Q = QL); the last term supplies the capacitor's current, so the network sees the sheet load. The capacitor value and the `50e-6` must always match.
5. Three voltage-controlled current sources, gain 1, from `B2a/b/c` to ground. **The arrow is the current direction: arrow from bus to ground**, `iLa` on control +, ground on control −. Do not reverse it: an earlier "opposite sign" reading was an artefact of a step-alternating numerical mode, not the arrow.
   **D2LR files: damp the aid.** With the reactors, the 50 µF forms an LC at about 1.7 kHz with only about 25 mΩ of damping, and the constant-power load (about −6.9 Ω per phase) drives it: B1–B3 fill with kV "noise" (the 1.7 kHz aliased by the 0.5 ms print step). Fix: **1 Ω in series with each 50 µF** (Z0 ≈ 1.9 Ω), and replace the last term of the load expression by `+(x5*50e-6*(x2-x3)/sqrt(3)-x5*x5*2.5e-9*x1)/(1+x5*x5*2.5e-9)` (the RC branch's exact 50 Hz current; 2.5e-9 = C²·R). Python check (`%TEMP%\b2sim\sim_lr.py`, stiff sources, 1–2 step delay): stable, P −43/−87 W and Q +85/+170 VAR at B2. D2S and D2H were not stable with this aid in that check (200–500 µF with 1 Ω was); re-check there.
6. **D-121 check:** run SS at 50 µF and again at 100 µF (change the capacitor and every `50e-6`). The case stays layer 1 only if the difference is below the layer-1 tolerance.

**Residual from the delay (measured 2026-12-06):** PSIM's one-step control-to-power delay makes the load current lag by ω·Δt, so the inverter Q sits about P_load·ω·Δt above the engine: D1 +62.6 VAR at 10 µs (inside the 100 VAR tolerance). Every steady error halves at 5 µs (D1 Q +31.3 VAR; D2-LR summed Q +84.3 → +41.9 VAR; `validation/RESULTS_LAYER1.md` F2). Use 5 µs or smaller where a dynamic comparison divides this offset by a small excursion (DR on D2-LR). The capacitor size does not change it (D-121 reruns).

## 7. Bus voltages, angles and line currents

For **every bus** (B1, B2, B3, INV1T, INV2T as present) three voltage sensors to ground, then:

```
V_<bus> = sqrt(va^2 + vb^2 + vc^2)                         (V line-to-line RMS, balanced set)
alpha_<bus> = (2*va - vb - vc)/3
beta_<bus> = (vb - vc)/sqrt(3)
A_<bus> = 57.29577951*atan2(beta_<bus>*alpha_B1 - alpha_<bus>*beta_B1,
                            alpha_<bus>*alpha_B1 + beta_<bus>*beta_B1)
```

Build A_<bus> as one 10-input math block: x1–x3 = the B1 voltages, x4–x6 = that bus's voltages, x7–x10 = `zero`. `A_B1` is 0 by definition (export it anyway, as the constant 0). The single `atan2` gives the angle of the bus relative to **B1**, already wrapped to ±180°. `atan2` in the math block is untested: if it is rejected, compute the two arguments in two math blocks and feed Control → Computational Blocks → Arctangent 2, then a Proportional of 57.29577951.

For **every line and reactor** three current sensors (one per phase, in series anywhere along the line, arrow from the `from` bus to the `to` bus), then:

```
I_<line> = sqrt((ia^2 + ib^2 + ic^2)/3)                    (A, phase RMS)
```

Why these formulas: they are exact for a balanced three-phase set at every instant, so there is no averaging window and no half-cycle lag (guide §8).

## 8. System frequency

```
D1:          f_sys = f_INV1
D2 family:   f_sys = (f_INV1 + (1 - trip_INV2*u_dist)*f_INV2) / (2 - trip_INV2*u_dist)
```

D2 build: a 2-input block `on_INV2` = `1-trip_INV2*x1` (x1 = `u_dist`, x2 = `zero`), then a 3-input block `(x1+x3*x2)/(1+x3)` with x1 = `f_INV1`, x2 = `f_INV2`, x3 = `on_INV2`. Same formula.

The engine's system frequency is the mean commanded frequency of the inverters in service; after the TS-02 trip it is INV1 alone. The transient class is judged on `f_sys`.

## 9. Probes = CSV columns

Place one voltage probe on each signal below, named exactly as written. These are the only columns the comparison reads.

| Design | Columns |
|---|---|
| D1 | `f_sys f_INV1 P_INV1 Q_INV1 V_B1 V_B2 A_B1 A_B2 I_LN1` |
| D2-AB, D2-LF | `f_sys f_INV1 f_INV2 P_INV1 Q_INV1 P_INV2 Q_INV2 V_B1 V_B2 V_B3 A_B1 A_B2 A_B3 I_LN1 I_LN2` |
| D2-LR, D2S, D2H | as D2-AB plus `V_INV1T V_INV2T A_INV1T A_INV2T I_LR1 I_LR2` |

Probes are display only: every signal they show must come from a sensor and math block, not from a probe on the power circuit. Delete stage-test probes before the final run. SIMVIEW adds `Time` itself. Close and reopen SIMVIEW Measure after each run; it once showed stale values. Export from SIMVIEW as text or CSV [check in PSIM: File → Save As, text format]; do not edit the file.

## 10. Assemble the three schematics

| Schematic | Contents | Inverter buses |
|---|---|---|
| `D1.psimsch` | INV1, LN1, L1, buses B1 B2 | INV1 at B1 |
| `D2.psimsch` (D2-AB, D2-LF) | INV1, INV2, LN1, LN2, L1, buses B1 B2 B3 | INV1 at B1, INV2 at B3 |
| `D2LR.psimsch` (D2-LR, D2S, D2H) | as D2 plus LR1, LR2 and buses INV1T, INV2T | INV1 at INV1T, INV2 at INV2T |
| `D2_TS02.psimsch` (`d2_TS-02`) | D2 plus the INV2 breaker of §4.8 | as D2 |
| `D2LR_TS02.psimsch` (`d2-lr_TS-02`) | D2LR plus the INV2 breaker of §4.8 | as D2LR |

Build D1 first. Make D2 by copying D1, adding INV2 (copy of INV1 renamed), LN2 and B3. Make D2LR by inserting the two reactor lines and terminal buses. Save each in `C:\Users\Rifky Alif\Documents\PSIM\projects\`.

### 10.1 Staged build (every schematic)

Build one part, test it against numbers from `params.txt` (the record is the authority), fix it, then move on. Stage tests run 0.5 s.

| Stage | Build | Test | D1 pass |
|---|---|---|---|
| 0 | Parameter File, Simulation Control (§1), `zero`, step `u_dist` | – | – |
| 1 | Inverter power stage (§4.1) | 10 Ω per phase bus → ground | balanced, 120° apart |
| 2 | P, Q, filters, droop, θ, ea/eb/ec, f (§4.2–4.7) | same 10 Ω | P ≈ 3·254.03²/10 = 19 360 W, Q ≈ 0, V → 254.03 V, f → 49.846 Hz, flat |
| 3 | Line (§5) | 10 Ω moved to the far bus | line current = inverter current |
| 4 | Load with the aid (§6) | `_M1` params | clean sine at B2; P ≈ 20 112 W, Q ≈ 8 006–8 130 VAR, f ≈ 49.840 Hz |
| 5 | Measurements (§7–8) | `_M1` params | V and I flat, A_B2 ≈ +0.096° |
| 6 | Probes (§9), test probes deleted | – | – |
| 7 | Full run, export, compare (§11) | – | all PASS, angles REPORTED |

### 10.2 D2.psimsch (D2-AB `d2_*`, D2-LF `d2-lf_M1`)

Topology: INV1 @ B1, INV2 @ B3, LN1 B1→B2, LN2 B2→B3, L1 @ B2 (`d2_M1/sheet.json`). Do D1 stage 5 before copying, so the measurements are built once.

1. **Copy.** Save D1 as D2; Parameter File → `d2_M1\params.txt`.
2. **INV2 (stages 1–2).** Copy the whole INV1 group; rename every `_INV1` to `_INV2` (parameters, labels, `P0_/Q0_/theta0_INV2`, `w_INV2`, `f_INV2`); bus labels `B3a/b/c`. Keep one `u_dist` and one `zero`. Test alone into 10 Ω at B3 (LN2 not yet wired): P ≈ 19 360 W, Q ≈ 0, V → 254.03 V, f → 49.806 Hz (INV2's mp = 6.283e-5).
3. **LN2 (stages 3–4).** Remove the 10 Ω; per phase `B2x` → current sensor (B2→B3) → `r_LN2` → `l_LN2` → `B3x`, outputs `ia/ib/ic_LN2`. The B2 load and its aid are unchanged (x5 stays `w_INV1`). B2 now has two inductive lines: re-check that it starts flat. **Test on `d2-lf_M1`, not `d2_M1`:** D2-AB grows at +25.3 s⁻¹ (11.3 Hz, guide §1, D-123), so it cannot hold its M1 point long enough to check the build. Pass on `d2-lf_M1`: f 49.8890 Hz; INV1 16 650.9 W / 3 516.0 VAR; INV2 11 100.6 W / 7 383.6 VAR.
4. **f_sys** as §8 (D2 build).
5. **Measurements (stage 5).** V_B3 and A_B3 from INV2's sensors (`va_INV2…`, they sit at B3), I_LN2 from `ia/ib/ic_LN2`. Pass on `d2-lf_M1`: V B1/B2/B3 437.94/428.08/433.50 V, I LN1/LN2 22.44/17.76 A, A_B2/A_B3 +0.2091°/−0.2229°.
6. **Probes** as §9 D2 row; 5 s run on `d2-lf_M1`; `steady` compare against `records\d2-lf_M1.mgrun.json` (the D2 schematic's PASS gate). Then `d2_M1` (SS-02 on D2-AB): run and export, **reported only**: the time until any V or f deviates 10 % from its M1 value (guide §1).
7. **Trip (§4.8)** only before TS-02.

Q tolerance on `d2-lf_M1`: 55.2 VAR on INV1, 93.8 VAR on INV2 (policy v2). The delay residual of §6 will use part of it.

D2-AB is the unstable design (Doc 13 §5, D-123): growth is expected in every D2-AB case, SS included. D2-LF uses the same schematic with its own `params.txt`.

### 10.3 D2LR.psimsch (D2-LR `d2-lr_*`, D2S `d2s_M1`, D2H `d2h_M1`)

Topology: INV1 @ INV1T, INV2 @ INV2T, LR1 INV1T→B1, LR2 INV2T→B3, plus all of D2.

1. Save D2 as D2LR. Rename the inverter bus labels to `INV1Ta/b/c`, `INV2Ta/b/c`.
2. Add LR1 (`r_LR1`, `l_LR1`) and LR2 (`r_LR2`, `l_LR2`) as §5, current sensors `ia/ib/ic_LR1…`.
3. Add voltage sensors at B1 and B3 (`va_B1…`, `va_B3…`); the inverter sensors now measure INV1T, INV2T. The angle reference stays **B1**: every A_ block takes `va_B1…` as x1–x3. `theta0_INV1` is no longer 0.
4. Extra measurements and probes: `V_INV1T V_INV2T A_INV1T A_INV2T I_LR1 I_LR2`.
5. Pass on `d2-lr_M1`: f 49.8909 Hz; INV1 16 372.3 W / 6 470.8 VAR; INV2 10 914.9 W / 4 656.2 VAR; V B1/B2/B3 434.77/433.05/434.37 V; V INV1T/INV2T 436.20/435.90 V; I LN1/LN2/LR1/LR2 23.30/15.72/23.30/15.72 A. D2S and D2H carry 65.2 kW and 108.7 kW: re-check the load-bus aid and the Q delay residual there.

**Checklist before the first run (per schematic):**

- [ ] Parameter File points to the right `params.txt`
- [ ] No literal number that exists in `params.txt`
- [ ] Every `_INV2` field renamed on the copied inverter (search the schematic for `_INV1` on the INV2 side)
- [ ] Current sensors: inverter → bus, from → to, load bus → load
- [ ] Integrator initial values: `P0_`, `Q0_`, `theta0_` of the right inverter
- [ ] All probes of §9 present and named exactly
- [ ] Simulation control as §1

## 11. First run: SS-01 on D1

1. Parameter file: `validation\out\layer1\d1_M1\params.txt`. Run.
2. Look at SIMVIEW before exporting. Values to expect at the end of the run (from that file): `f_sys` ≈ 49.840 Hz (`f0`), `P_INV1` ≈ 20 112 W (`P0_INV1`), `Q_INV1` ≈ 8 006 VAR, `V_B1` ≈ 433.07 V, `V_B2` ≈ 430.95 V, `I_LN1` ≈ 28.86 A. If the start is not flat or the end differs clearly, check §4.3 initial values, the `mp`/`nq` names and the sensor directions before anything else.
3. Export to `C:\Users\Rifky Alif\Documents\PSIM\output\SS-01_D1_L1_run01.csv` and write the metadata sidecar (guide §5 step 4).
4. Compare, from `validation\`:

```powershell
..\engine\.venv\Scripts\python -m m5 steady records\d1_M1.mgrun.json "C:\Users\Rifky Alif\Documents\PSIM\output\SS-01_D1_L1_run01.csv" 1
```

Every row should read PASS (angles REPORTED). Send me the output if anything fails.

## 12. Every other case

Change only the Parameter File path (and the total time if it is typed), run, export, compare with the command of guide §6. Folder names in `validation\out\layer1\` match the records: `d2-lr_M1` for SS-02 on D2-LR, `d2-lr_SM-01`, `d2_TS-02`, and so on. Order (Doc 13 §10): SS-01 → SS-04, then SM, DR, TS-01, TS-03, TS-02 last. On D2-AB expect the oscillation to grow even before 1 s (Doc 13 §5, D-123): that is the expected behaviour, not a build error.

## 13. Layer 2 (switching model)

Layer 2 replaces each ideal source of §4 by one subcircuit (PWM bridge, LCL, inner loops, limiter; Doc 13 §7) and runs only the D-128 subset (Doc 13 §5). Everything not named here is as layer 1.

### 13.1 Files

All in `validation\out\layer2\` (gitignored: back it up by hand).

| File | Folder | Role |
|---|---|---|
| `INV_L2.psimsch`, `INV2_L2.psimsch` | `d1_M1\` | Inverter subcircuits (`_INV1` / `_INV2` names). **Do not move or rename**: every case file links to them there. |
| `D2_L2.psimsch`, `D2LR_L2.psimsch` | `d1_M1\` | Masters; edit these, then Save As the case files again |
| `D2LR_L2_SS02`, `D2LR_L2_DR01`, `D2LR_L2_SM01`, `D2_L2_SM01` | the case's folder | One file per run: own Parameter File and total time |
| `D1_L2.psimsch`, `INV_L2_test`, `INV_L2_sub_test` | `d1_M1\` | Build history only (D1 is not run in layer 2) |

### 13.2 Inverter subcircuit

1. **Ports (9, placed by hand).** `Ta Tb Tc` (power, after $L_c$), then outputs `P Q f V vcd LIM`. Do not use automatic subcircuit creation: it makes a port for every label.
2. **Bridge.** Two DC sources `v_dc_INVx/2` in series; their midpoint to ground through **1 MΩ** (`Rmid`), not a hard ground, so no zero-sequence current flows through the grounded load aid. Six IGBTs, each driven by an On-Off controller; upper switches from the comparator, lower from a NOT gate.
3. **PWM.** Carrier: triangular, `fs_hz_INVx`, peak-to-peak 2, offset −1 (±1). Modulating signal = source voltage × `2/v_dc` (P block, 0.0021053 at 950 V: change it if $V_{dc}$ changes). **One Unit Delay at 16 000 Hz (2·fs) before each comparator, and no ZOH anywhere else**: one sample gives 31.0° margin, two are unstable (Doc 13 §7).
4. **LCL.** `rf`+`lf` per phase, `cf` in star (floating star point), `rlc`+`lc` to the port. Sensors: `Ilf` (inverter-side current), `vca/vcb/vcc` (capacitor), `Io` (output current, after $C_f$).
5. **dq transform** (power-invariant, sin-aligned, angle = `Angle` output): d = `0.8164965809*(x1*sin(x4)+x2*sin(x4-2.094395102)+x3*sin(x4+2.094395102))`, q the same with `cos`.
6. **Current loop.** Error `ild*−ild` → **Integrator (gain 1, initial 0)** → `MF_vid = -w_star*lf_h*x3+kpc*(x1-x2)+kic*x4` (q: `+w_star*lf_h*x3`). A bare `x1-x2` without the integrator was the stage-4 instability.
7. **Voltage loop.** `vod_ref = sqrt(3)*x1` (from V), `voq_ref = 0`; error → anti-windup gate → Integrator → `MF_ildref = f_ff*x1-w_star*cf_f*x2+kpv*x3+kiv*x4` (q: `+w_star*cf_f*x2`).
8. **Limiter.** `imag = sqrt(x1*x1+x2*x2)`, `Llim = sqrt(3)*i_limit_a_rms_INVx`, comparator `COMP4` (imag vs Llim) = `LIM`; scaling of each reference `x1*(1+x3/(x2+1e-9)-abs(1-x3/(x2+1e-9)))/2`; anti-windup `x1*(1-x2)` on both voltage-loop integrator inputs.
9. **Power and droop.** P, Q at the port (§4.2 formulas, `Io` currents). Filters with the **freeze**: Step `u_rel` 0→1 at 0.3 s inside the subcircuit, filter input `(x1-x2)*x3/tau_p_s_INVx` (Q: `tau_q_s_INVx`), integrators initial `P0_`/`Q0_`. Droop, angle (`theta0_`) and `f` as §4.4–4.7.

### 13.3 Main sheet changes against layer 1

1. Each inverter = the subcircuit, power ports on its bus (D2-AB: B1, B3; D2-LR: INV1T, INV2T). Output labels `P_INVx Q_INVx f_INVx V_INVx vcd_INVx LIM_INVx`; labels with the same name join, so INV2's pins must carry `_INV2`.
2. `w_INV1 = x1*6.283185307` from `f_INV1` (load x5).
3. **Load** (§6) with three changes: a Step `u_on` 0→1 at **0.1 s** multiplying each load current (`x1*x2` blocks before the controlled sources); denominator `+1`; aid **1 Ω in series with each 50 µF**, load formula (phase a; b and c rotate x1–x3):

```
((p_L1+dp_L1*x4)*x1+(q_L1+dq_L1*x4)*(x2-x3)/sqrt(3))/(x1*x1+x2*x2+x3*x3+1)+(x5*50e-6*(x2-x3)/sqrt(3)-x5*x5*2.5e-9*x1)/(1+x5*x5*2.5e-9)
```

4. Probes: the §9 row plus `LIM_INV1 LIM_INV2`.
5. Simulation control: time step **1.25E-6**, print step **400** (0.5 ms), total time per case (§13.5).

### 13.4 Rules learnt in 9.1.4 (check every netlist)

- A math formula is cut at its first space: **no spaces**.
- Simulate → Generate Netlist File after every edit. A node that appears only once is floating; `.SUB` lines list 9 ports; `.FILE` and `.TIME` are the first two lines.
- After Save As, regenerate the netlist once: S1/S2 must appear expanded (`S1.Vdc_pn …`).
- Read averages only in windows after the release (≥ 0.55 s), never from 0.

### 13.5 Runs (D-128 order)

From `validation\`, CSV in `C:\Users\Rifky Alif\Documents\PSIM\output\`, a metadata sidecar per run (guide §5 step 4; aids: load gate, denominator guard, droop freeze, 1 Ω + 50 µF; time step 1.25 µs).

| Tier | File | Total time | Compare |
|---|---|---|---|
| A | `D2LR_L2_SS02` | 1.5 s | `python -m m5 steady records\d2-lr_M1.mgrun.json CSV 2` |
| A | `D2_L2_SM01` | until `LIM` first = 1 or collapse, ≤ 1.5 s | `python -m m5 eig records\d2_M4a.mgrun.json CSV 2 SIGNAL T_FROM T_TO` on the growth window; class UNSTABLE vs UNSTABLE if the trust rule fails |
| B | `D2LR_L2_DR01` | 2.5 s | `series records\d2-lr_DR-01.mgrun.json CSV 2`, then `mode` beside it |
| C | `D2LR_L2_SM01` | 2.0 s | `mode records\d2-lr_SM-01.mgrun.json CSV 2` |
| C | SM-01-NLC (D2-AB, no $L_c$) | as SM-01 | only if SM-01 D2-AB comes out damped or stable |
| D | TS-01 D2-LR | 5 s | optional; check the load aid at 108.7 kW first (Doc 13 §10) |

Write `..\engine\.venv\Scripts\python` for `python`. Expect D2-AB to grow from the 0.3 s release (+25.3 s⁻¹), before the 1 s step (D-123).

### 13.6 Build checks passed

| Check | Result |
|---|---|
| Test bench 10 Ω, stages 4–6 (2026-12-02) | Current loop, voltage loop, limiter, droop; P 19 329 W, f 49.846 Hz |
| D1_L2, 0.9–1 s (2026-12-03, before the freeze) | f 49.83999 Hz, P 20 108 W, Q 8 013 VAR, V_B1 432.16 V, I_LN1 28.92 A: inside the layer-2 tolerances |
| D2_L2 on `d2-lf_M1`, 0.25–0.3 s (frozen) | Q, V inside; P split +302/−290 W (expected while frozen, Doc 13 §10); after release the D2-LF mode grows, as predicted |
| D2LR_L2 on `d2-lr_M1`, 0.55–0.6 s | f +0.00003 Hz, P +16/+10 W, Q +24/+1 VAR, V B1–B3 −0.47 V, V INV1T +0.03 V: inside |

## Log

| Date | Change |
|---|---|
| 2026-11-22 | Created; parameter files now define every disturbance name (zero when unused) so one schematic per topology runs every case. |
| 2026-11-26 | Corrections verified while building D1 in 9.1.4: math-block path and rules (no `pi`, all inputs wired, `zero` constant), typed total time, VCVS/VCCS and sensor gains, integrator fields, load arrow, 50 µF load-bus aid with current cancellation, expected Q delay residual, SIMVIEW refresh. Added staged build and D2/D2LR recipes (§10.1–10.3). |
| 2026-12-06 | §13 layer 2: subcircuit (9 ports, Rmid, one Unit Delay, integrators, limiter, LIM flag, droop freeze), main-sheet changes (load gate, denominator guard, 1 Ω aid), 9.1.4 rules, case files and D-128 runs, build checks. |
