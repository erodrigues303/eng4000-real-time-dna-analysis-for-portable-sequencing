# BatchNorm Folding and PyTorch FP16 on Jetson TX2

Inference accounted for 92.5% of the D1 wall time after the decoder change. The team folded five BatchNorm layers into their preceding convolutions to reduce inference work, then tested whether half precision improved performance on the TX2 GPU. [Decoder profile](../experiments/SOCALL-010.md)

| Configuration | D1 mean samples/s | D5 samples/s |
|---|---:|---:|
| PyTorch FP32, original model | [964,038](../experiments/SOCALL-012.md) | [906,186](../experiments/SOCALL-011.md) |
| PyTorch FP32, BatchNorm folded | [997,182](../experiments/SOCALL-013.md) | [944,755](../experiments/SOCALL-015.md) |
| PyTorch FP16, folded, FP32 log-softmax | [841,616](../experiments/SOCALL-014.md) | [807,280](../experiments/SOCALL-016.md) |

D1 used an unchanged same-session control and three process runs per variant. Each D5 variant had one timed pass with FAST5 reading. Folding improved throughput by **3.4% on D1** and **4.3% on D5**. All 59 D1 sequences matched the control after folding. The D5 mapped fraction and median identity were unchanged at the reported precision. [Output verification](output-verification.md)

PyTorch FP16 passed the D5 accuracy budget but was about **15% slower** than folded FP32 on both workloads. An inference-only check showed the same ordering. The cuDNN accumulation explanation remains unverified. The result motivated testing the folded model in TensorRT, whose builder reported fast FP16 support on this board. [TensorRT investigation](tensorrt-throughput.md)
