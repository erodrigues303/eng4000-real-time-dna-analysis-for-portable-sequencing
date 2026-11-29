# SoCall Bring-up and Jetson TX2 Baseline

The team implemented per-read median/MAD normalization, signal chunking, greedy and beam-search CTC decoding, and reference scoring around the supplied FP32 model. The Apple M2 pipeline established the initial D5 reference scores. The reflashed Jetson TX2 established the embedded baseline and exposed the cost of the per-base Python decoder. [Model and architecture](../models/socall-private.md) · [Jetson deployment notes](../docs/platforms/jetson-tx2.md)

## Baseline and stage profile

| TX2 run | Workload | Signal throughput | Finding |
|---|---|---:|---|
| [SOCALL-004](../experiments/SOCALL-004.md) | Full D1, GPU, no overlap | 509,055 samples/s | Eight passes across four processes. Output hashes matched across processes. |
| [SOCALL-003](../experiments/SOCALL-003.md) | Full D1, GPU, 300-sample overlap | 492,300–494,200 samples/s | Measured the throughput cost of overlap. |
| [SOCALL-005](../experiments/SOCALL-005.md) | Five D1 reads, CPU only | 2,043 samples/s | Inference accounted for 99.8% of the timed run. |

The GPU baseline used warmed, preloaded D1 input, 4,800-sample chunks and batch 64. Synchronized stage timing attributed **48.9%** of wall time to inference and **47.3%** to the Python greedy decoder. GPU utilization averaged 43.7% in the instrumented process. This made the decoder the first optimization target. Even the inference stage alone corresponded to only about 1.04 million samples/s. [Baseline configuration and evidence](../experiments/SOCALL-004.md) · [Decoder investigation](greedy-decoder.md)

D1’s 5 kHz R10.4.1 signal supports throughput and power characterization here. Reference accuracy comes from the 4 kHz D5 records. The five-read CPU result gives a deployment reference with a different workload size. [D1](../datasets/D1.md) · [D5 output verification](output-verification.md)
