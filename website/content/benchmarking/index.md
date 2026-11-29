# Basecaller Benchmarking

Technical investigations into nanopore basecalling performance, accuracy, energy efficiency, and embedded execution.

## Benchmark summary

| Question | Result and measurement scope | Supporting evidence |
|---|---|---|
| **How does Dorado throughput vary across hardware?** | The 59-read D1 test used the same named HAC model on CPU, NVIDIA CUDA, and Apple Metal. The RTX 4070 reached 19.95 million samples/s during the reported basecalling interval. The complete command took about 12 s. Input hashes and consistent end-to-end timing are missing from these early records. | [Hardware results](hardware-throughput.md) · [D1 input](../datasets/D1.md) |
| **How do the basecallers score against a common reference?** | On the 4,467 D5 read IDs, Blitz reached 88.09% median mapped-read identity. The latest SoCall TX2 output reached 79.38%. The analysis covers one isolate, reports mapping rate separately, and measures read-level identity. | [Accuracy distributions, paired analysis, and per-read data](d5-accuracy.md) · [D5 input and reference](../datasets/D5.md) |
| **How fast does SoCall process a large workload on the Jetson TX2?** | The FP16-enabled TensorRT engine reached 1.821 million samples/s in one D5 pass from FAST5 reading through FASTQ writing. Setup, indexing, and warm-up were outside the timed pass. This is 88.9% of the theoretical 512-channel input rate at 4 kHz. Sustained arrivals and backlog are still unmeasured. | [TX2 runtime comparison](../socall/tensorrt-throughput.md) · [SOCALL-021 run record](../experiments/SOCALL-021.md) |
| **What power and memory did the hardware use?** | The same SoCall D5 experiment recorded 9.57 W average at TX2 module input over the telemetry capture, which included setup and warm-up, and 3,532 MiB peak process RSS. Blitz’s desktop power trial measured CPU-package power in a separate session. Compare power only when the electrical boundary and measurement window match. | [SoCall TX2 telemetry](../socall/tensorrt-throughput.md#power-and-memory) · [Blitz power and energy](cpu-parallelism.md) |

Use the [experiment registry](../experiments/index.md) to find configurations and available run artifacts. The [historical result tables](../evidence/index.md) preserve measurements transcribed from project reports. The [reproduction guide](../resources/reproduce.md) describes which commands are available and what a rerun requires. See [benchmark methodology](../docs/methodology.md) for timing, accuracy, and power definitions, and [MLCommons Benchmark Development](../docs/mlcommons-alignment.md) for the proposed workload design.

## Technical Investigations

---

### Phase 1 — Basecaller Exploration & Initial Benchmarking

*September 28 – November 6, 2026*
{: .benchmark-phase-date }

> #### Basecaller Exploration & Feasibility
>
> | Investigation | Scope |
> |---|---|
> | [Initial Basecaller Setup and Evaluation](initial-basecaller-setup.md) | Dorado and DeepNano-Blitz execution; Bonito and DeepNano-Coral compatibility review |
>
> #### Hardware Performance & Energy Efficiency
>
> | Investigation | Scope |
> |---|---|
> | [Dorado Cross-Platform Performance](hardware-throughput.md) | CPU, CUDA, and Metal performance across available hardware |
> | [DeepNano-Blitz CPU Scaling and Energy Efficiency](cpu-parallelism.md) | CPU thread scaling, runtime, memory, and energy efficiency |
> | [Jetson TX2: ARM64 Port and Embedded CPU Baseline](embedded-feasibility.md) | ARM64 port, embedded CPU performance, and module-input power |
>
> #### Model Configuration & Pipeline Evaluation
>
> | Investigation | Scope |
> |---|---|
> | [Dorado Model Configuration and Performance Tradeoffs](dorado-model-configuration.md) | Fast versus HAC performance and accuracy; modified-base overhead |
> | [POD5 vs BLOW5: Input Pipeline Performance](pipeline-overhead.md) | Input pipeline timing, memory, power, and energy comparisons |

---

### Phase 2 — Expanded Benchmarking & Validation

*November 7 – December 23, 2026*
{: .benchmark-phase-date }

> #### Basecaller Accuracy & Validation
>
> | Investigation | Scope |
> |---|---|
> | [DeepNano-Blitz vs SoCall: Reference Accuracy on D5](d5-accuracy.md) | Reference mapping and identity on D5, including the Jetson TX2 TensorRT follow-up |

---
