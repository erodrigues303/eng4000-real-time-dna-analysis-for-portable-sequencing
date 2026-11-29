# Project 22 — Enabling Real-Time DNA Analysis for Portable Sequencing

York University ENG 4000 capstone

## Research website

The MkDocs research site presents two pillars, Basecaller Benchmarking and SoCall Engineering, with technical investigations, a generated experiment registry, shared catalogues and reproduction guides. See [website development and deployment](website/README.md).

```sh
python -m pip install -r requirements-site.txt
python -m mkdocs build --strict
python website/check_site.py
python -m mkdocs serve
```

The 2026-11-20 website audit reviewed two additional report revisions and recovered report-transcribed commands for DORADO-001–005 and BLITZ-003. These remain unverified historical commands; BLITZ-005 and other records still lack exact invocations. The [source revision crosswalk](docs/sources.md#website-audit-2026-11-20) supersedes older blanket statements below that no commands were supplied. No scientific measurement values were changed.

This repository documents nanopore basecalling benchmarks and the optimization of **SoCall** for embedded NVIDIA Jetson hardware. The team built a signal-to-FASTQ pipeline around the supplied FP32 weights, measured the TX2 baseline, and tested decoder, model and inference-runtime changes. Fixed-point execution remains a project objective. [SoCall Engineering](website/content/socall/index.md)

Portable MinION sequencing needs computation that can keep pace with incoming signal without excessive latency, memory use or energy demand. We extend the reproducible-data-and-command philosophy of [Ryan Wick's basecalling comparison](https://github.com/rrwick/Basecalling-comparison) with model/chemistry documentation, modern hardware, power and energy, and eventual streaming tests. The course report records the capstone process; this repository records what was measured and how to reproduce it.

## Current status

Phase 1 benchmarking includes historical report transcriptions. Phase 2 adds saved D5 reference scoring and the SoCall TX2 baseline and optimization records. Sustained streaming remains unverified. [Evidence register](docs/sources.md) · [Open measurement questions](docs/gaps.md)

| Basecaller                     | Evidence / status                                                                                           |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Dorado 2.1.2                   | Executed on CPU, NVIDIA CUDA and M2 Metal; HAC v6.0.0 on D1; modified-base companion tested.                |
| Slorado                        | Exploratory BLOW5 comparison using HAC v5.0.0; exact build/model identity incomplete.                       |
| DeepNano-Blitz / deepnano2 0.1 | CPU regression, thread scaling, larger-workload and package-energy tests; owned ARM64 CPU port used on TX2. |
| DeepNano-Coral                 | Source review only; CNN/int8/Edge TPU path; no execution established.                                       |
| Bonito v1.1.0                  | Source/configuration review only; no measured run or uniquely identified tested model.                      |
| SoCall                         | TX2 baseline, stage profile, vectorized greedy decoder, BatchNorm folding and TensorRT measured. The FP16-enabled engine reached 1.821 million samples/s on the full D5 file-processing pass (SOCALL-021). |

## Preliminary observations

| Experiment / workload       | System                     | Reported result                             | Scope and limitation                                                                                 |
| --------------------------- | -------------------------- | ------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| DORADO-001 / D1, 59 reads   | GTX 1060                   | 525,235 samples/s; 53.213 s                 | Tool-reported stage; single small run.                                                               |
| DORADO-002 / D1             | Ryzen 5 1500X CPU          | 6,628.981 samples/s; 4,216.234 s            | Same named model/data, different backend; not full-pipeline comparison.                              |
| DORADO-003 / D1             | RTX 4070                   | 19,949,560 samples/s; 1.401 s               | Full command ~12 s; stage capacity 779.28% of theoretical 5 kHz target is not proven live operation. |
| DORADO-005 / D1             | Apple M2 Metal             | ~113,217 samples/s; 246.9 s                 | Single small run; memory/power scope incomplete.                                                     |
| DORADO-006 / D1             | RTX 3070 Mobile            | 3,663,565 samples/s; 7.6 s                  | Canonical ID from progress report; earlier ID conflict retained.                                     |
| BLITZ-005 / D4, 48 reads    | Ryzen 7 7800X3D            | 5.21× speedup, 1→8 threads                  | Three timing runs per setting; output consistency, not biological accuracy.                          |
| BLITZ-007 / D5, 4,467 reads | Ryzen 7 7800X3D, 8 threads | 315.31 ± 0.65 s; 4,092,013 samples/s        | Three full-command runs, ~5 minutes each; recorded input.                                            |
| BLITZ-008 / D5              | Same CPU                   | 70.18 W average; 22,430 J; 57,524 samples/J | Separate single power trial; CPU package only.                                                       |
| 5700U extended D4 follow-up | Ryzen 7 5700U              | 4.17× timing speedup, 1→8 threads           | 30 runs per setting; one separate continuous power session reports 20,749→77,907 samples/J.          |
| BLITZ-009 / D4              | Jetson TX2 CPU, 8 threads  | 214,574 samples/s; 42.101 ± 0.353 s         | Three runs; 10.48% of theoretical 4 kHz target. Module power calibration unverified.                 |

Sources: B pp.9,11–15 and P pp.13,15–16; [all tables and provenance](results/summaries/historical-summary.md). Different datasets/models/timing and electrical scopes prevent a controlled cross-tool ranking. Modified-base overhead on RTX 4070 was 8.21% in stage time on D1; MM/ML verification and biological accuracy remain open. The Dorado/Slorado format comparison changes model version and output format, so it does not isolate file-format performance.

## Systems and datasets

[System cards](systems/): Ryzen 5 1500X + GTX 1060 3 GB; RTX 4070 12 GB desktop; Apple M2 / 8 GB unified memory; Ryzen 7 7800X3D desktop (4070 Ti unused for Blitz); Ryzen 7 5700U laptop; Ryzen 9 5900HX + RTX 3070 Mobile laptop; and Jetson TX2 / 8 GB shared memory. Detailed OS/runtime gaps are explicit. The TX2 ran a CPU port of Blitz; **current Dorado support on TX2 is not established and must not be assumed**.

| Dataset              | Recorded input                                                              | Use                                                         |
| -------------------- | --------------------------------------------------------------------------- | ----------------------------------------------------------- |
| [D1](datasets/D1.md) | DeepMod2 v0.3.0; human; 59 POD5 reads; Dorado-detected R10.4.1/E8.2/400 bps | Smoke and preliminary comparison; not a training corpus.    |
| [D2](datasets/D2.md) | ONT Zymo fecal; 4,000 POD5 reads; recovered R10.4.1 / 5 kHz file             | Likely input to the historical model-tier evaluation.       |
| [D3](datasets/D3.md) | Squigulator E. coli; 200 BLOW5 reads                                        | Simulation; generator and scoring details TBD.              |
| [D4](datasets/D4.md) | Blitz fixture; 48 FAST5 reads; 9,033,454 samples; inspected 4 kHz metadata  | Regression/thread scaling; old R9.4-labelled acquisition.   |
| [D5](datasets/D5.md) | Wick A. pittii; 4,467 FAST5 reads; 1,290,238,981 samples; 4 kHz             | Larger workload/evaluation; archive hashes and Wick reference genome recorded. |
| [D6](datasets/D6.md) | ONT Zymo fecal; 48,000 POD5 reads; R10.4.1 / 5 kHz                         | Available benchmark input. The D2 candidate's reads are included. |
| [D7](datasets/D7.md) | ONT Zymo fecal; 48,000 BLOW5 reads; R10.4.1 / 5 kHz                        | Paired with D6 by read ID, order, sample count and calibration. |

R10.4.1 training data and separately held-out reference evaluation data still need selection and documentation. No large signal files or model weights are included.

## Benchmark dimensions and methodology

[Methodology](docs/methodology.md) defines stage and full-command timing, samples/s, bases/s, latency, memory, scoped power, energy, samples/J or bases/J, output consistency, reference accuracy and real-time capacity. GPU device power, CPU package power, Jetson module input and wall power are distinct. A theoretical 512-channel target is 2.56 million samples/s at 5 kHz or 2.048 million at 4 kHz; exceeding it in a short test does not establish stable queues or acceptable latency.

The [MLCommons Benchmark Development page](docs/mlcommons-alignment.md) records Project 22’s evidence, prospective workload design and remaining engineering work. The [scenario definitions](configs/scenarios/) cover offline and sustained throughput, power, accuracy, streaming, chunk sweeps and format comparisons. A shared scenario runner remains to be built.

## Repository map

```text
README.md, CONTRIBUTING.md, .gitignore, requirements-dev.txt
docs/
  methodology.md, mlcommons-alignment.md, sources.md, gaps.md
  results/                   # Interpretation and limitations
  platforms/                 # TX2, Windows/CUDA, WSL, Apple/Metal
harness/
  runners/                   # Execution wrappers pending
  telemetry/                 # Collectors pending
  analysis/                  # Metadata validation and table/card rendering
configs/
  experiments/               # Historical records; commands missing
  scenarios/                 # Proposed scenario definitions
schemas/                     # Experiment/system/model/dataset JSON Schemas
systems/, models/, datasets/ # JSON metadata + generated Markdown cards
results/
  raw/                       # Reserved for original evidence, currently empty
  summaries/                 # Report transcriptions and generated tables
ports/                       # Owned patch recovery/compatibility documentation
```

## Reproduction path

1. Select an [experiment record](configs/experiments/) and inspect its limitations. Current records are metadata, not executable recipes: exact commands are missing from the supplied reports.
2. Recover the original invocation, environment, input/model artifacts and checksums; resolve the relevant catalogue and platform gaps.
3. Use the scenario's explicit timing, warm-up, repetition and telemetry protocol. Save original evidence under the [results convention](results/README.md), with large artifacts hosted externally.
4. Validate outputs, align to a pinned reference for accuracy, then generate tables with their source records. A teammate independently reproduces before upgrading result status.

Foundation checks (Python 3.10+):

```sh
python -m pip install -r requirements-dev.txt -r requirements-analysis.txt
python harness/analysis/validate_metadata.py
python harness/analysis/render_summaries.py --check
python -m pytest -q
```

Reference accuracy for any basecaller's FASTQ: `python harness/analysis/reference_accuracy.py reads.fastq reference.fasta --out-dir <evidence folder>`. It writes `accuracy.json` (mapped fraction, median/mean/pooled identity, substitution/insertion/deletion rates, reference and FASTQ SHA-256) and per-read `alignments.csv`.

Edit catalogue JSON or `results/summaries/report-observations.json`, then run the renderer without `--check` to update cards and tables. The shipped analysis tools score and verify reference accuracy. The next SoCall priorities are repeat full-D5 measurements, remaining stage profiling and rate-controlled replay. See [open measurement questions](docs/gaps.md#recommended-github-issues).
