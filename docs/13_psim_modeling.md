# 13 — PSIM modelling basis for offline validation (M5)

> Doc 13 of the doc set (added 2026-11-01, streamlined 2026-11-19, D-121). Inputs: final seminar-proposal manuscript (`Seminar.pdf`; Tabel 3.4, subbab 3.8, 4.5.3, Tabel 4.13–4.14, Gambar C.7a–C.7b, work packages 1.6.1–1.6.6), Doc 8 §7, sources in `docs/CASE_DATA_SOURCES.md` §2 and §4. The manuscript wins on any conflict. The user builds and runs the PSIM models. Layer 1 is closed (2026-12-06, D-131, D-132): results in `validation/RESULTS_LAYER1.md`, archive `validation/archive_layer1.json`; layer 2 runs the D-128 subset. Equations are allowed (user decision 2026-11-01).

## Ringkasan

Dokumen ini menjelaskan dasar pemodelan PSIM untuk memvalidasi mesin perhitungan secara luring (M5). PSIM berperan sebagai pembanding, bukan sumber kebenaran: perbandingan antarmodel adalah validasi yang relatif lemah dan galat bersama antara mesin dan model PSIM tetap mungkin. Validasi memakai dua lapis: lapis 1 adalah model rata-rata yang strukturnya setara dengan mesin (menguji galat numerik serta asumsi A1 dan A4), lapis 2 adalah model pensakelaran rinci dengan PWM, filter LCL, kalang dalam, tunda pengukuran, dan pembatas arus (menguji asumsi inverter ideal A2). Sebelas kasus dalam empat keluarga dijalankan pada rancangan acuan dari katalog: D1, D2 apa adanya (D2-AB, tidak stabil sinyal kecil), D2-LR (D2 dengan reaktor kopling, stabil), D2S dan D2H (dibebani di atas D2-LR), serta D2-LF (panjang penyulang acuan). Kasus dinamik dijalankan pada D2-AB sebagai kasus ketidakstabilan dan pada D2-LR sebagai perbandingan numerik penuh. Lapis 1 menjalankan semua kasus, sedangkan lapis 2 hanya subset bertingkat yang menguji A2 (D-128, §5) karena simulasi pensakelaran lambat. Setiap kasus dibangun dari RunRecord REAL yang sama dengan masukan mesin, tanpa penyetelan parameter bersama; ambang lulus dan kriteria settling dibekukan sebelum PSIM dijalankan.

---

## 1. Role of PSIM and limits of the evidence

