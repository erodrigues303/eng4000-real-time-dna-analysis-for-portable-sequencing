# Basecaller Benchmarking

Technical investigations into nanopore basecalling performance, accuracy, energy efficiency, and embedded execution.

## Benchmark summary

| Question | Result | Supporting evidence |
|---|---|---|
| **How does Dorado throughput vary across hardware?** | On the 59-read D1 sample, the RTX 4070 reached 19.95 million samples/s, 779% of real-time at 5 kHz; CPU-only execution reached 0.26%. Early runs lack input hashes and full-command timing. | [Hardware results](hardware-throughput.md) · [D1 input](../datasets/D1.md) |
| **How do the basecallers compare on the same reads?** | On the 4,467 D5 reads, Blitz reached 88.09% median identity at about twice real-time on a desktop CPU; SoCall reached 79.38% at 88.9% of real-time on the Jetson TX2. The hardware differs between the two. | [Speed and accuracy on D5](d5-basecaller-comparison.md) · [Per-read accuracy](d5-accuracy.md) |
| **Can SoCall keep up with a MinION on the Jetson TX2?** | The TensorRT FP16 engine processed D5 at 1.821 million samples/s, 88.9% of the 512-channel 4 kHz rate, about twice the earlier TX2 result. Sustained streaming is still untested. | [SoCall optimization path](../socall/optimization-path.md) · [SOCALL-021](../experiments/SOCALL-021.md) |
| **What power did the hardware use?** | SoCall averaged 9.57 W at TX2 module input on D5; Blitz averaged 70 W of CPU-package power on the desktop. The boundaries differ, and the TX2 capture includes setup and warm-up. | [SoCall TX2 telemetry](../socall/tensorrt-throughput.md#power-and-memory) · [Blitz power and energy](cpu-parallelism.md) |

Use the [experiment registry](../experiments/index.md) to find configurations and available run artifacts. The [run guide](../resources/reproduce.md) has the commands to repeat them. See [benchmark methodology](../docs/methodology.md) for timing, accuracy, and power definitions, and [MLCommons Benchmark Development](../docs/mlcommons-alignment.md) for the proposed workload design.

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
> | [Basecaller Speed and Accuracy on D5](d5-basecaller-comparison.md) | Throughput, accuracy and power for every basecaller run on D5, in one table |

---
