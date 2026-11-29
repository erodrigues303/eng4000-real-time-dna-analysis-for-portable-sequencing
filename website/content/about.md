# About Project 22

**Enabling Real-Time DNA Analysis for Portable Sequencing** is a York University ENG 4000 capstone project for 2026–2027, supervised by **Prof. Sebastian Magierowski**.

The team comprises Eric Rodrigues, Matthew Magana, Ege Yesilyurt, Brian Changkit, Weiqin (Kevin) Situ and Krish Shah. Source: supplied weekly progress log, p.1.

## What is basecalling?

**Basecalling turns the electrical signal recorded by a sequencer into a sequence of DNA letters.** Each letter represents a base, one of the building blocks of DNA. A basecaller might take the signal from one strand and return a sequence like `ACGTTGCA`. Each reported letter is a *base call*, and the sequence produced for that strand is a *read*.

### From signal to sequence

1. **Record the signal.** A DNA strand passes through a tiny opening called a nanopore. As it moves, it changes the electrical current through the pore. The sequencer records these changes as a series of measurements called *signal samples*.
2. **Infer the letters.** Several nearby bases can influence the current at the same time. A basecaller uses a trained model to interpret patterns across many measurements and predict the order of the bases.
3. **Write the read.** The basecaller saves the predicted sequence, often with a quality score for each letter. This score estimates the caller’s confidence. Researchers can also compare the read with a known reference sequence to measure how closely it matches.

[How nanopore basecalling works](https://nanoporetech.com/platform/technology/basecalling)

### Why speed matters for portable sequencing

Basecalling can run after sequencing on saved signal or during sequencing as new measurements arrive. During a live run, many pores produce signal at once. If the computer processes that signal more slowly than the sequencer produces it, unprocessed data builds up and results arrive later. For a portable setup, the computer also has to work within its memory and power limits while producing accurate reads. [Live and post-run basecalling](https://nanoporetech.com/platform/technology/basecalling)

In our results, **samples per second** describes how much raw signal the computer processes. **Bases per second** describes how many DNA letters it outputs.

## Research objectives

We investigate the performance, energy and reproducibility of nanopore basecalling, alongside correctness and engineering of the laboratory's SoCall implementation. The benchmark aims to make comparisons traceable to model, input, system and measurement boundaries. SoCall work follows verification, baseline characterization, profiling and evidence-led optimization.

See how we [compare basecallers](benchmarking/index.md) and [develop SoCall for embedded hardware](socall/index.md).
