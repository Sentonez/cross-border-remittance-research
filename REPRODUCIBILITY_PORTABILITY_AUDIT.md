# Reproducibility and Portability Audit — Manuscript V14

## Scope
This audit inspected the consolidated V2 package, its embedded V1 evidence archive, and the nested experiment ZIP files. The audit tested ZIP integrity and inspected included documentation, source filenames, runner path assumptions, and available environment declarations. It did not execute the experiments or independently regenerate manuscript results.

## Integrity
- The V2 package opened successfully and contained five expected top-level files.
- The embedded V1 archive passed ZIP integrity testing.
- All 12 nested experiment/source ZIP archives inspected from V1 passed ZIP integrity testing.

## What is present
- Liquidity simulation/controller source modules, sensitivity runner, run-level CSV, summary CSV, and selected optimisation outputs.
- Netting policy source, validation and sensitivity runners, run-level and summary CSVs, and policy contrasts.
- Elliptic tabular baseline and graph-style model scripts/metadata/metrics.
- HI-Small transaction-only, graph-derived feature, robustness, and temporal-window scripts/metadata/metrics.
- Several README files documenting assumptions, seeds, data splits, and interpretation limits.

## Reproducibility gaps and concrete portability issues

### 1. Netting sensitivity runner path mismatch
The included `run_netting_sensitivity.py` points to:
`src/remittance-research-netting-validation`
but the inspected archive stores the policy module as:
`source/policies.py`.
The script also writes to absolute `/mnt/data/netting_sensitivity/` paths. This is not portable to a normal Windows/macOS/Linux project checkout. A corrected portable copy is supplied in `patches/run_netting_sensitivity_portable.py`. It expects the archive's `source/policies.py` beside the runner and writes to a local `outputs/` folder.

### 2. Liquidity sensitivity runner path mismatch
The top-level V1 `run_liquidity_sensitivity.py` expects an `unpack/remittance-research` directory. The dedicated liquidity sensitivity archive instead stores the runner and modules together under `source/`, with the modules in `source/liquidity/`. A corrected portable copy is supplied in `patches/run_liquidity_sensitivity_portable.py`. It expects `source/liquidity/` beside the runner and writes to a local `outputs/` folder.

### 3. Environment is incomplete
A `requirements.txt` was found in the liquidity source package, listing minimum NumPy and pandas versions. Other experiment READMEs separately mention LightGBM and scikit-learn; one Elliptic graph experiment uses PyTorch. There is no unified, fully pinned lockfile covering all experiments. The supplied requirements files are therefore convenience starting points, not a verified environment lock.

### 4. Dataset access and licensing
The V1 evidence archive includes a HI-Small dataset profile and refers to an uploaded `HI-Small_Trans.zip`, but the original dataset archive itself is not in the inspected V1 top-level contents. Elliptic data access is also not packaged as a complete source dataset in the inspected evidence archive. The reproduction guide therefore requires the researcher to obtain the exact original data files and record source/version/access date/licence/checksum before running.

### 5. Experiment-specific reproduction inputs
Some experiment scripts require daily CSV partitions created by preprocessing scripts; some require a particular folder layout. The archive READMEs provide partial commands, but there is no single clean-checkout orchestrator that runs every experiment end-to-end.

### 6. Results are not yet independently reproduced
The supplied CSVs, metadata, model outputs, and scripts document previous runs. They do not, by themselves, demonstrate that a fresh environment can regenerate the same outputs. This audit did not run the model training or simulations.

## Recommended reproduction sequence
1. Obtain the exact HI-Small and Elliptic datasets used in the experiments; record provenance, licence, access date, and SHA-256.
2. Create a clean virtual environment and record OS, Python version, CPU/GPU, package versions, and hardware details.
3. Run liquidity sensitivity using the portable runner and compare regenerated summary/run-level CSVs with the archived outputs.
4. Run netting sensitivity using the portable runner and compare regenerated outputs with the archived CSVs.
5. Reproduce Elliptic baseline and graph experiments using the original scripts, dataset, split definitions, and seeds.
6. Reproduce HI-Small Steps 12–15 using the original scripts, preprocessing, sampling seeds, temporal windows, and thresholds.
7. Compare all regenerated reported metrics against manuscript V14, documenting tolerances and any deviations.
8. Only after successful reruns, produce a final environment lockfile and publish the exact code/config/data-access documentation in a persistent repository.

## Scientific boundaries to preserve
- Liquidity and netting costs are synthetic assumptions, not observed Payxer costs or measured Hedera fees.
- Elliptic is a Bitcoin transaction-flow dataset, not fiat remittance data.
- HI-Small graph experiments are LightGBM with graph-derived features, not GNNs.
- No live Hedera testnet settlement benchmark was completed for the manuscript.
- The modules have not been jointly co-simulated or validated in a live remittance system.
