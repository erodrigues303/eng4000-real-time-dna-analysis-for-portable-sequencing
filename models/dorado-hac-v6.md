# dorado-hac-v6

| Field | Recorded value |
|---|---|
| model id | dorado-hac-v6 |
| basecaller | Dorado 2.1.2 |
| full model name | dna_r10.4.1_e8.2_400bps_hac@v6.0.0 |
| architecture | Three 1D convolutions, seven alternating-direction factorized LSTM soft-output layers, a linear projection and a linear-chain CRF encoder. Verified in the official archive config.toml. |
| layers blocks | Conv channels 1→16→16→1,024 (kernels 5, 5, 19; strides 1, 1, 6); seven FLSTM layers with width 1,024 and inner dimension 128; linear 1,024→128; CRF projection with 1,024 learned scores before blank expansion. |
| parameter count | 9808240 |
| numerical precision | All 50 serialized weight/bias tensors are FP32. Dorado v2.1.2 source selects FP32 tensors on CPU and FP16 on CUDA with the Koi path. Apple MPS selects FP16 or falls back to FP32 CPU inference for FLSTM if its device check fails. The historical logs do not establish the Apple path or kernel accumulator types. |
| decoder | CRF beam search in Dorado v2.1.2, state length 4 (four bases), blank score 2.0 and expanded blank scores in the model config. CUDA starts beam search on GPU and finishes on CPU; effective run-specific decoder overrides are unverified. |
| framework runtime | Dorado CPU / CUDA / Metal tested |
| target chemistry | R10.4.1 / E8.2 / 400 bps |
| sampling rate hz | 5000 |
| chunk input assumptions | The official config specifies chunk size 12,288 and overlap 600 samples. DORADO-003 recorded chunk size 12,288 and automatic batch size 896; effective overlap and other runs' settings are unverified. |
| training data | Archive config provides a training-dataset fingerprint. The underlying training data and split are unverified. |
| weights source | Official Oxford Nanopore Dorado CDN model ZIP. SHA-256 identifies the complete ZIP and matches the Dorado v2.1.2 model registry. |
| weights sha256 | 5812471f26a59a717f8d56c2dffe5db603426cbf7701f9361ad3ad1f84ee51f6 |
| status | historical-preliminary |
| limitations | Public release archive inspected. The original model directories, BAM headers and backend logs for the historical runs are not present for a byte-for-byte or runtime-path check.<br>The count sums serialized weights and biases. It excludes constant CRF blank scores added at inference time. |

<small>Sources: B pp.7,9; P p.7; Official Dorado model archive config.toml and tensor metadata; Dorado v2.1.2 models.cpp and basecall source. Source IDs are listed in the [evidence register](../docs/sources.md). Fields marked TBD are unverified and are not inferred from product names or chemistry.</small>
