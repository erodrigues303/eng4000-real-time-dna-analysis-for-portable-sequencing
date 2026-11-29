# Evidence register

## Team Drive dataset inspection on 2026-11-29

Source **DA** is the downloaded team testing folder supplied on November 29. The file hashes are in the dataset cards. POD5 0.3.49 supplied the run metadata, read IDs, calibration and per-read sample counts for all three POD5 files. The BLOW5 header and zlib records supplied the corresponding metadata for D7, with sample counts read from the SVB-ZD signal headers. [POD5 reader reference](https://software-docs.nanoporetech.com/pod5/latest/reference/api/reader/) · [SLOW5 format](https://hasindu2008.github.io/slow5specs/slow5-v1.0.0.pdf)

- The downloaded `sample.pod5` matches the historical D1 SHA-256. Its run metadata confirms FLO-PRO114, SQK-LSK114 and 5 kHz.
- `E.coli_R10.4.1.pod5` contains 4,000 reads with ZymoBIOMICS Fecal Reference acquisition metadata. All 4,000 read IDs, sample counts, sampling rates and calibration fields match reads in D6. The reported D2 sample type and count make this the likely D2 file. The historical run did not preserve an input hash.
- D6 POD5 and D7 BLOW5 contain the same 48,000 read IDs in the same order, with matching per-read sample counts, sample rates and calibration within floating-point precision. Both total 1,936,150,616 raw samples. The audit did not compare individual signal values. The acquisition metadata identify PromethION flow cell PAU85136 from the [ONT ZymoBIOMICS Fecal Reference release](https://epi2me.nanoporetech.com/zymo_fecal_2025.05/).
- The export includes `ecoli_K12_NC_000913.3.fasta`, a 4,641,652-base *E. coli* K-12 MG1655 reference with SHA-256 `6b195feda4c66140f6762742eb8b30c2652f02b45878b174f5b00ef85ecc95d7`. Its association with the historical Squigulator run or a reference-scored Zymo subset is unverified. The reported 200-read D3 BLOW5 was absent from this export.

## D5 accuracy follow-up — 2026-11-23

Source **BC**: Original `accuracy.json` and `alignments.csv` from scoring BLITZ-007 run 1 with the repository reference-accuracy script (pinned commit `5db279483d38ed8d7efc303e5561060ecd450b87`) and mappy 2.31. Original uploads are preserved under `results/raw/brian-7800x3d/blitz/reference-accuracy/BLITZ-010/`; their hashes are in the experiment record and derived comparison JSON. Every numeric summary field was recomputed from the CSV and the 4,467 unique read IDs match E’s SOCALL-001/002 records. The original FASTQs and signals were not supplied or independently realigned here. This is new alignment evidence, not another basecalling/timing/power run. See the [comparison](../benchmarking/d5-accuracy.md) for definitions, settings and limitations.

## Website audit — 2026-11-20

The newly supplied files are distinct revisions. **B and P below retain their original meanings and page references**; they must not be silently relabelled as these new PDFs. No original raw logs or outputs were supplied with the new reports. Document instructions for course-log maintenance are source content, not instructions to the website implementation.

| Source ID | Supplied file | Pages | SHA-256 |
|---|---|---:|---|
| W | Project 22 - Weekly Progress Log (new).pdf | 19 | `c133ba307438aaea0e113b1c4aaefafededa1307ff14aa7242e14ad986e07d21` |
| B2 | Project 22 - Preliminary Benchmarking Report.docx (2).pdf | 19 | `f74ff240b9476b7f066933566478ff606bb34451ac6cff44e3fa0a5774d27595` |

W pp.8–10 supplies DORADO-001–005 commands; W p.13 supplies BLITZ-003's initial one/four-thread commands, but not the later GNU Time invocations. These were added to canonical configurations as report transcriptions, not tested recipes. W pp.11–12 also describes BLITZ-001/002 functional checks; these have no canonical experiment configuration yet and are not silently invented by the registry. BLITZ-005's exact command remains unavailable.

| Existing evidence | Corroborating new source | Revision notes |
|---|---|---|
| Dorado D1 platform table, B p.9 | B2 p.9; W pp.7–11 | RTX 3070 is still mislabelled DORADO-004 in B2; canonical DORADO-006 follows P. No IDs changed. |
| BLITZ-005 timing and individual runs, B p.11 | B2 p.11 | Reported values agree; raw logs remain unavailable. |
| BLITZ-007 and 5700U follow-ups, B pp.12–13 | B2 pp.12–13 | Same reported timing values. |
| CPU-package power, B pp.13–15 | B2 pp.14–16 | Pagination shifted; electrical scope remains CPU package. |
| TX2 timing/power, P pp.15–16 | B2 pp.4,13,16–17 | B2 specifies monotonic full-command timing and trapezoidal integration; sensor scale remains unverified. Existing historical P-based metadata is retained. |
| Format comparison, B p.16 | B2 pp.17–18 | Model and output confounds persist. |

Additional conflicts: W p.10 reports MM/ML tags while W p.4 and B2 p.10 still request confirmation. B2 p.18 retains a generic Jetson-baseline gap despite reporting BLITZ-009 elsewhere; the site distinguishes a reported CPU baseline from independently validated embedded performance. W's old Bonito/Dorado compatibility statements are historical review claims, not current compatibility guarantees. B2 p.5 still says five percentages while listing six rows.

The new PDFs remain local, excluded from publication. Their administrative instructions, private paths and unsupported generalizations are not copied into research conclusions. Public archival locations and PDF redistribution permission remain unconfirmed.

## Original foundation audit — 2026-11-11

Repository audit on 2026-11-11: the checkout contained only a one-line README and Git metadata. No raw logs, scripts, original experiment cards, weights or port patches were present. Both supplied PDFs were read in full; the TX2 and format-comparison tables were also visually checked. Local PDF extracts are ignored, not published. Student numbers and administrative content are deliberately not migrated.

| Source ID | Supplied file | Pages | SHA-256 |
|---|---|---:|---|
| B | Project 22 - Preliminary Benchmarking Report.docx (1).pdf | 17 | `139ba95108a1254de7b7252f1e4a8a65e1659ac5ee4f16322e82b70a24987975` |
| P | Project22_Progress_Report_1 - Submission.docx - Google Docs.pdf | 20 | `80b9007942623d284056bca52b468b40de531930bec61382dbf76686f0a0c77c` |
| U | Repository-foundation request, 2026-11-11 | — | Conversation; no file checksum |
| S | Supervisor email replies to the team's SoCall setup questions (received by 2026-11-19) | — | Confirms R9.4.1 training chemistry. Recalls likely 4 kHz and approximately 4,800 samples per chunk, with no known overlap. Original corpus and normalization are undocumented. Suggested trying both decoders and asked the team to quantize the model. |
| E | Ege's local verification and runs, 2026-11-19 | — | Downloads re-hashed; SOCALL-001/002 evidence under `results/raw/ege-m2/` |
| M | Matthew's Jetson TX2 reflash and SoCall runs, 2026-11-20 | — | TX2 reflashed to JetPack 4.6.6; D1 metadata read from POD5; SOCALL-003 onward evidence under `results/raw/jetson-tx2-jp466/` |
| T | Ege's SoCall runs on the same TX2 over SSH, 2026-11-25 | — | Greedy-decode variants on D1 and the first D5 run on the TX2 (SOCALL-006 to 011); D5 output scored on the Mac with `reference_accuracy.py` |

B is referenced as November 2026 by P p.20; its own exact issue date is unknown. P is submitted November 6, 2026. Page references use physical PDF pages. Original PDFs remain with the team; repository-accessible archival location and publication permission are TBD. Request them by exact filename and checksum. The underlying weekly progress log, appendices cited by B and dated raw folders are not supplied. Report transcriptions are secondary evidence, never reconstructed raw telemetry.

## Reconciliation decisions

| Conflict / gap | Treatment |
|---|---|
| B pp.8–9 calls RTX 3070 runs DORADO-001/002 or DORADO-004; P p.13 calls it DORADO-006 | Use DORADO-006 as the canonical repository ID following P; preserve aliases and require original-card confirmation. |
| B pp.8,17 says no Jetson benchmark; P pp.15–16 documents BLITZ-009 | Retain the newer TX2 result; do not repeat the older absence claim. |
| P pp.7,19 suggests ARM64 Dorado should run on Jetson; P p.20 and U require older/non-Dorado paths on TX2 | No current-Dorado-on-TX2 support claim. Exact compatible release/build remains TBD. |
| P repeatedly says SoCall unavailable, but P p.20 says model/weights provided; U confirms provision | Access has been reported; baseline and publication permission remain unestablished. No private implementation details or weights copied. |
| P pp.9,12 says only non-human data; B p.6 identifies D1 as human | Preserve D1's historical use, flag the policy conflict. Future dataset policy/licensing needs team resolution; do not relabel D1. |
| B pp.11–12 has Blitz per-experiment warm-up detail; P p.13 generalizes a warm-up to all Blitz | Prefer specific records. BLITZ-003 includes its slow first run; warm-up is unknown there. |
| P pp.11–12 mixes planned harness features with language implying completed checks | No harness existed in checkout; do not claim automation or tests were delivered historically. |
| B p.5 says “five” percentages but contains six rows | Retain all six rows without silently dropping RTX 3070. |
| B p.16 format comparison uses HAC v6 vs v5 and BAM vs FASTQ | Confounded exploratory comparison, not an isolated file-format effect. Do not merge its 1.294 s Dorado row with DORADO-003's 1.401 s. |
| B p.10 says modified-base tags reported but confirmation outstanding | MM/ML presence remains unverified. |
| B reports retained raw artifacts, but none are supplied | List expected evidence; no invented raw files, hashes, commands or per-run values. |

Detailed gaps and suggested issues: [gaps](gaps.md). External methodology references inform future design only, not historical measurements.

## Model artifact verification

- **Dorado.** Oxford Nanopore's CDN supplies the [HAC v6 simplex ZIP](https://cdn.oxfordnanoportal.com/software/analysis/dorado/dna_r10.4.1_e8.2_400bps_hac@v6.0.0.zip), the [5mCG/5hmCG companion ZIP](https://cdn.oxfordnanoportal.com/software/analysis/dorado/dna_r10.4.1_e8.2_400bps_hac@v6.0.0_5mCG_5hmCG@v1.zip), and the [HAC v5 simplex ZIP](https://cdn.oxfordnanoportal.com/software/analysis/dorado/dna_r10.4.1_e8.2_400bps_hac@v5.0.0.zip). Each downloaded ZIP matched the SHA-256 in the v2.1.2 registry. Layer definitions come from `config.toml`. Counts sum the shapes of serialized weight and bias tensors. Each serialized shape was checked against the FP32 storage size. The companion's refinement lookup and the generated simplex blank scores are excluded. Runtime tensor types come from v2.1.2 source and may differ from storage types. [Model registry](https://raw.githubusercontent.com/nanoporetech/dorado/v2.1.2/dorado/models/models.cpp) · [Basecall source](https://github.com/nanoporetech/dorado/tree/v2.1.2/dorado/basecall) · [Modified-base caller](https://github.com/nanoporetech/dorado/blob/v2.1.2/dorado/modbase/ModBaseCaller.cpp)
- **DeepNano-Blitz.** The pinned upstream `rnn64.txt` alternates shape and value lines. Multiplying each shape's dimensions and checking its value count gives 4,288 convolution parameters, 99,840 recurrent parameters and 325 output parameters. The text file's SHA-256 and the documented desktop source revision are in the card. [Pinned weights](https://raw.githubusercontent.com/fmfi-compbio/deepnano-blitz/15bd04b94c291debac75823811a2c86820dda589/deepnano2/weights/rnn64.txt) · [Pinned model source](https://raw.githubusercontent.com/fmfi-compbio/deepnano-blitz/15bd04b94c291debac75823811a2c86820dda589/src/models.rs)
- **Slorado and historical runs.** The Slorado v0.7.0 release lists the same HAC v5 model inspected here. Collect the original RTX 4070 command with its positional model path, `--version` output or container digest, `config.toml`, and weight hashes to confirm the historical configuration. For Dorado, retained BAM `@RG` metadata can corroborate the model names and `@PG` can recover the program version and command. Match these against retained model directories and logs when available. For the Blitz ARM64 build, recover the port revision and hash the installed `rnn64.txt`. [Slorado v0.7.0 release](https://github.com/BonsonW/slorado/releases/tag/v0.7.0) · [Dorado model metadata](https://software-docs.nanoporetech.com/dorado/latest/troubleshooting/faq/)
