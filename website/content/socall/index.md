# SoCall Engineering

SoCall is the lab’s CNN–CTC basecaller with 446,893 parameters. Project 22 built the signal-to-FASTQ pipeline around the supplied FP32 weights and optimized it for the Jetson TX2. The original bottleneck was the Python greedy decoder. After vectorizing it, the team accelerated the model forward pass with TensorRT.

<div id="baseline-characterization"></div>
<div id="profiling-and-bottlenecks"></div>

## Current performance

**SoCall processed the full D5 dataset at 88.9% of the theoretical 4 kHz MinION rate, about twice the earlier D5 GPU baseline.** Sustained streaming remains to be tested.

<!-- socall:milestones -->

The 512-channel references are 2,048,000 samples/s at D5’s 4 kHz and 2,560,000 samples/s at D1’s 5 kHz. D5 contains 4,467 reads and 1.29 billion samples. D1 is a 59-read preloaded workload. The latest runs use a TensorRT 8.2.1.9 FP16-enabled engine on the JetPack 4.6.6 TX2 GPU in MAXN with locked clocks, 4,800-sample chunks, zero overlap and batch size 64. [TX2 system](../systems/jetson-tx2-jp466.md) · [D5](../datasets/D5.md) · [D1](../datasets/D1.md)

## Next possible steps for further optimization { #next-candidates }

1. **Speed up normalization.** Vectorize median/MAD normalization or test a GPU implementation compatible with the TX2’s Python 3.6 environment. Normalization accounted for **8.1%** of the timed D5 pass. [D5 stage timings](../experiments/SOCALL-021.md)
2. **Overlap reading with inference.** Move FAST5 reading, normalization, and chunking into a producer thread that feeds a bounded queue. FAST5 reading accounted for **7.4%** of the timed D5 pass. [D5 stage timings](../experiments/SOCALL-021.md)
3. **Batch chunks across reads.** Sweep batch sizes from 16 to 1,024 on the development machine, then test the two or three best configurations on the TX2.
4. **Tune chunk sizes and investigate deletions.** Sweep chunk size and overlap on a D5 subset, then confirm the best setting on full D5. Investigate the source of deletion errors. The FP16-enabled TensorRT run with greedy decoding recorded a **9.6% pooled deletion rate**. [D5 output verification](output-verification.md)
5. **Explore retraining on R10.4.1.** Build a training loop and identify versioned, reference-backed R10.4.1 datasets for about 15 isolates from non-pathogenic model organisms. Reserve independent isolates for evaluation. [R10.4.1 training-data status](../resources/training-data.md)

## Engineering investigations { #optimization-studies }

| Investigation | What the team found |
|---|---|
| [From Baseline to Real Time: SoCall Optimization Path](optimization-path.md) | Summary of every step, with throughput, stage-time and GPU-versus-CPU charts. |
| <span id="architecture-and-implementation"></span>[SoCall Bring-up and Jetson TX2 Baseline](tx2-baseline.md) | Established the original FP32 pipeline and identified decoding as a major bottleneck. |
| <span id="greedy-decode-vectorisation-tx2-d1"></span>[Removing the Greedy CTC Decoding Bottleneck](greedy-decoder.md) | Nearly doubled throughput with byte-identical FASTQ output. |
| <span id="batchnorm-folding-and-fp16-tx2-d1-and-d5"></span>[BatchNorm Folding and PyTorch FP16 on Jetson TX2](folding-and-precision.md) | Folding improved throughput. PyTorch FP16 slowed inference on this TX2. |
| <span id="tensorrt-engines-tx2-d1-and-d5"></span>[TensorRT Inference and the MinION Throughput Gap](tensorrt-throughput.md) | Engine acceleration doubled D5 throughput and exposed the remaining pipeline costs. |
| <span id="correctness-and-verification"></span><span id="d5-reference-accuracy-comparison"></span>[SoCall Output Consistency and Reference Accuracy on D5](output-verification.md) | The TensorRT FP16 engine passed the D5 accuracy budget. Some read-level differences remain unexplained. |

## Reproducibility { #shared-scientific-foundation }

[Experiment registry](../experiments/index.md) · [SoCall model](../models/socall-private.md) · [Jetson deployment notes](../docs/platforms/jetson-tx2.md) · [Measurement protocol](../docs/methodology.md) · [Reproduction and access](../resources/reproduce.md)
