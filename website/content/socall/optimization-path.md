# From Baseline to Real Time: SoCall Optimization Path

This page summarizes the optimization steps on the Jetson TX2. The original pipeline ran at 25% of real-time on D1. After four changes, the same model and weights reached real-time on preloaded D1 and 88.9% on the full D5 file pass. Each step links to its own investigation and run records.

## Throughput at each step

![SoCall throughput on the Jetson TX2 after each optimization, on D1 and D5, against the real-time rate](../assets/socall-optimization-path.svg)

<!-- socall-path:steps -->

Real-time is 512 channels at 4 kHz, 2,048,000 samples/s, which matches the sampling rate SoCall's weights were trained for. D1 was recorded at 5 kHz; against its own 2,560,000 samples/s rate, the final D1 result is 80%. D1 runs process 59 reads preloaded in memory. D5 runs read 4,467 reads from FAST5, so file reading is included in their timing.

Each step was measured against a same-session control, so gains can be compared within a study. Absolute rates across steps come from different sessions on the same board. [Greedy decoder](greedy-decoder.md) · [BatchNorm folding and FP16](folding-and-precision.md) · [TensorRT](tensorrt-throughput.md)

## Where the time goes

![Share of SoCall's wall time spent in each pipeline stage, before and after optimization](../assets/socall-stage-shares.svg)

<!-- socall-path:stages -->

Inference and decoding used almost equal shares of the original pipeline. Decoding was a per-base Python loop on the ARM CPU, a problem in the wrapper rather than in the model. Vectorizing it on the GPU removed almost all of that time while reproducing the original FASTQ byte for byte. After TensorRT, inference is still the largest stage. On D5, file reading and normalization now take about 16% of the time, making them the next targets. [Next optimization candidates](index.md#next-candidates)

## The GPU is essential

![SoCall throughput on the TX2 GPU versus its CPU, on a log scale](../assets/socall-gpu-vs-cpu.svg)

The original pipeline ran about **<!-- socall-path:gpu-ratio -->×** faster on the TX2's GPU than on its CPU. The CPU run covered only 5 of the 59 D1 reads because a full pass would take hours. Any practical SoCall deployment on this board has to use the GPU. [CPU baseline](../experiments/SOCALL-005.md) · [GPU baseline](../experiments/SOCALL-004.md)

## Accuracy was preserved

The changes kept SoCall's accuracy on D5. Median identity went from 79.39% in the FP32 baseline to 79.38% with the TensorRT FP16 engine, within the project's 0.1-point FP16 budget. [Output consistency and reference accuracy](output-verification.md) · [Comparison with DeepNano-Blitz](../benchmarking/d5-basecaller-comparison.md)

## Limitations

One TX2 board, greedy decoding only, and offline passes over recorded files. Sustained streaming, thermal stability and calibrated power have not been measured.
