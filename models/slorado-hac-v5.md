# slorado-hac-v5

| Field | Recorded value |
|---|---|
| model id | slorado-hac-v5 |
| basecaller | Slorado v0.7.0 (inferred from the team's report that it used the latest BonsonW release) |
| full model name | dna_r10.4.1_e8.2_400bps_hac@v5.0.0 (release-listed match for the reported HAC v5.0.0 model) |
| architecture | The inspected ONT HAC v5 archive uses three 1D convolutions followed by five alternating-direction LSTMs and a linear CRF encoder. |
| layers blocks | Conv channels 1→16→16→384 (kernels 5, 5, 19; strides 1, 1, 6); five LSTM layers of width 384; CRF projection with 1,024 learned scores. |
| parameter count | 6425328 |
| numerical precision | The 27 weight and bias tensors in the public archive are FP32. The historical Slorado process's runtime tensor and accumulator types remain unverified. |
| decoder | The inspected model uses a CRF head with state length 4, blank score 2.0 and score clamping. Effective Slorado decoder settings for the run are unverified. |
| framework runtime | Dorado-derived engine on NVIDIA RTX 4070 with BLOW5 input and FASTQ output. The v0.7.0 release offers an x86_64 Linux CUDA binary. |
| target chemistry | R10.4.1 / E8.2 / 400 bases/s for the release-listed model |
| sampling rate hz | 5000 |
| chunk input assumptions | The inspected model config specifies a 10,000-sample chunk and 500-sample overlap. Effective run settings are unverified. |
| training data | Pretrained Oxford Nanopore model. The archive config records a training-dataset fingerprint. The original examples, labels, and splits are undocumented in the project records. |
| weights source | Official Oxford Nanopore HAC v5.0.0 CDN model ZIP, listed for Slorado v0.7.0. SHA-256 identifies the inspected public ZIP and matches the Dorado v2.1.2 catalogue. |
| weights sha256 | b09d5c73d403c44d0d3e3cefb5ddc5bcee1f3d8cec4efd0872c16a32eba5ff41 |
| status | historical-preliminary |
| limitations | The run date and original Slorado version output are unavailable. The release tag is inferred from the team's description. The model details and checksum describe the matching public archive. Recover the original command and model directory to confirm the version and weights used on the RTX 4070.<br>Compared against Dorado HAC v6.0.0 with a different output format; cannot isolate file-format impact. |

<small>Sources: B p.16; P pp.14–15; Team account of using the latest BonsonW release; upstream v0.7.0 release notes, tag commit 0282d91b588509a87a3926251eb6b3ec11531ba2; Official Oxford Nanopore HAC v5.0.0 archive config.toml and tensor metadata. Source IDs are listed in the [evidence register](../docs/sources.md). Fields marked TBD are unverified and are not inferred from product names or chemistry.</small>
