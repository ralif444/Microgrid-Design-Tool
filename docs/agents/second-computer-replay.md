# Second-computer replay (P2(c), D-145)

Goal: show that the committed evidence RunRecords reproduce on a computer other than the one that made them. The comparison is exact (status and result hash, Doc 9 A-25). About 15 minutes plus install time.

## Needs

- Windows 10/11 (other systems work too; the commands below are for PowerShell)
- Git, Python 3.13 and [uv](https://docs.astral.sh/uv/)
- No PSIM, no frontend build, no `validation/records` folder: the records come from the repository

## Steps

1. Clone the repository and check out the evidence tag (`v0.2.0-evidence1` once it exists; until then the commit named in the request):

   ```powershell
   git clone https://github.com/ralif444/Microgrid-Design-Tool.git
   cd Microgrid-Design-Tool
   git checkout v0.2.0-evidence1
   ```

2. Install the backend and engine environments:

   ```powershell
   cd backend; uv sync; cd ..
   ```

3. Replay the evidence records. The 900 s limit is needed for the two unstable layer-2 M4b records (D-141 K465); every other record finishes in well under a second.

   ```powershell
   uv run --python 3.13 python tools\replay_archive.py --time-budget 900 validation\evidence\records replay_second_computer.json
   ```

4. Write down the computer (CPU, Windows version) and send back `replay_second_computer.json`.

## Reading the result

- Every row REPRODUCED: the evidence reproduces across computers. Archive the report as `docs/regression/<date>/replay_<commit>_second_computer.json` and record it in Doc 9.
- A DIFFERS row: run `python -m m5 diff` on the stored and the new record (in `validation/`) to see the size of each difference. Floating-point differences between CPUs are a finding to report, not something to tolerate quietly: the app stays exact (A-25).
- `NOT RUN (...)`: the file check failed; the record or the checkout is damaged.

The same-computer result is in `docs/regression/2026-12-07/` (935 records, all REPRODUCED under the limit they were made with).
