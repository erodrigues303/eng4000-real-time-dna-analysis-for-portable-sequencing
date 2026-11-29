# TensorRT Inference and the MinION Throughput Gap

Replacing the network forward pass with TensorRT produced the largest inference gain. The FP16-enabled engine reached **1.821 million samples/s** on the full D5 file-processing pass, **88.9%** of the theoretical 4 kHz full-channel rate.

## Engine and workload comparison

The team exported the folded model to ONNX opset 13 and built FP32 and FP16-enabled engines on the TX2 using TensorRT 8.2.1.9. The batch profile was 1–64, optimized for 64, with 4,800-sample inputs and a 1 GiB builder workspace limit. The launcher reused the existing normalization, chunking, greedy decoder and stitching.

| Runtime | D1 preloaded mean samples/s | D5 FAST5 samples/s |
|---|---:|---:|
| PyTorch FP32, original model | [964,608](../experiments/SOCALL-017.md) | [906,186](../experiments/SOCALL-011.md) |
| TensorRT FP32, folded | [1,764,090](../experiments/SOCALL-018.md) | [1,553,038](../experiments/SOCALL-020.md) |
| TensorRT FP16 enabled, folded | [2,047,572](../experiments/SOCALL-019.md) | [1,820,970](../experiments/SOCALL-021.md) |

D1 variants ran round-robin in three process runs each. The FP16-enabled engine averaged 2,047,572 samples/s over 15 timed passes, with a sample SD of about 2,400 samples/s. It reached **99.98%** of the 4 kHz reference and **80.0%** of D1’s 5 kHz reference. The D5 figures each describe one file-processing pass. The latest run processed 1,290,238,981 samples in 708.5 s, including FAST5 reading through FASTQ writing. Setup, read indexing and warm-up were timed separately. [D1 workload](../datasets/D1.md) · [D5 workload](../datasets/D5.md)

The FP32 engine already delivered **1.83×** the D1 control’s throughput. Enabling FP16 raised that to **2.12×**. The builder logs report about **147 ms** and **124 ms** mean host latency per batch of 64 for the FP32 and FP16-enabled engines respectively. Those timings describe engine execution on benchmark inputs. The specific TensorRT tactics responsible for the gain remain unprofiled. [FP32 engine evidence](../experiments/SOCALL-018.md) · [FP16 engine evidence](../experiments/SOCALL-019.md)

## Power and memory

On D5, the FP16-enabled engine averaged **9.57 W** at module input, peaked at **10.57 W**, and used **7.02 kJ** over the 734 s telemetry capture. The INA3221 readings include setup and warm-up and have not been independently calibrated. Peak process RSS was **3,532 MiB**, and the system reported **3,853 MB** peak RAM. The **17.3 MiB** CUDA figure covers the PyTorch allocator, which excludes the engine’s own allocations. [D5 telemetry](../experiments/SOCALL-021.md)

## Remaining throughput gap

The D5 pass needs about **78.6 seconds less wall time** to match 512 channels at 4 kHz. Inference took 539.4 s, normalization 57.3 s and FAST5 reading 52.5 s. The measured inference stage alone corresponds to about 2.39 million samples/s. Test input and normalization overlap first, then check whether further inference gains are needed. Rate-controlled replay should measure timestamped arrivals, queue growth, drops, completed output, tail latency and thermal stability before making a sustained real-time claim. [Streaming measurement protocol](../docs/methodology.md#real-time-capacity-and-streaming)
