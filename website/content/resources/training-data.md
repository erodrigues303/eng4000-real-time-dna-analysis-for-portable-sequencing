# R10.4.1 training-data status

**A larger, non-human R10.4.1 raw-signal source has been identified for a training pilot.** The sources below document signal and reference availability. Project 22 has yet to verify individual files, prepare labels, or train on this data. [D1](../datasets/D1.md) remains the 59-read historical smoke-test input. The candidate follows the non-human scope stated in the progress report. [Source reconciliation](../docs/sources.md)

The team also has a 48,000-read R10.4.1 Zymo benchmark workload in [POD5 (D6)](../datasets/D6.md) and [BLOW5 (D7)](../datasets/D7.md). These files contain the same reads, including every read in the recovered [D2 candidate](../datasets/D2.md). No training labels or held-out reference set have been verified for the Zymo workload.

## Primary candidate: Stanford fruit fly ISO-1

| Item | Published evidence |
|---|---|
| Organism and chemistry | *Drosophila melanogaster*, Berkeley Drosophila Genome Project ISO-1 strain. R10.4.1 MinION flow cells and SQK-LSK114 (Kit 14). The exact sampling rate and motor settings for any selected files remain to be checked. [Oxford Nanopore release](https://epi2me.nanoporetech.com/open-data-drosophila/) · [NCBI BioProject PRJNA914057](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA914057/) |
| Raw signal and scale | Oxford Nanopore lists FAST5 signal, run summaries, and logs under `s3://ont-open-data/contrib/melanogaster_bkim_2023.01/flowcells/`. NCBI lists six sequencing experiments and 78 gigabases of sequence for the BioProject. The size and read count of the raw-signal subset selected for the pilot are still open. [Raw-signal release](https://epi2me.nanoporetech.com/open-data-drosophila/) · [NCBI BioProject](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA914057/) |
| Reference | The FlyBase Release 6 plus ISO1 MT assembly (RefSeq `GCF_000001215.4`) is from the same reference strain. It provides a reference sequence for alignment. Per-read signal-to-base labels still need to be prepared and checked. [NCBI assembly](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001215.4/) · [FlyBase assembly paper](https://academic.oup.com/nar/article/43/D1/D690/2437432) |
| Reuse | Oxford Nanopore's contribution announcement describes this specific release as unrestricted. The general AWS registry lists CC BY-NC 4.0 for the bucket. Record the dataset-specific terms before redistributing files. [Contribution announcement](https://epi2me.nanoporetech.com/open-data-drosophila/) · [AWS registry](https://registry.opendata.aws/ont-open-data/) |

T2T-Fly is an additional source if the pilot needs another run or an independent strain. It lists raw FAST5 or POD5 alongside its ISO1 and A2 R10.4.1 data and releases its data under CC0. Exact runs, sample rates, references for the chosen strain, and any overlap with training inputs need verification before assigning a held-out set. [T2T-Fly data and reuse terms](https://github.com/ucsc-seqtech/t2t-fly#oxford-nanopore-data)

## Qualify the training subset

1. Select a small raw-signal subset and record file paths, hashes, read counts, flow-cell and library metadata, and sampling rate. Pin the reference FASTA and its checksum.
2. Prepare and inspect signal-to-base labels against that reference before committing to a larger download. Use the raw signal metadata to check compatibility with the intended input rate and model configuration.
3. Record non-overlapping training and validation inputs, and reserve an independent run or specimen for held-out evaluation where feasible. Document possible overlap with pretrained-model data before interpreting accuracy.

Promote the candidate to the [dataset catalogue](../datasets/index.md) once the subset and its intended use are verified. See the [reference-accuracy protocol](../docs/methodology.md#correctness-and-reference-accuracy) for evaluation.
