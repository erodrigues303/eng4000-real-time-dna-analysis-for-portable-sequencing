# Missing information and technical backlog

These gaps are evidence limitations, not invitations to infer values. `TBD — needs verification` is the display convention; structured unknowns use null. This inventory covers significant missing/uncertain items across the supplied reports and resulting records. Record-level fields remain visible in generated cards/configs.

## Evidence and historical reconstruction — highest priority

- Original weekly progress log, exact experiment cards, appendices A/D referenced by B, dated raw folders, per-run stdout/stderr, FASTQ/BAM outputs, checksums and environment exports are missing. Reports claim retention elsewhere; locations/access/hashes need recovery.
- Exact commands, shells, working directories, executable hashes and most experiment dates are missing across the supplied reports. No historical config is runnable as-is.
- Resolve RTX 3070 aliases with its original card; DORADO-006 currently follows P p.13. Assign stable IDs to unnumbered 5700U timing/power follow-ups, D2/D3 tests and format comparisons without overwriting existing IDs.
- Recover BLITZ-001/002 complete settings; confirm BLITZ-003 and BLITZ-004 warm-up practice. Confirm BLITZ-009 build/model/settings instead of inheriting desktop values.
- Check numerical consistency from original unrounded records: printed rates and rounded means are not always reconstructible, especially 5700U extended rates. Do not silently recalculate historical observations.
- Team archival location/publication rights for the source PDFs remain TBD. PDFs contain administrative/personal information and are not published by this migration.

## Models and compatibility

- The [model catalogue](../models/README.md) documents the architecture, parameter counts and artifact hashes for SoCall, Dorado HAC v6, its modified-base companion and upstream Blitz network 64. The public Slorado HAC v5 candidate is also characterized.
- Dorado HAC v6: recover historical model directories and BAM headers from the original hosts. Confirm effective overlap, decoder options, batch size and the Apple M2 execution path from run logs.
- Modified-base model: recover DORADO-004 BAM to verify MM/ML tags, and document modification ground truth before scoring accuracy.
- Blitz network 64: recover the TX2 port revision, its installed `rnn64.txt` checksum, and the actual numerical path or compiler/build details.
- Slorado: recover the version/build, command with model directory and model files from the RTX 4070 run to confirm the public candidate. The converted input identity also remains open.
- Coral: exact model/version/weights, architecture depth/parameters, chemistry/sample rate, training data and CPU feasibility. Source review is not execution.
- Bonito: reviewed configurations are not a uniquely identified tested model; historical platform restrictions need version-pinned verification before deployment.
- SoCall: training-data provenance, original training normalization and private implementation revisions remain open. The repository records D5 reference scores and TX2 stage timing for baseline and optimized variants (SOCALL-001–021). Kernel-level profiling, sustained streaming and fixed-point validation remain open.

## Datasets and accuracy

- D1: exact URL/subset/hash/licence, signal count, reference accession and ground truth, file-level sample rate and kit. Resolve human-data use versus stated non-human policy. It is not training data.
- D2: the recovered 4,000-read Zymo POD5 has verified signal count, chemistry, kit, rate and checksum. Recover the original M2 input hash, model IDs, and any reference or selection manifest to confirm its historical use.
- D3: recover the 200-read BLOW5, generator version/command/seed, reference, simulated pore/rate and scoring details. The Drive export's 4,000-read POD5 and K-12 FASTA do not verify those details.
- D6/D7: recover the original subset selection and conversion commands. File checksums, read IDs, order, sample counts, rate and calibration were verified. Raw-value equivalence and reference suitability remain open.
- D4: biological reference (revision `15bd04b`, MIT licence and read/sample counts now recorded), all-file chemistry/rate audit, pore subrevision and motor. expected.fastq is only a regression fixture.
- D5: exact pore subrevision/motor and possible training-data overlap. Reference genome, licences and archive SHA-256/MD5 were recorded and verified on 2026-11-19 (E).
- All datasets: train/evaluation leakage audit and complete manifest. Find separate R10.4.1 training and held-out evaluation corpora with references and sufficient scale/diversity.
- Accuracy: `harness/analysis/reference_accuracy.py` fixes aligner (minimap2 map-ont, primary only), identity = M/(M+S+I+D) and keeps unmapped reads in the denominator; reference coverage, trimming policy and confidence intervals remain open. Proposed 0.5% quality tolerance in P needs agreement and precise units; not an established acceptance gate.

