# MLCommons Benchmark Development

## Overview

Project 22 uses MLPerf Inference Edge to guide the design of a shared nanopore basecalling benchmark. **Offline is the closest scenario for the recorded-file experiments.** The project already uses fixed inputs, separate reference scoring, and traceable run records in selected studies. A shared execution harness, sustained replay, and whole-system power measurements are still pending. The measurements on this site are Project 22 research results.

[Basecaller Benchmarking](../benchmarking/index.md) · [SoCall Engineering](../socall/index.md) · [Benchmark Methodology](methodology.md)

## MLPerf Methodology Review

**System type, scenario, and workload.** Edge is the best fit for the Jetson deployment. Within Edge, the Whisper speech-to-text benchmark is the closest workload analogy in the reviewed rules. It transcribes recorded audio, runs Offline, and checks word error rate against a quality target. Basecalling transcribes electrical signal and our D5 study evaluates mapping fraction and read identity. Basecalling has no task definition in the reviewed Edge suite. MLPerf Tiny provides a secondary energy reference for substantially smaller devices. [MLPerf Inference Edge](https://mlcommons.org/benchmarks/inference-edge/) · [Inference benchmark definitions](https://github.com/mlcommons/inference_policies/blob/master/inference_rules.adoc) · [MLPerf Tiny](https://mlcommons.org/benchmarks/inference-tiny/)

**Division and availability.** Comparing different basecaller models on the same input is analogous to the flexibility of the Open division for established tasks. Comparing SoCall runtimes with the same model is closer to the design of a Closed comparison. The private, experimental SoCall stack resembles the Research, Development, or Internal (RDI) availability category. These are methodological analogies and do not assign a submission classification. [MLPerf Inference submission guide](https://docs.mlcommons.org/inference/submission/)

LoadGen starts timing after the system signals readiness, schedules requests and tracks completion. The reviewed scenario table uses a 600-second duration with scenario-specific query and sample conditions. Accuracy is checked in a separate validation run using the same implementation. [MLPerf Inference rules](https://github.com/mlcommons/inference_policies/blob/master/inference_rules.adoc)

| Official MLPerf scenario | Request pattern and metric | Application to basecalling |
|---|---|---|
| Offline | One query makes all test inputs available at once. The metric is throughput. | Closest to our recorded-file tests. Report both signal samples/s and bases/s. |
| Single Stream | Each request follows completion of the previous one. The metric estimates 90th-percentile latency using early stopping. | Measure sequential latency for a defined read or chunk and specify when its output is available. |
| Multi Stream | Each query contains eight samples and follows completion of the previous query. The metric estimates 99th-percentile latency using early stopping. | Use grouped queries to study batching. Define channel occupancy and arrival timing separately. |
| Server and Interactive | In the reviewed Datacenter rules, requests follow a Poisson arrival model and throughput is constrained by workload-specific latency limits. | Borrow the arrival-rate and latency controls. Use a measured or explicitly defined arrival pattern for nanopore replay. |

Offline, Single Stream and Multi Stream are the Edge scenarios, with applicability varying by benchmark. For nanopore replay, a recorded or explicitly defined schedule would release channel chunks independently of processing completion. The replay would track both arrivals and output availability, including queue delay, tail latency, backlog, late outputs, and drops. Single Stream and Multi Stream issue the next query after the previous one completes. The Datacenter Server scenario informs the independent arrival design, and the project would use channel timing in place of a Poisson schedule. Replay remains a proposed test. [MLPerf Inference submission guide](https://docs.mlcommons.org/inference/submission/#scenarios) · [Project 22 streaming methodology](methodology.md#real-time-capacity-and-streaming)

### Power measurement and reporting

MLPerf Inference Power measures whole-system AC at the wall with a supported analyzer. The workflow uses LoadGen timestamps to match the power window to the same performance run. Published results give system power for Offline and Server and energy per stream for Single Stream and Multi Stream. Project 22 currently records module-input or CPU-package telemetry. In SOCALL-021, **9.57 W** describes TX2 module input over the **734 s** capture, including setup and warm-up. The throughput figure uses the **708.5 s** file-processing interval. The two windows cannot be combined to derive efficiency for the timed interval. [MLPerf power rules](https://github.com/mlcommons/inference_policies/blob/master/power_measurement.adoc) · [Edge power result fields](https://mlcommons.org/benchmarks/inference-edge/#submission-information) · [SOCALL-021 measurement scope](../socall/tensorrt-throughput.md#power-and-memory)

### Result reporting and validation

MLPerf publishes scenario metrics alongside system and software descriptions, metadata, and code links. A submission packages structured results and logs for a submission checker, and pairs each performance result with a separate accuracy run of the same implementation. Project 22 links its summaries to experiment IDs, configurations, model and system records, and available evidence. D5 scoring is separate from timing, and the SoCall FP16 study applies an accuracy budget against its FP32 control. A common basecaller acceptance threshold, shared runner, uniform output logs, and independent rerun remain open. The project’s checker validates its records and saved evidence using its own format. [MLPerf results and submission guide](https://docs.mlcommons.org/inference/submission/#4-preparing-results-for-submission) · [Project 22 experiment registry](../experiments/index.md) · [SoCall accuracy budget](../socall/output-verification.md)

## Current Project Progress

The team can already profile an offline run, score saved outputs against a common reference and trace key findings to experiment records. The latest embedded result is **1.821 million samples/s on the full D5 workload**, about twice the earlier SoCall TX2 D5 baseline and **88.9% of the 4 kHz full-channel rate**. This is the strongest current evidence for sizing a streaming test. [SoCall throughput investigation](../socall/tensorrt-throughput.md)

| Area | What the team has measured or built | Next evidence needed |
|---|---|---|
| Datasets | D1 provides a 59-read, 5 kHz hardware fixture. D4 provides a small 4 kHz repeatability fixture. D5 provides 4,467 reads, 1.29 billion samples and a pinned bacterial reference. [Datasets](../datasets/index.md) · [D5 record](../datasets/D5.md) | Choose redistributable, chemistry-specific evaluation sets, document representativeness and check possible training overlap. |
| Models and systems | The catalogues identify Dorado HAC v6, Blitz network 64 and SoCall’s 446,893-parameter CNN–CTC model, with separate records for the original and reflashed TX2 environments. [Models](../models/index.md) · [Systems](../systems/index.md) | Complete weight, code, runtime and precision provenance. Choose an accessible reference implementation. |
| Offline timing and repeats | Dorado ran on CPU, CUDA and Metal. Its historical D1 results use tool-reported basecalling intervals. Blitz used three full-command runs per thread setting in BLITZ-005 and averaged **315.31 ± 0.65 s** in three eight-thread full-D5 runs. [Dorado hardware comparison](../benchmarking/hardware-throughput.md) · [BLITZ-005](../experiments/BLITZ-005.md) · [BLITZ-007](../experiments/BLITZ-007.md) | Repeat using common start and finish points, input, cache policy and output completion checks. |
| Reference accuracy | The D5 comparison scores **4,467 shared read IDs** for Blitz and the original M2 SoCall configurations. The latest SoCall TX2 output reached **79.38% median mapped-read identity** and **97.38% mapped**. [D5 comparison](../benchmarking/d5-accuracy.md) · [SOCALL-021](../experiments/SOCALL-021.md) | Set acceptance thresholds and test them on additional held-out datasets with common scoring and failure accounting. |
| Power, energy and memory | Blitz logged CPU-package power and integrated energy in separate sessions. Blitz’s ARM64 TX2 test and the SoCall GPU studies recorded module-input power. The latest SoCall D5 capture averaged **9.57 W** at module input and recorded **3,532 MiB** peak process RSS. [Blitz CPU energy](../benchmarking/cpu-parallelism.md) · [BLITZ-009](../experiments/BLITZ-009.md) · [SOCALL-021](../experiments/SOCALL-021.md) | Calibrate sensors, repeat runs, match energy and timing windows, and measure whole-system AC power for system-level comparisons. Define host and device memory boundaries. |
| Embedded optimization | On the reflashed **Jetson TX2, JetPack 4.6.6**, decoder vectorization delivered **1.90×** throughput against its D1 control with byte-identical FASTQ. BatchNorm folding and TensorRT then accelerated inference. The FP16-enabled engine processed D5 in **708.5 s**, including FAST5 reads through FASTQ writing. Setup, indexing and warm-up were outside that interval. [Decoder study](../socall/greedy-decoder.md) · [SOCALL-011](../experiments/SOCALL-011.md) · [SOCALL-021](../experiments/SOCALL-021.md) | Repeat the full D5 run across sessions and measure the effect of overlapping input processing with inference. |
| Streaming | The preloaded D1 TensorRT run averaged **2,047,572 samples/s** over 15 timed passes across three processes. The project has defined a streaming scenario concept. [SOCALL-019](../experiments/SOCALL-019.md) · [Streaming protocol](methodology.md#real-time-capacity-and-streaming) | Implement timestamped replay and measure queue growth, missed deadlines, dropped input and sustained output under controlled arrivals. |
| Execution and validation | Experiment configs, versioned records, raw evidence, metadata schema checks and reference-scoring scripts are in place. The website links measurements back to run records. [Experiment registry](../experiments/index.md) · [Reproduction guide](../resources/reproduce.md) | Build a common execution harness with adapters, workload scheduling and result validation. Current automation validates records and saved evidence. Shared basecaller execution and LoadGen integration remain to be developed. |

## Benchmark Design Considerations

| Decision | What the benchmark needs to define |
|---|---|
| Workload and accounting | Use raw signal samples for throughput and completed reads and emitted bases for output accounting. Specify chunk size, overlap, stitching, and how repeats and overlapping samples count. Use recorded input for offline capacity and timestamped arrivals for streaming. |
| Datasets and models | Group runs by compatible chemistry and sample rate. Pin signal and reference manifests and record model version, architecture, parameter count, precision and preprocessing. Separate same-model implementation comparisons from different-model basecaller comparisons under a common accuracy test. |
| Performance and memory | Time the full signal-to-output pipeline and report inference-only timings separately. Report samples/s, bases/s, run variability, latency percentiles and host/device memory peaks with their respective scopes. |
| Real-time operation | Set arrival rates, queue limits, and chunk-arrival-to-output latency endpoints. Require stable backlog and account for late and dropped input over a sustained interval. The theoretical 512-channel targets are **2,560,000 samples/s at 5 kHz** and **2,048,000 samples/s at 4 kHz**. Actual arrivals depend on active channels and acquisition conditions. |
| Accuracy | Compare mapping fraction and reference-aligned identity with a common reference and scorer. Count missing and unmapped reads explicitly. Use output checks to distinguish repeatability from read-level differences due to precision or decoding. |
| Power and energy | Record average and sampled peak power, integrated joules and samples/J over matching workload and measurement windows. Distinguish CPU-package, GPU-device, Jetson module-input and whole-system AC power. |

## Readiness for an MLCommons Proposal

Nanopore basecalling is absent from the Inference and Tiny task lists we reviewed. The Inference Open division allows alternative implementations for established benchmark tasks. Adding basecalling would require discussion with the MLCommons Inference working group as a possible new benchmark. [MLPerf Inference rules](https://github.com/mlcommons/inference_policies/blob/master/inference_rules.adoc) · [MLPerf Tiny suite](https://mlcommons.org/benchmarks/inference-tiny/) · [New Benchmark Checklist](https://github.com/mlcommons/inference_policies/blob/master/new_benchmark_checklist.md)

| Area | Available today | Needed before a credible proposal |
|---|---|---|
| Scope and scenarios | Edge is the best methodological fit. The team has offline records and a replay design. | Choose the category, workload units and candidate scenarios. Document how nanopore replay differs from official query scheduling. |
| Validation sets and ground truth | D5 has a pinned bacterial reference and a shared input set. | Freeze dataset manifests, unique input counts, a small test subset and the size of the query sample library. Document access, licences and possible training overlap. |
| Reference model and implementation | Several tools run and have model records. The SoCall implementation and weights are private. | Select a reproducibly accessible model and runner. Pin versions and expected output, and record parameter count, FLOPs, data type and minimum system requirements. |
| Accuracy evaluator | The project scores saved FASTQ against a pinned reference and validates the D5 comparison from saved alignments. | Define the reference accuracy target, output format for the evaluator and checks for incomplete inputs or outputs. |
| Workload generation | Fixed input files and repeat counts are documented in run configs. | Implement deterministic offline issuance and replay traces. Evaluate scheduling and equal-issue behavior for variable-length input where relevant. |
| Performance and latency | Full-command, stage and timed-pass measurements exist, with repeated runs for several workloads. | Standardize timing boundaries, define latency limits where applicable, and demonstrate an entire validation run and a smaller smoke test. |
| Power | CPU-package and TX2 module-input measurements provide engineering baselines. | Demonstrate synchronized, repeatable whole-system AC measurements under the applicable power workflow. |
| Reproducibility | Catalogues, commands, artifact checksums, schemas and an evidence layout exist, with gaps in some historical records. | Publish the supported setup, dependencies, download and execution instructions, then reproduce a complete run independently. |
| Compliance | The team has output regression and metadata checks. | Pin the rule revision, identify applicable compliance tests and resolve use of LoadGen and any benchmark-specific validation. |
| Logs and validation | Saved timings, stage profiles, alignment results and telemetry can be traced to individual runs. | Standardize machine-readable and human-readable outputs, supply example performance and accuracy logs, and verify compatibility with the submission checker if the benchmark advances. |

## Next Steps

1. Freeze a chemistry-matched evaluation set, reference model and scorer. Use D5 for the first reproducible comparison and retain a smaller subset for setup tests.
2. Run Blitz and SoCall through a shared offline protocol on supported hardware. Match input and timing boundaries, then compare throughput, accuracy, memory and variability.
3. Build timestamped replay using the same workload definitions. Establish acceptable backlog growth, output deadlines and drop limits, and test across sustained runs.
4. Synchronize and repeat power measurements, adding whole-system AC capture. Keep scoped telemetry for engineering diagnosis.
5. Package the runner, environment, sample logs and validator, then reproduce the benchmark independently.
6. Review the resulting evidence with Prof. M before approaching the MLCommons Inference working group.
