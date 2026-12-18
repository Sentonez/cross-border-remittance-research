# Clean Reproduction Guide — Manuscript V14

## Status
This guide prepares a clean reproduction attempt. It is not evidence that the experiments have already been rerun successfully.

## Folder layout
Keep the original V2 archive and the experiment-specific ZIP files intact. Extract each experiment ZIP into its own folder. Do not rename source files or overwrite archived result CSVs.

Suggested layout:

```text
research-reproduction/
  manuscript/
    Cross_Border_Remittance_Submission_Manuscript_v14.docx
  archives/
    Research_Supplementary_Artifacts_v1.zip
  experiments/
    liquidity-sensitivity/
      source/
        run_liquidity_sensitivity_portable.py
        liquidity/
    netting-sensitivity/
      source/
        policies.py
      run_netting_sensitivity_portable.py
    elliptic/
    hi-small/
  outputs/
  environment/
```

## Python environment
Use a fresh virtual environment. The following files are starter dependency lists only; they are not a tested or pinned lockfile.

- `requirements-base.txt`: NumPy and pandas for simulation/data handling.
- `requirements-ml.txt`: scikit-learn and LightGBM for tabular experiments.
- PyTorch is needed for the Elliptic graph-model experiment if its original runner imports it. Install the build appropriate to the machine and record the exact version and hardware backend.

After installing the required packages, capture the actual environment:

```bash
python --version
python -m pip freeze > environment/pip-freeze.txt
python -m pip list --format=json > environment/pip-list.json
```

Also record operating system, CPU, RAM, GPU (if any), and CUDA/runtime details where applicable.

## Liquidity sensitivity
1. Extract `Liquidity_Sensitivity_Supplementary_v1.zip`.
2. Keep its `source/` directory and contents together.
3. Place `run_liquidity_sensitivity_portable.py` beside `source/`.
4. Install NumPy and pandas.
5. Run:

```bash
python run_liquidity_sensitivity_portable.py
```

The runner writes to a local `outputs/` folder. Compare both generated CSV files against the archived run-level and summary CSVs. Funding-cost columns are mechanically rescaled and are not independent simulation replications.

## Netting sensitivity
1. Extract `Netting_Sensitivity_Supplementary_v1.zip`.
2. Keep `source/policies.py` in place.
3. Place `run_netting_sensitivity_portable.py` beside `source/`.
4. Install NumPy and pandas.
5. Run:

```bash
python run_netting_sensitivity_portable.py
```

The runner writes to a local `outputs/` folder. Compare all generated CSV files against the archived results. Fee, waiting-cost, arrival-rate, and latency values are simulation assumptions, not Hedera measurements.

## Elliptic and HI-Small experiments
Use the original experiment-specific READMEs and scripts preserved in V1. Do not silently alter date splits, sampling fractions, weights, seeds, thresholds, or graph feature timing. For HI-Small graph-derived features, preserve the prior-complete-day leakage-control protocol documented in each step. These are LightGBM models with graph-derived features, not GNNs.

The original datasets are not fully included in the inspected evidence archive. Obtain the exact source files and document their provenance, access dates, licences, and SHA-256 checksums before running.

## Result comparison
For every manuscript table/metric:
- identify the exact source CSV and script;
- rerun from a clean environment;
- compare regenerated values with archived values and manuscript V14;
- document any differences, package versions, warnings, and hardware;
- do not overwrite the original archived outputs.

Do not describe the work as independently reproduced until the complete pipeline has been rerun and the results reconciled.