## Systems and measurements

- All machines: exact inventory/OS build, architecture confirmation where not reported, driver/CUDA/runtime, power mode/clocks/thermal state, background activity and environment lockfiles. Matthew CPU, Weiqin RAM, mobile GPU VRAM/power limit and Brian WSL version are specifically absent.
- TX2: JetPack/CUDA/driver, exact CPU/GPU configuration, port math-library identity/version/patch and build instructions; power mode, affinity and temperature. BLITZ-009 memory and CPU utilization absent. Current Dorado is not assumed supported.
- TX2 power: validate INA3221 units/scaling/rail and low idle readings against a known load/external meter; recover integration algorithm, per-run traces, timestamp alignment and aggregation method. Watts, joules and samples/J remain provisional.
- Dorado/Slorado: power instrument, electrical scope, sample rate, clock/window alignment, integration/idle policy, repeat trials, exact stage boundaries and memory measurement definitions. Do not derive new energy from mismatched intervals.
- HWiNFO: recover traces, runner phases and analysis scripts; Weiqin software version missing. Independent energy repeats, sensor uncertainty, idle drift and monitoring overhead unresolved. Whole-system power is absent.
- General: sustained duration/thermal criteria, cache policy, output-completion timing, latency distributions, streaming arrival schedules, backlog/backpressure/drop policy, deadlines and live occupancy. No reference-validated or live-streaming result yet.
- File-format study: identical models/settings/output and verified identical signal data, conversion cost, cold/warm cache, exact commands and repeats. Existing differences cannot be attributed to file format alone.
- MLCommons: pin relevant rule revision, select/map principles, define quality/performance validation and justify nanopore-specific deviations. No compliance claim.

## Recommended GitHub issues

1. **Recover and archive historical evidence** — All six owners supply original cards, commands, exports and immutable artifact hashes; reconcile RTX IDs and assign IDs to follow-ups. Acceptance: one traceable manifest per historical experiment, no synthetic raw data.
2. **Validate TX2 power telemetry and capture system inventory** — Eric: sensor units/rail/calibration, clocks/power mode/temperature, RSS and utilization. Acceptance: repeat known-load checks and independently repeated scoped energy trials.
3. **Recover the owned ARM64 Blitz port** — Eric/Brian: minimal patch, upstream commit, library/build instructions and licences. Acceptance: reproducible TX2 build and output comparison with pinned x86 baseline.
4. **Complete model provenance and permission review** — Tool owners: pinned configs, weight hashes, parameters, architecture/precision/decoder/chemistry; confirm SoCall publication boundaries. Acceptance: reviewed model cards without private disclosures.
5. **Curate R10.4.1 training and held-out evaluation data** — Krish/team: exact sources/licences, manifests, reference labels and leakage-safe splits; resolve D1 policy conflict. Acceptance: separate documented corpora, no signals in Git.
6. **Define and implement reference accuracy analysis** — Ege/team: reference/aligner/scoring/filtering and quality thresholds. Acceptance: reproducible mapped-fraction/coverage/error report on an identified evaluation set, distinct from predicted Q and regression equality.
7. **Implement minimal experiment runner and artifact capture** — Team: one tool first, explicit stage/full timing, one warm-up plus repeated measurements, exit/output checks and manifests. Acceptance: teammate reproduces one D5 baseline using recorded commands and configs.
8. **Repeat controlled Dorado/Slorado and sustained comparisons** — Matthew/Ege: fixed data/model/output, conversion identity, cache policy and repeated scoped measurements. Acceptance: isolate format effects or clearly explain why a matched comparison is unavailable.
9. **Measure sustained SoCall execution** — Repeat the full D5 run, profile remaining inference and input costs, then test rate-controlled replay with bounded queues, output latency, thermal behavior and reference checks.
10. **Specify streaming workload and MLCommons mapping** — Team: pin external rules, arrival/queue/deadline policy, quality gate and documented deviations. Acceptance: reviewed replay specification followed by sustained latency/backlog measurements; no premature compliance claim.
