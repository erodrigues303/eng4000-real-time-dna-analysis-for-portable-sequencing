# SoCall Output Consistency and Reference Accuracy on D5

The TensorRT FP16-enabled engine passed the recorded D5 accuracy budget for greedy decoding. It changed individual sequences while keeping the aggregate reference scores close to the original TX2 GPU baseline.

| Configuration | Median mapped-read identity | Reads mapped |
|---|---:|---:|
| [Apple M2 FP32 greedy](../experiments/SOCALL-001.md) | 79.38% | 97.31% |
| [Apple M2 FP32 beam 5](../experiments/SOCALL-002.md) | 81.00% | 98.10% |
| [TX2 baseline FP32 greedy](../experiments/SOCALL-011.md) | 79.39% | 97.31% |
| [TX2 folded PyTorch FP32](../experiments/SOCALL-015.md) | 79.39% | 97.31% |
| [TX2 folded PyTorch FP16](../experiments/SOCALL-016.md) | 79.38% | 97.38% |
| [TX2 TensorRT FP32](../experiments/SOCALL-020.md) | 79.39% | 97.31% |
| [TX2 TensorRT FP16 enabled](../experiments/SOCALL-021.md) | 79.38% | 97.38% |

The FP16-enabled result changed median identity by −0.009 percentage points and mapped fraction by +0.067 points versus TX2 FP32. The recorded budget allows decreases of 0.10 and 0.20 points respectively. None of the 4,467 FP16-enabled sequences matched the baseline sequence exactly. [Reference scoring and cross-basecaller results](../benchmarking/d5-accuracy.md)

## Verification by change type

- **Decoder refactoring.** Compare FASTQ hashes when the change should preserve sequences and qualities exactly. That check passed for the selected vectorized decoder. [Decoder study](greedy-decoder.md)
- **FP32 model and runtime changes.** Compare log-probabilities and investigate sequence differences around near-ties. The TensorRT FP32 load check reported a maximum absolute log-probability difference of 2.48 × 10⁻⁵. Compared with folded PyTorch, 110 D5 reads each differed by one base. Aggregate reference scores matched at the displayed precision. The individual TensorRT differences still need tie-level verification. [TensorRT FP32 evidence](../experiments/SOCALL-020.md)
- **Platform and precision changes.** Score against the D5 reference and inspect paired reads. Different final-chunk policies explain many M2–TX2 differences. The cause of 64 observed mid-read disagreements is open. Beam search was measured on the M2. The TX2’s Python 3.6 ARM64 environment lacked the decoder build used for that test. [TX2 baseline verification](../experiments/SOCALL-011.md)

The next checks are to align final-chunk handling, resolve the remaining mid-read differences and repeat on additional compatible reference-backed workloads. Fixed-point accuracy and saturation checks remain future work.
