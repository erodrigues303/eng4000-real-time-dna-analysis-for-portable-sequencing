# blitz-network64

| Field | Recorded value |
|---|---|
| model id | blitz-network64 |
| basecaller | DeepNano-Blitz / deepnano2 0.1 |
| full model name | DeepNano-Blitz Net64 (rnn64.txt) |
| architecture | 1D convolution and max-pooling, then four serial gated recurrent units with alternating directions and a five-class CTC output. |
| layers blocks | Two signal features feed a kernel-33 convolution with 64 output channels. Max pool kernel and stride 3. Four width-64 GRUs alternate forward/backward; the linear head maps 64→5. |
| parameter count | 104453 |
| numerical precision | The pinned rnn64.txt serializes decimal weights. The x86 Rust loader parses them as f32; the model uses f32 arrays and single-precision MKL SGEMM. The team's ARM64 implementation and exact runtime types require the original port revision. |
| decoder | CTC beam search over A/C/G/T and blank. Beam width 5 in recorded CPU tests; run-specific pruning thresholds are unverified. |
| framework runtime | Python/Rust; x86 MKL path; TX2 owned ARM64 math-library port |
| target chemistry | R9.4.1 per upstream README at the documented revision; exact motor and training acquisition settings are unverified. |
| sampling rate hz | TBD — needs verification |
| chunk input assumptions | Pinned upstream caller uses normal windows of 1,560 samples advanced by 1,500, with a separate tail path. FAST5 input and OMP_NUM_THREADS=1 recorded for desktop follow-ups. Verify the ARM64 port kept the same chunking. |
| training data | TBD — needs verification |
| weights source | deepnano2/weights/rnn64.txt in upstream commit 15bd04b94c291debac75823811a2c86820dda589, the revision documented for Brian's follow-up build. SHA-256 is for that text file. |
| weights sha256 | 3fc26c994c0860eb1c02b97d8552b52e0f3bc4b9835d9f56702c7b3097683a60 |
| status | historical-preliminary |
| limitations | Parameter count is the sum of all 52 weight and bias arrays in the pinned upstream text file; checked each declared shape against its scalar count.<br>Compare the original desktop and TX2 weight-file hashes to the pinned upstream hash. The exact TX2 port revision and local weight identity remain unverified.<br>Historical acquisition model names in FAST5 metadata are not this neural network. |

<small>Sources: B pp.7,11–12; P pp.7,15; Pinned upstream rnn64.txt matrix dimensions and Rust model, loader, and caller source. Source IDs are listed in the [evidence register](../docs/sources.md). Fields marked TBD are unverified and are not inferred from product names or chemistry.</small>
