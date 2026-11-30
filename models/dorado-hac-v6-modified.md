# dorado-hac-v6-modified

| Field | Recorded value |
|---|---|
| model id | dorado-hac-v6-modified |
| basecaller | Dorado 2.1.2 |
| full model name | dna_r10.4.1_e8.2_400bps_hac@v6.0.0_5mCG_5hmCG@v1 |
| architecture | conv_lstm_v3. Separate signal and sequence convolutional encoders feed a merged convolution, two oppositely directed LSTMs and a three-class linear head. |
| layers blocks | Signal channels 1→4→16→128; sequence channels 36→16→128 for a 9-base context; merged convolution 256→384; two LSTMs of width 384; linear 384→3. |
| parameter count | 2923451 |
| numerical precision | All 23 serialized tensors use FP32, including the refinement lookup. Dorado v2.1.2 ModBaseCaller selects FP16 tensors for CUDA as used in the recorded RTX 4070 configuration. Internal accumulation precision is unverified. |
| decoder | Three-way softmax classifier at CG motifs over canonical C, 5hmC and 5mC. The companion consumes the simplex call and its signal mapping; runtime emission settings and historical BAM tags are unverified. |
| framework runtime | Dorado CUDA on RTX 4070 |
| target chemistry | R10.4.1 / E8.2 / 400 bps |
| sampling rate hz | 5000 |
| chunk input assumptions | Official config specifies a 192-sample model chunk and a 9-base sequence context. |
| training data | TBD — needs verification |
| weights source | Official Oxford Nanopore Dorado CDN model ZIP. SHA-256 identifies the complete ZIP and matches the Dorado v2.1.2 model registry. |
| weights sha256 | 18f94133f6f9eaf5f38eb3c8cf9c25a37370c50ca9acba3b188d576e629dd6f3 |
| status | historical-preliminary |
| limitations | The parameter count covers this companion only and excludes the 262,144-entry refinement lookup. It runs alongside dorado-hac-v6.<br>Public release archive inspected. Original model files and BAM from DORADO-004 are still needed to verify artifact and output identity.<br>MM/ML tags reported but verification outstanding; no modified-base ground-truth accuracy. |

<small>Sources: B pp.7,10; Official Dorado model archive config.toml and tensor metadata; Dorado v2.1.2 models.cpp and modbase source. Source IDs are listed in the [evidence register](../docs/sources.md). Fields marked TBD are unverified and are not inferred from product names or chemistry.</small>
