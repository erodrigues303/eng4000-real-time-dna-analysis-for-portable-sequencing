# Model catalogue

| Model with recorded execution | What is documented |
|---|---|
| [SoCall](socall-private.md) | Five-block 1D CNN with a CTC output head, **446,893 parameters**, supplied FP32 checkpoint and SHA-256, greedy and beam decoding, and measured PyTorch and TensorRT variants. The supervisor confirmed R9.4.1 training chemistry and recalled likely 4 kHz. |
| [Dorado HAC v6](dorado-hac-v6.md) | Three convolutions, seven factorized LSTM layers and CRF beam search. **9,808,240 parameters**, FP32 stored weights, and CPU, CUDA and MPS precision paths checked against v2.1.2 source. |
| [Dorado modified-base companion](dorado-hac-v6-modified.md) | Dual-input convolutional/LSTM classifier. **2,923,451 parameters**, FP32 stored weights and FP16 CUDA tensors from v2.1.2 source. |
| [DeepNano-Blitz network 64](blitz-network64.md) | Convolution, max pooling, four alternating GRUs and a CTC decoder. **104,453 parameters** and FP32 x86 execution from the pinned weights/source. |
| [Slorado HAC v5](slorado-hac-v5.md) | **Slorado v0.7.0** is inferred from the team's report that it used the latest BonsonW release. The matching HAC v5 archive has a convolutional/LSTM CRF architecture and **6,425,328 FP32 parameters**. |

[DeepNano-Coral](deepnano-coral-reviewed.md) and Bonito v1.1.0 have source-review notes. The exact Fast/HAC artifacts for the exploratory D2/D3 runs remain unidentified.
