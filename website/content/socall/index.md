# SoCall Engineering

SoCall is the lab’s CNN–CTC basecaller with 446,893 parameters. Project 22 built the signal-to-FASTQ pipeline around the supplied FP32 weights and optimized it for the Jetson TX2. The original bottleneck was the Python greedy decoder. After vectorizing it, the team accelerated the model forward pass with TensorRT.

<div id="baseline-characterization"></div>
<div id="profiling-and-bottlenecks"></div>

## Current performance

**SoCall processed the full D5 dataset at 88.9% of the theoretical 4 kHz MinION rate, about twice the earlier D5 GPU baseline.** Sustained streaming remains to be tested.

<!-- socall:milestones -->

The 512-channel references are 2,048,000 samples/s at D5’s 4 kHz and 2,560,000 samples/s at D1’s 5 kHz. D5 contains 4,467 reads and 1.29 billion samples. D1 is a 59-read preloaded workload. The latest runs use a TensorRT 8.2.1.9 FP16-enabled engine on the JetPack 4.6.6 TX2 GPU in MAXN with locked clocks, 4,800-sample chunks, zero overlap and batch size 64. [TX2 system](../systems/jetson-tx2-jp466.md) · [D5](../datasets/D5.md) · [D1](../datasets/D1.md)

## Next engineering problem { #next-candidates }

The D5 pipeline needs about **12.5% more throughput** to match 2,048,000 samples/s. Inference took 76.1% of the timed pass. FAST5 reading and normalization together took 15.5%. The next step is to test how much of that work can overlap inference, then measure backlog and output latency under rate-controlled replay. [TensorRT investigation](tensorrt-throughput.md#remaining-throughput-gap)

## Engineering investigations { #optimization-studies }

| Investigation | What the team found |
|---|---|
| <span id="architecture-and-implementation"></span>[SoCall Bring-up and Jetson TX2 Baseline](tx2-baseline.md) | Established the original FP32 pipeline and identified decoding as a major bottleneck. |
| <span id="greedy-decode-vectorisation-tx2-d1"></span>[Removing the Greedy CTC Decoding Bottleneck](greedy-decoder.md) | Nearly doubled throughput with byte-identical FASTQ output. |
| <span id="batchnorm-folding-and-fp16-tx2-d1-and-d5"></span>[BatchNorm Folding and PyTorch FP16 on Jetson TX2](folding-and-precision.md) | Folding improved throughput. PyTorch FP16 slowed inference on this TX2. |
| <span id="tensorrt-engines-tx2-d1-and-d5"></span>[TensorRT Inference and the MinION Throughput Gap](tensorrt-throughput.md) | Engine acceleration doubled D5 throughput and exposed the remaining pipeline costs. |
| <span id="correctness-and-verification"></span><span id="d5-reference-accuracy-comparison"></span>[SoCall Output Consistency and Reference Accuracy on D5](output-verification.md) | The TensorRT FP16 engine passed the D5 accuracy budget. Some read-level differences remain unexplained. |

## Reproducibility { #shared-scientific-foundation }

[Experiment registry](../experiments/index.md) · [SoCall model](../models/socall-private.md) · [Jetson deployment notes](../docs/platforms/jetson-tx2.md) · [Measurement protocol](../docs/methodology.md) · [Reproduction and access](../resources/reproduce.md)
