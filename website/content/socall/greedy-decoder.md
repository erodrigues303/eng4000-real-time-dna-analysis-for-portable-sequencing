# Removing the Greedy CTC Decoding Bottleneck

Vectorizing greedy CTC decoding nearly doubled TX2 throughput. The selected path performs argmax on the GPU and uses float64 for quality calculation. It reproduced the original FASTQ byte for byte.

## Controlled comparison

The baseline spent 47.3% of wall time in a per-base Python loop on the ARM CPU. The team ran an unchanged control and four replacements round-robin on preloaded D1, with three process runs per variant. [Original stage profile](../experiments/SOCALL-004.md)

| Record | Decoder | Mean samples/s | Output versus the original baseline |
|---|---|---:|---|
| [SOCALL-006](../experiments/SOCALL-006.md) | Per-base Python control | 507,518 | Identical FASTQ |
| [SOCALL-007](../experiments/SOCALL-007.md) | Vectorized CPU, float32 quality math | 939,502 | Identical sequences, two changed quality characters |
| [SOCALL-008](../experiments/SOCALL-008.md) | GPU argmax, float32 quality math | 966,791 | Identical sequences, two changed quality characters |
| [SOCALL-009](../experiments/SOCALL-009.md) | Vectorized CPU, float64 quality math | 946,386 | Identical FASTQ |
| [SOCALL-010](../experiments/SOCALL-010.md) | GPU argmax, float64 quality math | 964,273 | Identical FASTQ |

Two of 1,434,692 quality characters shifted by one Phred step when the logarithm ran in float32. Float64 restored the original quality strings. The selected GPU path delivered **1.90×** throughput against the same-session control. Decoding fell to **1.4%** of wall time and inference rose to **92.5%**. The team carried this decoder forward into the full D5 FP32 baseline, which reached 906,186 samples/s with FAST5 reading included. [Full D5 baseline](../experiments/SOCALL-011.md) · [Inference optimization](folding-and-precision.md)
