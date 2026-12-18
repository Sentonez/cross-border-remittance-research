# Cross-Border Remittance Research — Reproducibility Materials

**Release candidate:** v1 (author-review copy; not a public repository deposit)  
**Associated manuscript:** “Stochastic Liquidity Control and Graph-Based Fraud Screening for Cross-Border Remittances”

## Scope
This release candidate organises the currently available reproducibility and supplementary materials for author review. It preserves the two principal research bundles and the available reproduction notes and dataset fingerprints. It intentionally excludes the earlier journal submission archive, which contained an obsolete manuscript version and duplicated historical materials.

This is not a claim that every experiment has been independently reproduced, nor that the repository is ready for public release without further author and licensing review.

## Reproduction status — report accurately
- **Liquidity sensitivity and netting sensitivity:** portable reruns completed; the five documented output files in each workflow matched the archived outputs exactly.
- **Elliptic:** the original single-seed tabular baseline was independently rerun and matched archived test metrics. A three-seed logistic-regression rerun completed. The three-seed random-forest/HistGradientBoosting comparison and graph-model rerun did not complete within the available execution window.
- **IBM HI-Small:** dataset partitions and daily counts were checked against archived records. The graph-feature aggregation and transaction-only rerun exceeded the available execution window; Step 14 and Step 15 were not independently rerun.
- **Hedera:** no live testnet transactions or empirical latency, throughput, fee, or settlement-performance benchmarks are included.

Do not describe the full research as independently reproduced. Distinguish synthetic simulation results, benchmark-dataset experiments, and proposed Hedera architecture.

## Directory guide
- `source_archives/` — retained original reproducibility and supplementary bundles. These are preserved as source archives; they have not yet been fully unpacked into one canonical source tree.
- `documentation/` — reproduction guidance, portability audit, and starter dependency lists.
- `provenance/` — dataset file sizes and SHA-256 checksums. The datasets themselves are not redistributed.

## Dataset and licensing
The Elliptic and IBM HI-Small datasets are not included. The checksum manifest establishes file identity only; it does not establish original download URL, retrieval date, version, or licence compliance. Before public deposit, record authoritative source URLs, exact dataset versions, access dates, citation details, and applicable licence/terms. Confirm that the local HI-Small file is covered by the licence cited in the manuscript.

## Required work before public release
1. Unpack and curate the relevant source code into a single, documented tree; remove duplicate, obsolete, and irrelevant files.
2. Map every reported table and figure to the exact script, configuration, random seed, and output file.
3. Review all nested archives and source files for credentials, private keys, tokens, personal data, and unrelated files. This candidate has had a basic archive inventory only; it has not had a complete secret or privacy audit.
4. Verify dataset provenance and redistribution/licensing conditions.
5. Add a tested, pinned environment lockfile and record operating system, Python/library versions, and hardware where material.
6. Complete remaining independent reruns where feasible, or clearly identify unreproduced results in the manuscript and repository.
7. Ensure the code and data-availability statements in the manuscript accurately describe what is publicly accessible.
8. Obtain author approval, deposit in a persistent repository, and update the manuscript with the resulting DOI/permanent URL.

## Important interpretation limits
- Liquidity and netting experiments use synthetic data and assumed model costs; they are not observed Payxer transaction outcomes or measured Hedera fees.
- Elliptic is a Bitcoin transaction-graph benchmark, not a fiat-remittance dataset.
- HI-Small graph-derived features are historical network features used with LightGBM, not a graph neural network.
- The liquidity, netting, fraud-screening, and Hedera architecture components have not been validated together in a live end-to-end remittance system.
- Hedera architecture descriptions are not empirical performance claims.

## Contact and affiliation
The associated manuscript identifies Kennedy Oshioma as the author and MSc Financial Engineering student at WorldQuant University. This release does not imply institutional endorsement by WorldQuant University or product validation by Digixer Technologies Ltd/Payxer.



## Latest independent simulation reruns — 18 December 2026

The latest Colab session completed the liquidity sensitivity runner
(return code 0; 1,440 run-level rows and 480 summary rows) and the
netting sensitivity diagnostic (3,240 policy-by-seed observations,
108 summary rows and 27 policy-contrast rows).

These are simulation experiments using assumed parameters. They are
not Payxer production data, observed market costs, or measured Hedera
fees.

The liquidity baseline showed zero adaptive payout failures, compared
with a 0.5741% static-buffer failure-period rate. Adaptive mean idle
reserves were approximately $2,532.73 higher.

The adaptive netting heuristic recorded zero deadline violations in
the tested sensitivity scenarios. Its fee advantages are relative to
the simulator's assumed costs.

These reruns do not establish complete independent reproduction of
the Elliptic or HI-Small experiments. No live Hedera testnet performance
benchmark was conducted. The repository remains an author-review
reproducibility release candidate, not a complete clean-room release.
