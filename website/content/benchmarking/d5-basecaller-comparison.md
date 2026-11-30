---
title: "Basecaller Speed and Accuracy on D5"
---

<p class="eyebrow">Technical investigation · Phase 2</p>

# Basecaller Speed and Accuracy on D5

## Objective

Put speed, accuracy and power for every basecaller we have run on D5 into one table, in the style of Ryan Wick's basecaller comparisons: same reads, same reference, same scoring.

## Experimental Setup / Methodology

[D5](../datasets/D5.md) is Wick's *Acinetobacter pittii* 16-377-0801 dataset: 4,467 R9.4 FAST5 reads, 1,290,238,981 signal samples at 4 kHz, and a 3,814,719 bp reference chromosome. Every output was scored with the same script (minimap2 `map-ont`, primary alignments, unmapped reads kept in the denominator). [Scoring method](../docs/methodology.md#correctness-and-reference-accuracy) · [Run the scoring yourself](../resources/reproduce.md#score-accuracy-against-a-reference)

Throughput is signal samples per second over a full pass of D5, from reading the input to writing FASTQ. Real-time is 512 channels × 4,000 samples/s = **2,048,000 samples/s**, the rate a MinION produces at D5's sampling rate. This investigation uses existing runs; no new basecalling was performed.

## Results

![Throughput as a percentage of MinION real-time and median read identity for each basecaller on D5](../assets/d5-comparison.svg)

<!-- d5-comparison:table -->

## Findings

- **DeepNano-Blitz is both faster and more accurate, but on a desktop CPU.** It ran at about twice real-time with 88.09% median identity, drawing about 70 W of CPU-package power.
- **SoCall on the TX2 is approaching real-time.** The TensorRT FP16 engine doubled throughput over the PyTorch FP32 baseline, to 88.9% of real-time, at 9.57 W module input.
- **The optimizations did not cost accuracy.** Median identity moved from 79.39% to 79.38% and mapped reads from 97.31% to 97.38%, within the project's FP16 budget. [Output verification](../socall/output-verification.md)
- **SoCall's decoder matters for accuracy.** Beam search (width 5) raised SoCall's median identity to 80.99% on the laptop, compared with 79.38% for greedy decoding. Beam search has not yet been timed on the TX2.

## Limitations

- The hardware differs: Blitz ran on a desktop CPU and SoCall on the Jetson TX2 GPU. On the TX2's CPU, Blitz processed the smaller D4 workload at 10.5% of real-time ([embedded baseline](embedded-feasibility.md)).
- Power boundaries differ: CPU package for Blitz, TX2 module input for SoCall. The TX2 capture includes setup and warm-up. Neither figure supports a direct energy-per-sample comparison.
- Dorado has not been run on D5. The Dorado HAC v6 model we tested targets R10.4.1.
- D5 is one bacterial isolate. Identity is measured per read; consensus accuracy was not measured.
- Each D5 timing is a single offline pass, not a sustained streaming test.

## Next Steps

1. Run Blitz on the TX2 with D5 so both basecallers share hardware.
2. Time SoCall beam search on the TX2.
3. Add an R9.4.1-capable release of Dorado or Bonito to the same table.
4. Repeat the comparison on an R10.4.1 dataset with a reference once one is qualified. [R10.4.1 training-data status](../resources/training-data.md)

## Related Investigations and Evidence

[Reference Accuracy on D5](d5-accuracy.md) (per-read distributions and paired analysis) · [DeepNano-Blitz CPU Scaling and Energy Efficiency](cpu-parallelism.md) · [SoCall optimization path](../socall/optimization-path.md) · [TensorRT Inference and the MinION Throughput Gap](../socall/tensorrt-throughput.md)