| Item | Statement | Source |
|---|---|---|
| Role | PSIM is a comparator, not ground truth. | Manuscript 3.8, Tabel 3.4 |
| Strength | Model-to-model comparison is a relatively weak form of validation; PSIM is a reference simulator, not field measurement. | Manuscript 3.8 [49] |
| Residual limitation | A common-mode error shared by the engine and the matched PSIM model (same simplifying assumptions) cannot be detected and is reported even when results agree. | Manuscript 3.8 [69]; Doc 8 §7 |
| Position in the V&V hierarchy | Level 3 (layer 1) and level 4 (layer 2) after level 1 (analytical oracle and hand calculation) and level 2 (literature cases). | Manuscript Tabel 3.4 |
| Outside the app | M5 runs as an offline script; no PSIM interface exists in the app (Won't). | Manuscript 4.1.2 |
| Tool and machine | PSIM Professional 9.1.4.400, Acer Nitro 16 (Ryzen 5 7535HS, 16 GB), Windows 11. | Manuscript Tabel 3.5 |

## 2. The two layers

| | Layer 1 — matched average model | Layer 2 — detailed switching model |
|---|---|---|
| Purpose | Isolate numerical error and the network assumptions A1 (quasi-static network) and A4 (frequency-independent X). | Isolate the effect of the ideal-inverter assumption A2 and of the measurement chain. |
| Inverter | Ideal three-phase controlled voltage source per inverter, driven by the same droop law and first-order power filters as the engine (Eq. 13.1–13.3). No PWM, no inner loop, no limiter, no virtual impedance (§4). | Two-level three-phase VSI with PWM, LCL output filter, cascaded voltage and current PI control in dq, the same outer droop loop (Eq. 13.1–13.3), sampling/measurement delay, current limiter. Ideal DC source (A2 kept on the DC side). |
| Lines and reactors | Series R and L per phase, $L = X/\omega^*$; no shunt. | Same as layer 1. |
| Loads | Constant PQ (controlled current source or a native constant-power element, declared). | Same as layer 1. |
| Structural differences that remain | Line-inductor dynamics (engine: algebraic network, A1); reactance follows actual frequency because L is fixed (engine: X fixed, A4). | All of layer 1, plus LCL, PWM, inner loops, delays and limiter (engine: ideal source, A2). |
| Cases | All eleven (§5). | Tiered subset only (§5, D-128). |
| Tolerance | Model-difference budget (manuscript Tabel 4.14, layer-1 column), §6. | Three times layer 1 (convention). |
| Parameter tuning | None: shared parameters are the sheet values. | None for shared parameters; layer-2-only parameters are declared and frozen before the run (§7). |

**Outer droop loop, identical in both layers** (manuscript Eq. 2.1, 2.7, 4.5), for inverter $i$:

$$\tau_{P,i}\,\dot P_{f,i} = P_i^{meas} - P_{f,i}, \qquad \tau_{Q,i}\,\dot Q_{f,i} = Q_i^{meas} - Q_{f,i} \tag{13.1}$$

$$\omega_i = \omega_i^* - m_{p,i}\,(P_{f,i} - P_i^*), \qquad V_i = V_i^* - n_{q,i}\,(Q_{f,i} - Q_i^*) \tag{13.2}$$

$$\dot\theta_i = \omega_i, \qquad v_{a,i} = \sqrt2\,V_i\sin\theta_i,\; v_{b,i} = \sqrt2\,V_i\sin(\theta_i - \tfrac{2\pi}{3}),\; v_{c,i} = \sqrt2\,V_i\sin(\theta_i + \tfrac{2\pi}{3}) \tag{13.3}$$

with $P^{meas}$, $Q^{meas}$ the three-phase totals at the inverter terminal (W, VAR; positive from inverter to network), $V$ the phase RMS voltage (V), $m_p$ in rad/(s·W) and $n_q$ in V/VAR referred to three-phase totals, as in the engine. Measurement in PSIM:

$$P = v_a i_a + v_b i_b + v_c i_c, \qquad Q = \frac{(v_b - v_c)\,i_a + (v_c - v_a)\,i_b + (v_a - v_b)\,i_c}{\sqrt3} \tag{13.4}$$

Three-phase totals avoid the per-phase conversion ($m_p^{phase} = 3\,m_p$); if a per-phase power block is used, the conversion is applied in the input sheet, never by hand.

## 3. Parameter map, engine ↔ PSIM

| Engine / contract quantity (unit) | PSIM element and value | Note |
|---|---|---|
| Nominal line voltage $V_{LL}$ (kV) | $V^* = V_{LL}/\sqrt3$ phase RMS (V) in the droop block | 440 V LL → 254.03 V phase (manuscript Tabel 4.7). |
| Nominal frequency $f^*$ (Hz) | $\omega^* = 2\pi f^*$ | 50 Hz. |
| $k_{P,i}$ (Hz/kW), $k_{Q,i}$ (kV LL/kvar) | $m_p = 2\pi\cdot10^{-3}\,k_P$ rad/(s·W), $n_q = k_Q/\sqrt3$ V(phase)/VAR | Doc 9 D-54 K74. D1: $m_p$ 5.000×10⁻⁵, $n_q$ 5.000×10⁻⁴. D2 INV1: 4.18879×10⁻⁵, 3.38712×10⁻⁴. D2 INV2: 6.28319×10⁻⁵, 5.08068×10⁻⁴. Entering $k_Q$ unconverted makes the voltage droop √3 too large. |
| $\tau_{P,i}$, $\tau_{Q,i}$ (s) | Two separate first-order low-pass filters | Not a PLL, not second order. |
| $P_i^*$, $Q_i^*$ | Droop block inputs | 0 in all cases except reference steps. |
| Cable line $r$, $x$ (Ω/km), length (km) | $R = r\,\ell$, $L = x\,\ell/\omega^*$ per phase | |
| Reactor line (`kind` REACTOR): L (mH), R (mΩ) per phase | Series R and L per phase, the datasheet values directly | ADR-017. BLOCK LR3 40-4/100: 0.30 mH, 1.43 mΩ; /70: 0.42 mH, 5.39 mΩ. |
| Load $P_k$, $Q_k$ (kW, kvar, three-phase) | Constant-PQ element or controlled current source | Declared in metadata `load_model`. |
| Rating $S_{r,i}$ (kVA) | Informative in layer 1 (no limiter); limiter base in layer 2 | Layer 1 must not saturate; check before running. |
| $\tau_{in}$ (s), optional M4a input | Derived from layer-2 inner-loop gains (§7) | Feeds indicator $r_{in}$ (manuscript 4.2.7). |
| Initial state | Equilibrium from the engine M1 (angles, $P_f$, $Q_f$, f, bus voltages, line currents) | Verified flat before the disturbance. |

**Engine outputs available for comparison** (M4b, engine 0.5.0, Doc 3 §6.9, D-121): system frequency, frequency per inverter, bus voltage (LL RMS) and angle per bus, P and Q per inverter, phase RMS current per line, max RoCoF and the transient class. Angles are referred to the first bus of the Project (D-49 K29), which is B1 on every reference design, the reactor designs included (INV1T is not the reference: it sits at +0.463° on D2-LR), as in M1; PSIM angles are referred to the same bus before comparing. M1 gives the same quantities at the operating point plus losses and loading.

## 4. Reference designs

Built from base-catalogue products (user decision 2026-11-19, Doc 9 D-116; Doc 14 D19). Rules:

- **Inverters**: TRUMPF TruConvert AC 3025 ×2 (50 kVA) for D1 and D2 INV2, ×3 (75 kVA) for D2 INV1; ratings and droop ranges from the base-catalogue entries (DERIVED from the operator's manual).
- **Droop**: one share of each unit's rating, so the sharing follows the ratings (Doc 12 Eq. 12.10–12.13): P–f 1 % and Q–V 10 % (catalogue maximum); $k_P = D_P f_n / (100\,S_r)$ Hz/kW, $k_Q = D_Q V_n / (100\,S_r)$ kV/kvar (TRUMPF manual pp. 107–108, $P_N = Q_N = S_r$). D1: 0.80 % and 9.84 %.
- **Loads**: D1 20 kW + 8 kvar; the D2 family at 21.74 % P and 8.70 % Q of 125 kVA.
- **Lines**: First Cable N2XY 0.6/1 kV 4 × 16 mm² (R 1.466 Ω/km at 90 °C, X 0.0748 Ω/km, 108 A in air at 30 °C), the smallest catalogue cable covering the largest unit's rated current (98.4 A). R/X ≈ 19.6.
- **Reactors** (D-119, ADR-017): one BLOCK LR3 40-4 line reactor per inverter, the parts the reactor sizing advice RS picks on D2.
- **Inverter model**: the TRUMPF manual names an integrated virtual impedance without a value; the engine and both PSIM layers model the inverter without it. The real unit adds damping of unknown size, so the as-built result is conservative for this product (thesis limitation).

| Design (file) | Topology | Lines and reactors | Load at B2 | Purpose |
|---|---|---|---|---|
| D1 (`d1`) | INV1@B1 — B2; INV1 50 kVA, $k_P$ 0.007958 Hz/kW, $k_Q$ 0.000866 kV/kvar | N2XY 4×16, 30.47 m | 20 kW, 8 kvar | Baseline, single inverter |
| D2-AB (`d2`) | INV1@B1 — B2 — INV2@B3; INV1 75 kVA ($k_P$ 0.006667, $k_Q$ 0.000587), INV2 50 kVA ($k_P$ 0.01, $k_Q$ 0.00088) | B1–B2 30.47 m, B2–B3 35.07 m (keep the line \|Z\| of the earlier designs) | 27.17 kW, 10.87 kvar (23.4 % of 125 kVA) | As built: sharing in proportion to rating; the instability case |
| D2-LR (`d2-lr`) | D2 with a terminal bus per inverter: INV1@INV1T — LR1 — B1, INV2@INV2T — LR2 — B3 | as D2, plus LR1 LR3 40-4/100 (0.30 mH, 1.43 mΩ, 100 A), LR2 LR3 40-4/70 (0.42 mH, 5.39 mΩ, 70 A) | as D2 | Stable counterpart; full numeric dynamic cases |
| D2S (`d2s`) | as D2-LR | as D2-LR | 65.22 kW, 26.09 kvar (2.4 ×) | Stressed |
| D2H (`d2h`) | as D2-LR | as D2-LR | 108.7 kW, 43.48 kvar (4.0 ×) | Near the limit |
| D2-LF (`d2-lf`) | as D2-AB on benchmark feeder lengths | B1–B2 175 m, B2–B3 140 m (CIGRE LV benchmark residential feeder; D-120) | as D2 | Realistic lengths without reactors |

All designs: 440 V LL, 50 Hz, $\tau_P = \tau_Q = 0.05$ s, $P^* = Q^* = 0$. The example Projects in `frontend/public/examples/` hold these values with each catalogue reference. The guided examples D2 and D2-LR carry the §5 disturbances as Transient presets and the §6 settling bands.

**Real Engine results (2026-11-19).**

| Design | M1 f (Hz) | Lowest bus (p.u.) | M4a | ζ_min (mode) |
|---|---|---|---|---|
| D1 | 49.83996 | 0.9794 | STABLE | — (two real eigenvalues ≈ −20 s⁻¹, no oscillatory mode) |
| D2-AB | 49.89088 | 0.9878 | UNSTABLE | −0.336 (+25.3 ± j71.0 s⁻¹, 11.3 Hz) |
| D2-LR | 49.89085 | 0.9842 (B2) | STABLE | 0.218 (6.15 Hz) |
| D2S | 49.73629 | 0.9609 | STABLE | 0.223 |
| D2H | 49.55684 | 0.9321 | STABLE | 0.229 |
| D2-LF | 49.88899 | 0.9729 | UNSTABLE | −0.044 (3.76 Hz) |

D2-AB is unstable because the short, strongly resistive cables couple the two inverters too tightly (participation mainly δ of INV2 and the P filters; every catalogue cable is unstable at the D2 lengths; N2XY 4×16 becomes stable only between 152 m and 305 m per line, D-118). **User decision 2026-11-19: keep the cable and validate the instability.** D2-LF shows that benchmark lengths alone do not stabilise D2 (every split of the 315 m feeder tried: ζ_min −0.044 to −0.010). Under the guided-example limits (0.95–1.05 p.u., 49.75–50.25 Hz) D2S and D2H are INFEASIBLE on frequency, so SS-03 and SS-04 are numeric comparisons only.

**Hand case R-1 (one reactor line, D2-LR, M1).** LR1 carries $P = 16.3723$ kW, $Q = 6.47077$ kvar from INV1T at 0.436204 kV. $I = S/(\sqrt3\,V) = 17.6046/(\sqrt3 \cdot 0.436204) = 23.301$ A (engine 23.3011 A). $X = 2\pi \cdot 50 \cdot 0.30\times10^{-3} = 0.0942478$ Ω. Losses $3I^2R = 3 \cdot 23.301^2 \cdot 0.00143 = 2.329$ W (engine 2.3292 W); reactive absorption $3I^2X = 153.5$ var (engine 0.15351 kvar). Voltage INV1T → B1: 0.436204 → 0.434766 kV (0.33 %).

## 5. The eleven cases

| Case | Family | Designs | Disturbance (at $t = 1$ s unless steady) | Run end | Compared quantities | Metric |
|---|---|---|---|---|---|---|
| SS-01 | Steady | D1 | — | 5 s | V, f, P, Q, S, I, losses | Eq. 13.5 |
| SS-02 | Steady, P sharing | D2-LR, D2-LF (numeric); D2-AB (reported, D-123) | — | 5 s | as SS-01, plus P sharing; on D2-LR also the two reactor lines | Eq. 13.5 |
| SS-03 | Steady, stressed | D2S | — | 5 s | as SS-01 | Eq. 13.5 |
| SS-04 | Steady, near limit | D2H | — | 5 s | as SS-01 | Eq. 13.5 |
| SM-01 | Small signal | D2-AB, D2-LR | Load step +3 % at B2 (+0.815 kW, +0.326 kvar) | 3 s | Dominant mode | Matrix pencil: decay or growth rate, damped frequency |
| SM-02 | Small signal | D2-AB, D2-LR | $P^*$ step on INV1, +2.14 % of rating (+1.607 kW) | 3 s | as SM-01 | as SM-01 |
| DR-01 | Dynamic response | D2-AB, D2-LR | Load step +10 % (+2.717 kW, +1.087 kvar) | 4 s | f(t) system and per inverter, V(t), P(t), Q(t), I(t) | Eq. 13.6; settling, overshoot, RoCoF (descriptive) |
| DR-02 | Dynamic response | D2-AB, D2-LR | $P^*$ step on INV1, +2.86 % of rating (+2.143 kW) | 4 s | as DR-01 | as DR-01 |
| TS-01 | Transient | D2-AB, D2-LR | Load +300 % (+81.51 kW, +32.61 kvar) | 5 s | Envelope, recovery, final state | Categorical (class must match) |
| TS-02 | Transient | D2-AB, D2-LR | INV2 trip (breaker opens, permanent; line stays connected) | 5 s | as TS-01 | Categorical |
| TS-03 | Transient | D2-AB, D2-LR | Large $P^*$ step on INV1, +21.43 % of rating (+16.071 kW) | 5 s | as TS-01 | Categorical |
| SM-01-NLC | Diagnostic, layer 2 only | D2-AB | as SM-01, with $L_c$ removed (voltage loop at the terminal) | 3 s | Dominant mode | Reported beside SM-01, no verdict: measures the $L_c$ effect (§7 decision 1) |

Load steps are a % of the D2 load and $P^*$ steps a % of the INV1 rating (D-116); D2-LR has the same load and ratings, so the step values are the same. The 3 % small-signal step is chosen because at 1 % the voltage deviation falls below the resolution floor (manuscript 4.5.3).

**Engine transient classes with the §6 settling bands (Real Engine 0.5.0, 2026-11-19).**

| Design | SM-01 | SM-02 | DR-01 | DR-02 | TS-01 | TS-02 | TS-03 |
|---|---|---|---|---|---|---|---|
| D2-AB | UNSTABLE | UNSTABLE | UNSTABLE | UNSTABLE | UNSTABLE | RECOVERED_STABLE | UNSTABLE |
| D2-LR | RECOVERED_STABLE | RECOVERED_STABLE | RECOVERED_STABLE | RECOVERED_STABLE | CRITERIA_VIOLATED | RECOVERED_STABLE | RECOVERED_STABLE |

On D2-AB the TS-02 trip leaves INV1 alone, which has no inverter-to-inverter mode, so it recovers. On D2-LR the +300 % load step settles, but the frequency falls below the study limit of the guided example (49.75 Hz; the step brings the load to the D2H level, 49.557 Hz in M1), so the class is CRITERIA_VIOLATED. The design limits come from the Project (Doc 3 §3.7), the bands only decide whether the response settled.

**D2-AB rules (instability case, D-118; revised D-123).** The unstable mode grows by $e^{25.3} \approx 10^{11}$ per second, so in PSIM any start-up error (initial line currents, time-step error, PWM ripple in layer 2) grows into the oscillation before the 1 s disturbance: the PSIM run cannot hold the M1 point and the disturbance instant does not define the start of the growth. **User decision 2026-11-21 (D-123): growth and verdict.** SM-01 and SM-02 compare the *unstable* dominant mode wherever its growth starts: growth rate σ (> 0), damped frequency and damping ratio, fitted by matrix pencil (`python -m m5 eig`) on the PSIM growth window, from where the oscillation stands clear of the start-up transient (the §6 trust rule must hold) until the first saturation (layer 2), network collapse or 10 % deviation of any exported V or f from its M1 value, against the M4a eigenvalue (+25.3 ± j71.0 s⁻¹, 11.3 Hz). The engine's M4b ring-up is reported beside it. SS-02 is numeric on D2-LR only; on D2-AB the steady run is reported as "equilibrium not held" (time to 10 % deviation), no tolerance verdict. D2-LF grows slowly (σ ≈ +1.0 s⁻¹, about 2.8 × per second), so its SS-02 run is compared numerically and a FAIL there is first checked against its growth (cause (6) or a finding under §9) before it is read as an engine error. Since engine 0.5.0 (D-121) M4b integrates past the disturbance and reports the growing oscillation until the network solution is lost (SM-01: last sample 1.595 s in `validation/predictions/limiter_v1.json`, engine 0.5.0, 2026-11-21); before that fix it stopped at the disturbance instant. The decay-rate tolerance of §6 applies to σ. DR and TS on D2-AB are categorical: the class must match; NRMSE and settling are reported only for a case that settles in both tools. If PSIM settles where the engine diverges, that is a finding about assumption A1 (quasi-static network), recorded under §9, not a tolerance miss.

**D2-LR rules (D-119).** Full numeric comparisons per §6: SM against the M4a mode (ζ_min 0.218, 6.15 Hz) and the M4b ring-down, DR with NRMSE and settling, TS categorical.

**Layer-2 subset (user decision 2026-12-05, D-128).** Layer 2 has one job, the effect of A2 (§2); numerical error, A1 and A4 belong to layer 1, which runs every case. A layer-2 run at 1.25 µs is slow, so layer 2 runs only the tiered subset below, in order, stopping at the tier the time allows. The disturbance stays at $t = 1$ s (the record's instant; the first second also lets the inner-loop start-up die out and shows the flat M1 point). Only the run end is shortened: `python -m m5 sheet REC out/CASE --layer2 --t-end S`, and `series` and `mode` then compare only up to the PSIM end. Layer-2 `series` starts at 0.55 s, after the droop release (D-134 K437). Run ends are fixed here, before any layer-2 result.

| Tier | Run | Design | Run end | Comparison | What it shows about A2 |
|---|---|---|---|---|---|
| A | SS-02 | D2-LR | 1.5 s | `steady` (Eq. 13.5, layer-2 column) | Steady offset of $L_c$, $C_f$ and the inner loops on V, f, P, Q, I, sharing; the inner PI loops have no steady error, so other load levels would repeat it |
| A | SM-01 | D2-AB | until the first limiter engagement or network loss, at most 1.5 s | `eig` on the growth window; class UNSTABLE vs UNSTABLE as the fallback verdict if the trust rule (§6) fails on the short window | Whether the instability survives a real inverter (σ against +25.3 s⁻¹) |
| B | DR-01 | D2-LR | 2.5 s | `series` (NRMSE, settling, nadir/peak); `mode` on the ring-down reported beside it | The only level-4 evidence for NRMSE and settling (mode σ ≈ 8.6 s⁻¹: settled about 0.45 s after the step, plus the 0.5 s window) |
| C | SM-01 | D2-LR | 2.0 s | `mode` against M4a (ζ_min 0.218, 6.15 Hz) | The dominant mode of the stable design; τ_in for $r_{in}$ (§7) |
| C | SM-01-NLC | D2-AB | as SM-01 D2-AB | `eig`, reported, no verdict | Only if SM-01 D2-AB comes out damped or stable: whether $L_c$ is the cause (§7 decision 1). Run anyway on 2026-12-06 to measure the cause (4) attribution (D-134 K436) |
| D | TS-01 | D2-LR | 5 s (class needs the record's end) | `class` | Optional: the class is set by the final frequency (49.557 Hz vs 49.75 Hz) and the limiter is predicted at 0.63 p.u., so it says little about A2 for its cost |

Not run in layer 2: SS-01, SS-03, SS-04, SS-02 on D2-AB and D2-LF, SM-02, DR-02, TS-02, TS-03, every D1, D2S, D2H and D2-LF case. Reasons: the P* steps repeat the mode or class of the load steps; D2S, D2H and D2-LF ask layer-1 questions (load level, feeder length); TS-02 leaves one inverter, so there is no inter-inverter mode for A2 to change, and it is the hardest build. Tier A to C is about 8 s of simulated time against about 80 s for every case on both designs. This narrows manuscript 4.5.3 ("setiap kasus dibandingkan pada dua lapis PSIM"); the supervisor accepts a subset (user 2026-12-05). If layer 2 is dropped entirely, Tabel 3.4 loses level 4, $r_{in}$ stays "not evaluated" and A2 goes to the limitations.

**Output alignment.** The engine output step is $\tau/20$ = 2.5 ms; the disturbance instant appears twice (before and after the step), and the after-step row is used. PSIM runs at its own time step (§10) and is exported at 0.5 ms or finer, then linearly interpolated onto the engine time grid; series are aligned at the disturbance instant (Eq. 13.6).

## 6. Comparison rules, tolerance policy (v2) and settling convention

Steady quantities, with $a$ the engine value, $p$ the PSIM value and $p_{floor}$ the resolution floor (manuscript Eq. 4.24):

$$e_{abs} = |a - p|, \qquad e_{rel} = \frac{|a - p|}{|p|}\ \ (|p| > p_{floor}), \qquad \text{pass} \iff |a - p| \le \epsilon_{abs} + \epsilon_{rel}\,|p| \tag{13.5}$$

Angle errors are reported as absolute only, referred to the first bus (§3). Time series (manuscript Eq. 4.25):

$$\mathrm{RMSE} = \sqrt{\frac1K\sum_{k=1}^K (a_k - p_k)^2}, \qquad \mathrm{NRMSE} = \frac{\mathrm{RMSE}}{\max_k |p_k - p_{pre}|} \tag{13.6}$$

with $K$ samples and $p_{pre}$ the pre-disturbance PSIM value. **Policy v3, layer 2 only (D-133, Doc 14 D23 KONFLIK):** the excursion is clamped from below by the resolution floor, $\mathrm{NRMSE}_{v3} = \mathrm{RMSE} / \max(\max_k |p_k - p_{pre}|,\ p_{floor})$ with $p_{floor} = \epsilon_{abs} + \epsilon_{rel}|p_{pre}|$ of the same quantity in the layer-2 steady column; it changes only signals whose whole move is smaller than the steady tolerance. The raw Eq. 13.6 value is reported beside it; settling and nadir/peak are unchanged; layer-1 verdicts stay under v2. Dominant modes come from the matrix-pencil method [85] and are trusted only when $R^2 \ge 0.99$ and the signal-to-noise ratio is at least 10, because $R^2 = 0.9997$ has accompanied a 28 % damping miss.

| Quantity | Metric | Layer 1 ($\epsilon_{abs}$; $\epsilon_{rel}$) | Layer 2 | Basis |
|---|---|---|---|---|
| Voltage (p.u. or V) | Steady | 0; 0.2 % | 0; 0.6 % | Model-difference budget |
| Frequency | Steady | 0.005 Hz | 0.015 Hz | Budget |
| P, S of inverters and loads | Steady | 10 W; 0.5 % | 30 W; 1.5 % | Budget |
| Q of inverters and loads | Steady | 20 VAR; 1 % | 60 VAR; 3 % | Budget |
| Line current | Steady | 0.05 A; 0.5 % | 0.15 A; 1.5 % | Budget |
| Losses | Steady | 5 W; 2 % | 15 W; 6 % | Budget |
| Inverter loading; P sharing | Steady | 0.005; 0.3 points % | 0.015; 0.9 points % | Budget |
| f, V, P, Q, I | NRMSE | 0.05 | 0.15 | Convention |
| f, V, P, Q, I | Settling time | 0.05 s; 25 % | 0.15 s; 75 % | Convention |
| Frequency; voltage | Nadir/peak | 0.01 Hz; 0.002 p.u. | 0.03 Hz; 0.006 p.u. | Convention |
| Dominant mode | Decay rate; damped frequency | 0.5 s⁻¹ and 10 %; 0.2 Hz and 3 % | 1.5 s⁻¹ and 30 %; 0.6 Hz and 9 % | Convention |
| Dominant mode | Damping ratio | 0.03 | 0.09 | Convention |
| RoCoF | Maximum | Descriptive | Descriptive | No verdict |
| Recovery; transient class | Categorical | Must match | Must match | Convention |

Layer-1 steady thresholds are at least five times the expected model difference: the frequency-dependent line reactance, recomputed on the catalogue designs by re-solving M1 with $x$ scaled by $f/f^*$, gives at most $3.5\times10^{-6}$ relative in voltage, $2.5\times10^{-5}$ in Q, $7\times10^{-6}$ in losses and $5\times10^{-8}$ Hz on the cable designs, and $1.8\times10^{-4}$, $9.1\times10^{-4}$, $3.6\times10^{-4}$ and $3\times10^{-6}$ Hz on the reactor designs (all worst on D2H), a margin of at least eleven; plus the PSIM resolution floor. Dynamic and modal thresholds are the author's engineering conventions, not literature values.

**Settling convention (user decision 2026-11-19, D-121).** Settling is judged by the engine (Doc 3 §6.9) and the same rule is applied to the PSIM series: frequency band ±0.05 Hz and voltage band ±0.0088 kV LL (0.02 p.u. of 0.44 kV) around the final value, held over a final window of 0.5 s. This is a declared "2 % style" convention of the author: no standard value for inverter-based islanded microgrids was found (ISO 8528-5 performance classes are for generating sets and paywalled; CASE_DATA_SOURCES §2.4). The bands are frozen with the policy.

**Freeze.** Thresholds and the settling convention change only through a new policy version, never after results are seen. Work package 1.6.2 confirms them against Tabel 4.14 and locks them with a hash. **Policy v2 (user decision 2026-11-21, D-123)**, before any PSIM run: `validation/m5/policy_v2.json` carries every row of the table above (v1 lacked S, losses, loading, P sharing and nadir/peak) and is the policy in force; v1 stays locked as history. S, loading, P sharing and line losses are derived by the script from the exported P, Q and I with the snapshot's ratings and line R ($3I^2R$), so PSIM exports nothing extra; load P and Q are not compared, because the constant-PQ load is driven to the sheet values by construction.

## 7. Layer-2 parameters (cited design procedure, frozen before running)

Sources read 2026-11-21 from the PDFs (user's IEEE access); values are computed by `validation/m5/layer2.py`, never typed by hand.

| Element | Rule and value | Source |
|---|---|---|
| Control structure | Cascaded voltage and current PI loops in dq, current feed-forward F, droop loop of Eq. 13.1–13.3 outside; LC filter plus coupling inductor $L_c$ (an LCL as seen from the bridge); P, Q measured after $L_c$. | Pogaku et al. 2007 [26], Fig. 4–7 |
| Source unit | 10 kVA, 220 V phase (380 V LL), 50 Hz: $f_s$ 8 kHz, $L_f$ 1.35 mH, $C_f$ 50 µF, $r_f$ 0.1 Ω, $L_c$ 0.35 mH, $r_{Lc}$ 0.03 Ω, $K_{pv}$ 0.05, $K_{iv}$ 390, $K_{pc}$ 10.5, $K_{ic}$ 16 000, F 0.75; voltage-loop bandwidth 400 Hz, current loop 1.6 kHz (continuous-domain gains). | Pogaku 2007 p. 621, Table I and text |
| Scaling | L, C, R keep their p.u. value on $Z_b = V_{LL}^2/S_n$ (Liserre 2005 Eq. 5–6). Same bandwidths on a plant identical in p.u.: voltage-loop gains × $Z_{b,src}/Z_b$, current-loop gains × $Z_b/Z_{b,src}$ (recomputed, not copied). The LC resonance stays at 613 Hz. | Liserre 2005 p. 1284 |
| 50 kVA, 440 V (D1, D2 INV2) | $L_f$ 0.362 mH, $C_f$ 186.5 µF, $r_f$ 26.8 mΩ, $L_c$ 0.0939 mH, $r_{Lc}$ 8.04 mΩ, $K_{pv}$ 0.1865, $K_{iv}$ 1454, $K_{pc}$ 2.816, $K_{ic}$ 4290 | DERIVED |
| 75 kVA, 440 V (D2 INV1) | $L_f$ 0.241 mH, $C_f$ 279.7 µF, $r_f$ 17.9 mΩ, $L_c$ 0.0626 mH, $r_{Lc}$ 5.36 mΩ, $K_{pv}$ 0.2797, $K_{iv}$ 2182, $K_{pc}$ 1.877, $K_{ic}$ 2860 | DERIVED |
| Delay | Asymmetric regular sampled PWM (sampling at twice the carrier): $T_d = 0.75/f_s$ = 93.75 µs. Current-loop phase margin 37.7° (Holmes Eq. 18 with crossover $K_{pc}/L_f$), below Holmes' 40° target but positive. With single-update sampling ($T_d$ = 1.5 sample periods, Liserre p. 1286) the margin is negative: the PSIM controller must sample twice per carrier. Discrete check with the full LCL into 10 Ω (2026-12-02): one sample of computation delay gives 31.0° at 1.54 kHz, two samples are unstable; so the PSIM loop has exactly one sampler (the Unit Delay before the comparators) and no measurement ZOH. | Holmes et al. 2009 p. 2420, Fig. 4, Eq. 18–21 |
| Current limiter | Circular saturation of the current reference $\lvert i_{dq}^*\rvert$ at 1.5 p.u. (98.4 A at 50 kVA, 147.6 A at 75 kVA), anti-windup on the voltage-loop integrators by conditional integration: both integrators stop while the limit is engaged (flag `LIM_INV1` = 1). PSIM test 2026-12-02 (10 Ω load, limit lowered to 40 A dq at 0.05 s): 0.09–0.1 s averages within 0.6 % of the averaged dq model, $\lvert i_{dq}\rvert$ = 40.0 A. 1.5 p.u. is the TRUMPF 1-min overload (covers the 5 s TS runs). Plain saturation can destabilise a GFM unit after the reference saturates (Paquette 2015 Fig. 6, 14); a virtual-impedance limiter is the documented alternative, not used here because the engine has none. Every case records whether the limiter engaged. | Q39; TRUMPF manual pp. 17–18; Baeckeland 2024 Sec. VIII; Paquette & Divan 2015 |
| DC side | Ideal DC voltage source (A2 kept on the DC side), $V_{dc}$ = 950 V for every unit. Pogaku gives no value (p. 615: dc bus dynamics neglected); the TRUMPF AC 3025 allows 750–950 V (750 V minimum at 440 V +10 %). The maximum keeps sine-triangle PWM linear with the limiter engaged: m ≤ 0.79 at 1.5 p.u. (750 V would give 1.00). Not scaled with rating. | §2; TRUMPF manual pp. 18–19, Tab. 5; user 2026-11-27 (D-124) |
| $\tau_{in}$ for $r_{in}$ | $1/(2\pi \cdot 400\ \text{Hz})$ = 0.398 ms, passed as the optional M4a input. | §7 rule, Pogaku text |
| Freeze | The sheet carries the layer-2 block and its SHA-256 (`layer2_hash`); the policy file is hash-locked (`m5/policy_v2.sha256`; v1 kept as history, D-123). | WP 1.6.2 |

**Decisions (user 2026-11-21, D-122), frozen before the first layer-2 run.** Rule: layer 2 differs from the engine only in elements of the ideal-inverter assumption A2, each declared and predicted before PSIM runs.

1. **$L_c$ kept, inside the inverter.** The engine's inverter bus (INV1T, INV2T, or B1/B3 without reactors) is the unit's output terminal; $L_c$ sits before it, so it belongs to A2 and P, Q are measured after $L_c$ (Pogaku; §3 map unchanged). It is 0.0076 p.u. (0.094 mH at 50 kVA; LR3 40-4/100 is 0.30 mH) and adds coupling impedance, so layer 2 may damp D2-AB more than the engine: cause (4) in §9, consistent with the conservative-result limitation in §4. Diagnostic case SM-01-NLC (§5) measures it.
2. **$C_f$ checked before each run.** $C_f$ is 0.227 p.u.; the limiter acts on the inverter-side current. The input sheet computes that current at the M1 point (terminal current back through $L_c$ plus the $C_f$ current) and refuses a layer-2 case that starts at or above the limit, as layer 1 must not saturate (§3). For lagging loads $C_f$ lowers that current. At M1: D1 27.1 A; D2-AB/D2-LR INV1 25.6–25.7 A, INV2 16.8 A; D2-LF 28.1/15.5 A; D2S 53.0/35.4 A; D2H 92.0/61.9 A, against 147.6 A (75 kVA) and 98.4 A (50 kVA).
3. **Limiter engagement predicted from the engine.** `tools/make_validation_fixtures.py` runs every SM, DR and TS preset of the guided examples and writes `validation/predictions/limiter_v1.json` (engine 0.5.0): on D2-LR no case reaches the limit (largest TS-01: INV1 92.1 A, INV2 62.1 A, 0.62–0.63 p.u.); on D2-AB the limit is crossed only by the growing oscillation (first crossing 0.06–0.34 s after the step; SM-01 at 1.330 s), and TS-02 stays below it (INV1 37.2 A). In layer 2, an engagement in a predicted case is attributed to cause (4); an engagement or class mismatch in a case predicted not to engage is an anomaly. On D2-AB the SM fit window ends at the first predicted crossing (§5). Layer 1 has no limiter, so its TS comparison stays clean.

## 8. Procedure (manuscript Gambar C.7a–C.7b)

1. Choose the reference designs (§4).
2. Fix the test families per module (§5).
3. Freeze the tolerance policy and the settling convention (§6).
4. Build each case in the app and export a RunRecord with engine kind REAL (FAKE records are refused).
5. Run the engine and the PSIM model from the same input: the input sheet is generated from the RunRecord snapshot, never hand-copied.
6. Extract the comparable PSIM quantities and resample them onto the engine grid (§5).
7. Compare under the frozen policy: `python -m m5 steady | series | class | mode | eig` (`validation/README.md`; step by step in `docs/PSIM_BUILD_GUIDE.md`).
8. Attribute each error to a cause recorded before testing (§9). If a cause needs correction, fix it and re-run the affected cases; report improvement as $\rho_{k,c} = e'_{k,c}/e_{k,c}$ (manuscript Eq. 4.26).
9. Record results with RunRecord hash and engine version. If the engine version changes, return to step 4.

Deliverables per work package: 1.6.1 designs and case list; 1.6.2 frozen policy (hash-locked); 1.6.3 input sheets and the two PSIM models; 1.6.4 steady validation of M1/M2; 1.6.5 dynamic validation of M4; 1.6.6 offline validation report without an aggregate score.

## 9. Error attribution

Causes recorded before testing (manuscript 3.8): (1) reactance not updated with frequency (A4); (2) line-inductor dynamics (A1); (3) measurement chain; (4) ideal-inverter assumption (A2), including the current limiter in layer 2; (5) engine defect; (6) PSIM set-up error, including a declared numerical aid (§10). Errors not attributable to one of these are reported as anomalies; "model-fidelity difference" is never assigned automatically. Common-mode error (§1) remains a stated limitation.

## 10. Build and execution notes (to be checked inside PSIM)

| Topic | Note |
|---|---|
| Execution | Manual through the PSIM GUI, CSV export plus a metadata sidecar per run. `PsimCmd` is documented in the PSIM 9.0 guide (§6.6); move to scripted runs only once it is confirmed in the installed 9.1.4.400 licence. |
| Time step | Layer 1: $10^{-5}$ s or smaller. Measured 2026-12-06 (D-131 K421): PSIM's one-step control-to-power delay leaves a steady offset proportional to the time step (inverter Q about $P_L\omega\Delta t$ above the engine, +62.6 VAR on D1 at 10 µs; every steady error halves at 5 µs); at 1.25 µs (layer 2) it is about an eighth of that. Layer 2: a stated fraction of the switching period, recorded in metadata. Set: 1.25 µs = carrier period/100, print step 400 (0.5 ms). Halving check on the 10 Ω bench (2026-12-02, 0.45–0.5 s): 0.625 µs and 1.25 µs agree within 0.012 % (P) and 0.003 % ($v_{od}$); 2.5 µs stays within 0.033 % on averages but adds PWM-quantisation noise, so not used. Exported 0.5 ms samples fall on a fixed carrier phase (0.5 ms = 4 carrier periods), so the switching ripple aliases into a slow wave and a +0.13 % offset on P and $v_{od}$ against the full-resolution average; it does not depend on the time step. |
| Layer-2 start (aids, 2026-12-05) | The switching model starts from zero states, not from the M1 point. Three declared start-up aids, all inactive in the compared windows: (a) the constant-PQ load is gated in by a step `u_on` at 0.1 s, and its denominator is $v_a^2+v_b^2+v_c^2+1$ (about 5 ppm at 433 V), because at 0 V the load command diverged (D1, 2026-12-03); (b) the droop P/Q filters are frozen at $P_0$, $Q_0$ until `u_rel` steps at 0.3 s (filter input $(x-x_f)\,u_{rel}/\tau$), so each inverter runs at $f_0$ with its M1 voltage while the network settles; (c) the disturbance stays at 1 s. Without (b), the start-up excited the D2-LF mode (§4, ζ −0.044) into a growing swing. While frozen, f is forced and the P split is set by the inverter angles only: D2-LF showed +302/−290 W against M1 (total +12 W); after release the droop sets the split again (D2-LR, 0.55–0.6 s: P +16/+10 W, Q +24/+1 VAR, V −0.47 V on B1–B3, f +0.00003 Hz, all inside the layer-2 tolerances). The release step kicks the inter-inverter mode once; it decays on D2-LR and grows on D2-LF and D2-AB, as the engine predicts. |
| Layer-2 load-bus aid | 50 µF per phase at B2 **with 1 Ω in series** on every layer-2 file, and the RC branch's exact 50 Hz current cancelled in the load command (guide §6 step 5, D2LR form). Without the 1 Ω, $C_f$ – ($L_c$ + line) – 50 µF formed an LC at about 2.5 kHz (Z0 ≈ 1.6 Ω, about 0.05 Ω damping) that the constant-PQ load drove into ±400 kW noise on D1 (2026-12-03). At the TS-01 post-step load (108.7 kW) the aid is 200 µF + 1 Ω, aid check passed (D-135 K442). |
| Limiter flag | Each layer-2 inverter exports `LIM_INV1`/`LIM_INV2` (0/1, the comparator that drives the anti-windup), so every case records whether and when the limiter engaged (§7) and SM-01 on D2-AB can end at the first engagement (§5). |
| Constant-PQ load | PSIM 9.0 has no constant-power load element (build it from a controlled current source, guide §4.8.1); check 9.1.4.400. A controlled current source into an inductive node may need numerical aids: a small shunt C at the load bus, a low-pass on the load's dq voltages, a ramped load step. |
| Numerical aids (user decision 2026-11-19, D-121) | A case stays layer 1 only if each aid's steady effect is measured below the layer-1 tolerance (§6) and declared in `unmodelled_elements`; otherwise the case is reported under layer 2. |
| Inverter trip (TS-02) | Opening a switch carrying current produces a voltage spike in an ideal simulator; use a current-zero breaker or a declared snubber. Run TS-02 last. |
| Signals exported | Commanded frequency per inverter (not a PLL) and `f_sys`, the mean commanded frequency of the inverters in service (the engine's system frequency, used for the class; after TS-02 it is INV1 alone), P and Q per inverter, LL RMS bus voltages and angles, line RMS currents; names in `validation/README.md`; any averaging window declared (a one-cycle mean lags fast steps by about half a cycle). Layer 2, from 2026-12-07 (D-135): `mode` compares a 20 ms moving mean (one 50 Hz cycle) applied alike to PSIM and engine, filtered to filtered (`validation/diagnostics/layer2_onecycle.py`); tier A–C verdicts stand. |
| Never | Tune shared parameters, hand-edit a CSV, or reuse a run id for different content. |
| Order | SS-01 → SS-04, then SM, DR, TS-01, TS-03, TS-02 last. |

## 11. Open points

Numbers are kept so that references elsewhere stay valid.

| # | Item | Status |
|---|---|---|
| 1 | Layer-1 numerical aids for the constant-PQ load. | DECIDED (D-121): §10 rule |
| 2 | Layer-2 parameter values (LCL, PI gains, switching frequency). | DONE (D-122): Pogaku 2007 Table I scaled in p.u., delay per Holmes 2009 (§7); §7 decisions frozen (user 2026-11-21) |
| 3 | Current-limit type in layer 2. | DONE (D-122): circular reference saturation at 1.5 p.u. with anti-windup (§7) |
| 4 | Native constant-power load element in PSIM 9.1.4.400. | NOT NEEDED (2026-12-08): every layer ran with the voltage-controlled current-source load (`PSIM_STEP3_MODEL_BUILD.md` §6), exact at every frequency |
| 5 | `PsimCmd` in the installed licence. | NOT NEEDED (2026-12-08): every run was made by hand in the PSIM GUI, one log line per run |
| 6 | Resolution floor $p_{floor}$ per quantity, measured from PSIM output. | DECIDED 2026-12-06 (D-133): not measured; the floor is the frozen steady tolerance at $p_{pre}$, used to clamp the NRMSE denominator, layer 2 only; policy v3 locked before any layer-2 export was opened |
| 13 | Offline script (sheet, import, compare, matrix pencil, policy lock). | DONE (D-122): `validation/m5`, 9 self-checks on REAL D2-LR records; D-123: initial state and disturbance in the parameter file, TS-02 records, class, mode and eig commands, policy v2, 17 self-checks |
| 14 | D2-AB cannot hold its equilibrium in PSIM. | DECIDED (D-123): growth and verdict (§5) |
| 15 | Policy v1 lacked rows of the §6 table. | DECIDED (D-123): policy v2 (§6) |
| 16 | Layer-2 cost per simulated second. | MEASURED 2026-12-05: two inverters at 1.25 µs about 29 min per simulated second (D2-LF, 0.38 s in 11 min; D1 one inverter about 5.4 min/s). Tiers A–C (about 8 s) ≈ 4 h, run overnight; tier D (TS-01, 5 s) ≈ 2.4 h and needs the aid check of §10 first |
| 7 | M4b on D2-AB stopped at the disturbance instant. | DONE (D-121): engine 0.5.0 integrates per output sample; D2-AB grows until the network is lost |
| 8 | Settling criteria for the M4b classes. | DECIDED (D-121): §6 |
| 9 | Output alignment; I(t), per-inverter f and angles missing from M4b. | DONE (D-121): outputs added (§3), resampling rule (§5) |
| 10 | Angle reference bus. | DONE (D-121): the first bus, as in M1 (§3) |
| 11 | D2-LF feeder lengths. | DONE (D-120): CIGRE LV benchmark; replace with site lengths if a site is chosen |
| 12 | Supervisor approval of the reactor as a design element. | APPROVED 2026-11-19 (D-120) |

## Log

| Date | Change |
|---|---|
| 2026-12-08 | Boundary test (D-136–D-158) and WP-1 calibration run on the §5–§10 rules with their own frozen predictions: `validation/RESULTS_BOUNDARY.md`, `validation/RESULTS_CALIBRATION.md`. Open points 4 and 5 closed as not needed; §10 aid note updated for TS-01. |
| 2026-12-07 | Layer-2 tier D: TS-01 D2-LR PASS (class CRITERIA_VIOLATED in both; load aid 200 µF + 1 Ω, aid check passed). One-cycle mean diagnostic on DR-01 and SM-01 D2-LR: the D2-LR mode passes (D-135 K441, K442). The D-128 subset is complete. |
| 2026-12-06 | Layer-2 tiers A–C run in parallel PSIM instances (D-134): SS-02 D2-LR PASS; SM-01 D2-AB FAIL, cause (4) $L_c$, confirmed on σ by SM-01-NLC; DR-01 D2-LR FAIL on V only and the D2-LR `mode` fits FAIL on PWM ripple, cause (3); layer-2 `series` from 0.55 s (§5). Results in `validation/RESULTS_LAYER2.md`. |
| 2026-12-06 | Policy v3 (D-133): NRMSE resolution floor for layer 2, §6 Eq. 13.6 note; open point 6 decided. |
| 2026-12-06 | Layer 1 closed: `m5.verify_layer1` 35/35 verdicts as recorded, archive manifest `validation/archive_layer1.json` (K82 closed, D-132 K424–K426); header updated. |
| 2026-12-06 | F4 check at 1.25 µs: DR-02 D2-LR passes every metric (V_INV1T 0.038, predicted 0.037); F4 reclassified to cause (6), the time-step offset (D-132 K423). |
| 2026-12-06 | §10 time-step row: the layer-1 delay offset and its scaling with Δt (F2 test). F2 retest at 2.5 µs: DR-01 D2-LR passes; DR-02 D2-LR fails V_INV1T only (anomaly F4, D-131 K422). |
| 2026-12-06 | Layer-1 runs complete (all eleven cases on their designs, D-131): verdicts, declared aids and §9 findings F1–F3 in `validation/RESULTS_LAYER1.md`; D-121 aid reruns all PASS (every case stays layer 1); F2 attributed to cause (6), the PSIM one-step delay (5 µs test: every steady error halves); `m5 aid` command. |
| 2026-12-05 | §10: layer-2 start-up aids (load gate, denominator guard, droop freeze until 0.3 s), 1 Ω on the load-bus aid for every layer-2 file, limiter flag export; D2-LR layer-2 build check after release inside tolerance; open point 16 measured. |
| 2026-12-05 | §6 heading and §7 freeze row name policy v2 (stale v1 references). Layer-2 subset in tiers with shortened run ends (D-128, §2, §5); `m5 sheet --t-end`, `series` and `mode` cut to the PSIM end; open point 16. |
| 2026-12-02 | §7: PSIM layer-2 stages 4, 5, 5b, 6 passed, time step 1.25 µs set (§10 row), on the 10 Ω test bench (current loop, voltage loop, current limit, droop with P/Q after $L_c$: P 19 329 W, f 49.846 Hz); anti-windup method (conditional integration) and the discrete current-loop margin (31.0°, one sampler) recorded. |
| 2026-11-27 | §7 DC side: $V_{dc}$ = 950 V from the TRUMPF manual (D-124); layer-2 sheets regenerated, new `layer2_hash`. |
| 2026-11-21 | Build-readiness audit (D-123): angle reference is B1 on every design (§3); D1 row filled; SM-01 network loss 1.595 s; §7 formulas repaired; D2-AB rules revised and SS-02 split (§5); policy v2 (§6); `f_sys` export (§10); step-by-step build guide `docs/PSIM_BUILD_GUIDE.md`; open points 14, 15. |
| 2026-11-21 | §7 filled from Pogaku 2007, Liserre 2005, Holmes 2009, Paquette 2015 and Baeckeland 2024 (D-122); offline script `validation/m5`; open points 2, 3 closed, 13 added. Decisions on $L_c$, $C_f$ and the limiter frozen with the M1 current check, the engine limiter prediction and case SM-01-NLC (§5, §7). |
| 2026-11-19 | Streamlined (D-121): prototype history removed; designs D2-AB, D2-LR, D2-LF named in the case table; engine 0.5.0 M4b fix and outputs; engine class table; output alignment rule; settling convention; layer-1 aids rule; §11 (second comparator) dropped; open points 1, 7–10 closed. |
| 2026-11-19 | D2-LF on CIGRE LV benchmark lengths (D-120); coupling reactors, D2-LR, D2S and D2H re-based, hand case R-1 (D-119, ADR-017); catalogue designs, D2 instability and the decision to validate it (D-116, D-118). |
| 2026-11-01 | Created from the post-seminar design session (decisions Q22–Q25, Q38, Q39) and the manuscript. |
