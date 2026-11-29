# Reading the results

The [historical tables](../../results/summaries/historical-summary.md) contain preliminary report transcriptions. Read their individual source pages, scope notes, and [source conflicts](../sources.md). Newer D5 evidence includes [reference scoring](../../results/summaries/d5-accuracy-comparison.json) and [Jetson TX2 SoCall measurements](../../configs/experiments/SOCALL-021.yaml).

Dorado D1 has 59 reads; Blitz D4 has 48. D5 has 4,467 reads and supports repeated approximately five-minute processing, not live acquisition. Byte equality and matching sequence/quality strings are regression checks, not reference accuracy. BLITZ-001/002 report byte-identical repeat output, but against expected.fastq only 34 sequences were exact prefixes; 14 needed 1–6 edits with trailing output unpenalized (B p.11). These are not empirical accuracy scores.

A short Dorado stage rate and a full-command Blitz rate cover different timing intervals. CPU-package, Jetson module-input, and unknown-scope power also have different measurement boundaries. D5 reference scoring covers saved laptop and Jetson outputs and scores individual reads. Sustained streaming and consensus accuracy remain outside the measured scope.
